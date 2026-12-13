"""Standard-library HTTP utilities, mirror probing, and resumable downloads."""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import tempfile
import time
import urllib.error
import urllib.request
from collections.abc import Sequence
from pathlib import Path
from typing import Any

DEFAULT_USER_AGENT = "degas-firmware-dumper/2.0"


def _build_request(
    url: str,
    *,
    method: str = "GET",
    headers: dict[str, str] | None = None,
) -> urllib.request.Request:
    merged = {"User-Agent": DEFAULT_USER_AGENT}
    if headers:
        merged.update(headers)
    return urllib.request.Request(url, headers=merged, method=method)


def fetch_text(
    url: str,
    *,
    headers: dict[str, str] | None = None,
    timeout: int = 20,
    retries: int = 3,
) -> str:
    """Fetch a URL as UTF-8 text with exponential backoff on transient failures."""
    last_exc: Exception | None = None
    for attempt in range(1, retries + 1):
        req = _build_request(url, headers=headers)
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.read().decode("utf-8")
        except urllib.error.HTTPError as exc:
            last_exc = exc
            if exc.code not in (429, 500, 502, 503, 504) or attempt == retries:
                raise
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            last_exc = exc
            if attempt == retries:
                raise
        time.sleep(min(2 ** (attempt - 1), 8))
    assert last_exc is not None
    raise last_exc


def fetch_json(
    url: str,
    *,
    headers: dict[str, str] | None = None,
    timeout: int = 20,
    retries: int = 3,
) -> Any:
    """Fetch and parse a JSON payload from a URL."""
    return json.loads(fetch_text(url, headers=headers, timeout=timeout, retries=retries))


def head_probe(url: str, *, timeout: int = 15, retries: int = 2) -> tuple[int, int | None]:
    """Send an HTTP HEAD request with transient retries and return `(status_code, content_length)`."""
    last_status = 0
    for attempt in range(1, retries + 1):
        req = _build_request(url, method="HEAD")
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                raw_len = resp.headers.get("Content-Length")
                size = int(raw_len) if raw_len and raw_len.isdigit() else None
                return int(resp.status), size
        except urllib.error.HTTPError as exc:
            last_status = int(exc.code)
            if exc.code not in (429, 500, 502, 503, 504) or attempt == retries:
                return last_status, None
        except (urllib.error.URLError, TimeoutError, OSError):
            if attempt == retries:
                return 0, None
        time.sleep(min(2 ** (attempt - 1), 4))
    return last_status, None


def sample_mirror_speed(
    url: str,
    *,
    sample_bytes: int = 4_194_304,
    timeout: int = 12,
) -> float:
    """Download an initial byte range and return measured speed in MiB/s (0.0 on failure)."""
    headers = {"Range": f"bytes=0-{sample_bytes - 1}"}
    req = _build_request(url, headers=headers)
    start = time.monotonic()
    total = 0
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            while True:
                chunk = resp.read(262_144)
                if not chunk:
                    break
                total += len(chunk)
    except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError, OSError):
        return 0.0

    elapsed = max(time.monotonic() - start, 0.001)
    return (total / (1024 * 1024)) / elapsed


def download_file_urllib(
    url: str,
    dest: Path,
    *,
    expected_size: int | None = None,
    timeout: int = 60,
    retries: int = 3,
) -> None:
    """Stream a remote file to `dest` with `.part` resume and atomic rename."""
    dest.parent.mkdir(parents=True, exist_ok=True)
    part_path = dest.with_name(f"{dest.name}.part")

    last_exc: Exception | None = None
    for attempt in range(1, retries + 1):
        existing = part_path.stat().st_size if part_path.exists() else 0
        headers: dict[str, str] = {}
        mode = "wb"
        if existing > 0:
            if expected_size is not None and existing >= expected_size:
                os.replace(part_path, dest)
                return
            headers["Range"] = f"bytes={existing}-"
            mode = "ab"

        req = _build_request(url, headers=headers)
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                status = getattr(resp, "status", 200)
                if existing > 0 and status == 200:
                    mode = "wb"
                with part_path.open(mode) as fh:
                    while True:
                        chunk = resp.read(1024 * 1024)
                        if not chunk:
                            break
                        fh.write(chunk)
            if expected_size is not None:
                actual = part_path.stat().st_size
                if actual != expected_size:
                    raise OSError(
                        f"Incomplete download for {dest.name}: got {actual} bytes, expected {expected_size}"
                    )
            os.replace(part_path, dest)
            return
        except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError, OSError) as exc:
            last_exc = exc
            if isinstance(exc, urllib.error.HTTPError) and exc.code == 416 and part_path.exists():
                part_path.unlink()
            if attempt == retries:
                raise
            time.sleep(min(2 ** (attempt - 1), 8))

    assert last_exc is not None
    raise last_exc


def download_file_aria2(
    urls: Sequence[str],
    dest: Path,
    *,
    connections: int = 16,
    quiet: bool = True,
) -> None:
    """Download a single file from one or more mirror URLs using `aria2c`."""
    dest.parent.mkdir(parents=True, exist_ok=True)
    cmd = [
        "aria2c",
        "-x",
        str(connections),
        "-s",
        str(connections),
        "-k",
        "1M",
        "--max-tries=10",
        "--retry-wait=5",
        "--connect-timeout=15",
        "--timeout=60",
        "--max-file-not-found=3",
        "--file-allocation=none",
        "--continue=true",
        "--summary-interval=30" if not quiet else "--quiet=true",
        "-d",
        str(dest.parent),
        "-o",
        dest.name,
        *urls,
    ]
    res = subprocess.run(cmd, check=False)
    if res.returncode != 0:
        raise RuntimeError(f"aria2c exited with status {res.returncode}")


def download_batch_aria2(
    items: Sequence[tuple[str, Path]],
    *,
    max_concurrent: int = 5,
    connections: int = 8,
    quiet: bool = True,
) -> None:
    """Download multiple `(url, dest)` files concurrently via a single `aria2c -i` session."""
    if not items:
        return
    lines: list[str] = []
    for url, dest in items:
        dest.parent.mkdir(parents=True, exist_ok=True)
        lines.append(url)
        lines.append(f"  dir={dest.parent}")
        lines.append(f"  out={dest.name}")

    with tempfile.NamedTemporaryFile("w", encoding="utf-8", suffix=".aria2.txt", delete=False) as tf:
        tf.write("\n".join(lines) + "\n")
        list_path = Path(tf.name)

    try:
        cmd = [
            "aria2c",
            "-j",
            str(max_concurrent),
            "-x",
            str(connections),
            "-s",
            str(connections),
            "-k",
            "1M",
            "--max-tries=10",
            "--retry-wait=5",
            "--connect-timeout=15",
            "--timeout=60",
            "--max-file-not-found=3",
            "--file-allocation=none",
            "--continue=true",
            "--summary-interval=30" if not quiet else "--quiet=true",
            "-i",
            str(list_path),
        ]
        res = subprocess.run(cmd, check=False)
        if res.returncode != 0:
            raise RuntimeError(f"aria2c batch exited with status {res.returncode}")
    finally:
        list_path.unlink(missing_ok=True)


def download_file_fast(
    url: str,
    dest: Path,
    *,
    expected_size: int | None = None,
    no_aria2: bool = False,
    min_aria2_bytes: int = 4 * 1024 * 1024,
) -> None:
    """Download `url` to `dest`, preferring `aria2c` for larger files with `urllib` fallback."""
    use_aria2 = (
        not no_aria2
        and bool(shutil.which("aria2c"))
        and (expected_size is None or expected_size >= min_aria2_bytes)
    )
    if use_aria2:
        try:
            download_file_aria2([url], dest, quiet=True)
            if expected_size is None or (dest.is_file() and dest.stat().st_size == expected_size):
                return
        except Exception:
            pass
    download_file_urllib(url, dest, expected_size=expected_size)

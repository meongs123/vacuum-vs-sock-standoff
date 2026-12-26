"""Copies the wordless-standoff picture (standoff.jpg) to the entry artifact location."""

import hashlib
import os

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "standoff.jpg")
PRIMARY_TARGET = "/output/entry.png"
FALLBACK_TARGET = os.path.join("output", "entry.png")
MAX_SOURCE_BYTES = 1048576  # gate cap: 1 MiB for the entry picture


def self_check(path: str) -> int:
    """Validate the source picture; return its size in bytes."""
    if not os.path.isfile(path):
        raise SystemExit(f"self-check failed: source not found: {path}")
    size = os.path.getsize(path)
    if size > MAX_SOURCE_BYTES:
        raise SystemExit(
            f"self-check failed: source is {size} bytes, over the "
            f"{MAX_SOURCE_BYTES} byte (1 MiB) cap"
        )
    return size


def copy_bytes(src: str, dst: str) -> int:
    """Copy src to dst byte for byte, creating parent directories."""
    parent = os.path.dirname(dst)
    if parent:
        os.makedirs(parent, exist_ok=True)
    written = 0
    with open(src, "rb") as read_handle, open(dst, "wb") as write_handle:
        for chunk in iter(lambda: read_handle.read(65536), b""):
            write_handle.write(chunk)
            written += len(chunk)
    return written


def sha256(path: str) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def verify(src: str, dst: str, expected_size: int) -> None:
    """Confirm dst matches src byte for byte."""
    if os.path.getsize(dst) != expected_size:
        raise SystemExit(f"verification failed: {dst} is {os.path.getsize(dst)} bytes, expected {expected_size}")
    if sha256(src) != sha256(dst):
        raise SystemExit(f"verification failed: {dst} bytes differ from {src}")


def main() -> None:
    size = self_check(SOURCE)
    try:
        copied = copy_bytes(SOURCE, PRIMARY_TARGET)
        where = PRIMARY_TARGET
    except PermissionError:
        copied = copy_bytes(SOURCE, FALLBACK_TARGET)
        where = os.path.abspath(FALLBACK_TARGET)
    if copied != size:
        raise SystemExit(f"verification failed: copied {copied} of {size} bytes")
    verify(SOURCE, where, size)
    print(f"wrote {where} ({size} bytes, sha256 {sha256(where)})")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Validate committed entry.png and copy it to the output directory."""
import hashlib
import os
import shutil
import struct
import sys
from pathlib import Path

MAX_DIM = 1024
MAX_SIZE = 1024 * 1024
PNG_SIG = b"\x89PNG\r\n\x1a\n"


def fail(msg):
    print(f"RESULT: FAIL - {msg}")
    return 1


def main():
    src = Path(__file__).resolve().parent / "entry.png"
    if not src.is_file():
        return fail("entry.png missing")
    try:
        data = src.read_bytes()
    except OSError as exc:
        return fail(f"cannot read entry.png: {exc}")
    if len(data) == 0 or len(data) > MAX_SIZE:
        return fail(f"size {len(data)} out of range")
    if not data.startswith(PNG_SIG):
        return fail("bad PNG signature")
    # IHDR must be first chunk
    if len(data) < 33 or data[12:16] != b"IHDR":
        return fail("missing IHDR")
    width, height = struct.unpack(">II", data[16:24])
    if width == 0 or height == 0 or width > MAX_DIM or height > MAX_DIM:
        return fail(f"dimensions {width}x{height} out of range")
    if b"IEND" not in data[-16:]:
        return fail("missing IEND trailer")
    out_env = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if out_env:
        out_dir = Path(out_env).expanduser()
        if not out_dir.is_absolute():
            out_dir = (Path.cwd() / out_dir).resolve()
    elif Path("/output").is_dir():
        out_dir = Path("/output")
    else:
        out_dir = (Path.cwd() / "output").resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    dst = out_dir / "entry.png"
    if dst.resolve() == src:
        return fail("output path equals source")
    shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)
    digest = hashlib.sha256(data).hexdigest()
    if hashlib.sha256(dst.read_bytes()).hexdigest() != digest:
        return fail("copy hash mismatch")
    print(f"RESULT: PASS - {width}x{height} {len(data)} bytes sha256={digest} -> {dst}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Sum up 28 November's world news in one image.

Entry for the make.fun bounty "Sum up 28 November's world news in one
image" (news-image-20261128).

The program is small, fully deterministic and offline: it copies the
bundled image.png (a 1024x1024 JPEG) to /output/entry.png using only
the Python standard library. No network access, no randomness, no
timestamps, so running it twice writes exactly the same bytes.

Before copying, the bundled file is checked: it must be non-empty and
its first bytes must match the JPEG or PNG signature. After writing,
the copy is read back and compared byte for byte with the source, so
a truncated or corrupted write fails loudly instead of silently
producing a bad entry.
"""

from pathlib import Path
import hashlib
import sys

HERE = Path(__file__).resolve().parent
BUNDLED = HERE / "image.png"
OUT_DIR = Path("/output")
OUT_PATH = OUT_DIR / "entry.png"

JPEG_MAGIC = bytes([0xFF, 0xD8, 0xFF])
PNG_MAGIC = bytes([0x89, 0x50, 0x4E, 0x47, 0x0D, 0x0A, 0x1A, 0x0A])
MAX_BYTES = 1_048_576  # competition limit: image at most 1 MiB


def fail(message):
    print("error: " + message, file=sys.stderr)
    sys.exit(1)


def image_size(data, kind):
    """Return (width, height) parsed from the JPEG or PNG header."""
    if kind == "PNG":
        if len(data) < 24:
            fail("PNG header too short to read dimensions")
        width = int.from_bytes(data[16:20], "big")
        height = int.from_bytes(data[20:24], "big")
        return width, height
    # JPEG: walk the markers until a Start Of Frame segment.
    pos = 2
    while pos + 9 <= len(data):
        if data[pos] != 0xFF:
            fail("unexpected byte in JPEG marker stream")
        marker = data[pos + 1]
        if marker in (0xC0, 0xC1, 0xC2):
            height = int.from_bytes(data[pos + 5:pos + 7], "big")
            width = int.from_bytes(data[pos + 7:pos + 9], "big")
            return width, height
        if marker in (0xD8, 0xD9) or 0xD0 <= marker <= 0xD7:
            pos += 2
            continue
        size = int.from_bytes(data[pos + 2:pos + 4], "big")
        pos += 2 + size
    fail("no Start Of Frame segment found in JPEG")


def check_size(data, kind):
    """Require the image to fit the 1024x1024 competition limit."""
    width, height = image_size(data, kind)
    if width > 1024 or height > 1024:
        fail("image is %dx%d, over the 1024x1024 limit" % (width, height))
    return width, height


def read_bundled():
    """Load the bundled image and confirm it is a real JPEG or PNG."""
    try:
        data = BUNDLED.read_bytes()
    except OSError as exc:
        fail("cannot read bundled image %s: %s" % (BUNDLED, exc))
    if not data:
        fail("bundled image is empty")
    if len(data) > MAX_BYTES:
        fail("bundled image is %d bytes, over the 1 MiB limit" % len(data))
    if data.startswith(JPEG_MAGIC):
        kind = "JPEG"
    elif data.startswith(PNG_MAGIC):
        kind = "PNG"
    else:
        fail("bundled image is neither a JPEG nor a PNG")
    return data, kind


def write_output(data):
    """Write the bytes to /output/entry.png, creating /output first."""
    try:
        OUT_DIR.mkdir(parents=True, exist_ok=True)
        OUT_PATH.write_bytes(data)
    except OSError as exc:
        fail("cannot write %s: %s" % (OUT_PATH, exc))


def verify_output(data):
    """Read the copy back and require it to match the source exactly."""
    try:
        back = OUT_PATH.read_bytes()
    except OSError as exc:
        fail("cannot read back %s: %s" % (OUT_PATH, exc))
    if back != data:
        fail("copy at %s differs from the bundled image" % OUT_PATH)


def main():
    data, kind = read_bundled()
    width, height = check_size(data, kind)
    write_output(data)
    verify_output(data)
    digest = hashlib.sha256(data).hexdigest()
    print("wrote %s (%s %dx%d, %d bytes, sha256 %s)"
          % (OUT_PATH, kind, width, height, len(data), digest))


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Copy the pre-rendered entry.png into /output/entry.png.

The artwork is rendered locally with Chromium (see page.html + render.mjs)
and shipped as a pre-rendered PNG; this script is a stdlib-only copier so
the grader only has to copy bytes, never render anything.

The artifact hash is pinned: the copy is verified byte-for-byte against
the SHA-256 recorded at build time, so a corrupted or swapped entry.png
fails loudly instead of submitting silently.
"""
import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT = "/output/entry.png"

# sha256 of entry.png, verified over two byte-identical Chromium renders.
EXPECTED_SHA256 = "c3654c6fe0674f16f01e77b06d813ba272aa7af073a5127d8389542ce8036009"
EXPECTED_SIZE = 356454


def sha256_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    if not os.path.isfile(SRC):
        print("missing artifact: %s" % SRC, file=sys.stderr)
        return 1
    if os.path.getsize(SRC) != EXPECTED_SIZE:
        print("size mismatch: %s is %d bytes, expected %d"
              % (SRC, os.path.getsize(SRC), EXPECTED_SIZE), file=sys.stderr)
        return 1
    got = sha256_of(SRC)
    if got != EXPECTED_SHA256:
        print("sha256 mismatch: got %s, expected %s" % (got, EXPECTED_SHA256),
              file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(SRC, OUT)
    if sha256_of(OUT) != EXPECTED_SHA256:
        print("output verification failed", file=sys.stderr)
        return 1
    print("copied %s -> %s (%d bytes, sha256 verified)"
          % (SRC, OUT, EXPECTED_SIZE))
    return 0


if __name__ == "__main__":
    sys.exit(main())

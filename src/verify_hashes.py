"""Check that frozen files still match their recorded SHA-256 hashes.

What it does
------------
Reads a manifest file (one line per file: "<sha256>  <relative path>", the same
format `sha256sum` writes) and recomputes each file's hash. It prints OK, CHANGED
or MISSING for every line and exits with an error code if anything is wrong.

Files listed as "not in repo" in the manifest comments (lines starting with #)
are ignored: they are licensed or large files kept outside GitHub.

Usage (from the repository root)
--------------------------------
    python src/verify_hashes.py MANIFEST_SHA256.txt

Only the Python standard library is used, so it runs anywhere.
"""
import hashlib
import os
import sys


def sha256(path, chunk=1 << 20):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(chunk), b""):
            h.update(block)
    return h.hexdigest()


def main(manifest):
    base = os.path.dirname(os.path.abspath(manifest))
    bad = 0
    n = 0
    with open(manifest, encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\n")
            if not line.strip() or line.startswith("#"):
                continue
            expected, rel = line.split(None, 1)
            rel = rel.lstrip("*").strip()
            path = os.path.join(base, rel)
            n += 1
            if not os.path.exists(path):
                print(f"MISSING  {rel}")
                bad += 1
            elif sha256(path) != expected:
                print(f"CHANGED  {rel}")
                bad += 1
            else:
                print(f"OK       {rel}")
    print(f"\n{n - bad} of {n} files match the manifest.")
    return 1 if bad else 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python src/verify_hashes.py <path to MANIFEST_SHA256.txt>")
    sys.exit(main(sys.argv[1]))

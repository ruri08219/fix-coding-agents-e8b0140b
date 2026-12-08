#!/usr/bin/env python3
"""One Sentence That Fixes Coding Agents — make.fun entry.

Writes a single system-prompt line for AI coding agents to /output/entry.txt.
The line targets the hallucinated-API failure mode: verify every call against
the real library before using it, and say so instead of inventing it.
"""
import os

ENTRY = "Before calling any API, grep the repo and docs for its exact name and signature; if you cannot find it, stop and say so instead of inventing it."

MAX_CHARS = 199


def main():
    size = len(ENTRY)
    if not 1 <= size <= MAX_CHARS:
        raise ValueError("entry must be 1-199 characters, got %d" % size)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        raise ValueError("entry.txt content mismatch after write")
    print(path)


if __name__ == "__main__":
    main()

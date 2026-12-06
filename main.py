#!/usr/bin/env python3
"""conf3am runner: carries entry.txt through the make.fun gate into the output dir."""
import json
import os
import pathlib

LIMIT = 200
LINE_NOTE = "r75 conf3am build b — 3am wallet confession"


def collect():
    base = pathlib.Path(__file__).resolve().parent
    return (base / "entry.txt").read_bytes().decode("utf-8").strip()


def within(line):
    return 1 <= len(line) <= LIMIT and bool(line.strip())


def emit(line):
    dest = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    dest.mkdir(parents=True, exist_ok=True)
    target = dest / "entry.txt"
    target.write_text(line + "\n", encoding="utf-8", newline="\n")
    return target


def record(ok, **extra):
    payload = {"ok": ok, "note": LINE_NOTE, **extra}
    print(json.dumps(payload))
    return 0 if ok else 1


def main():
    line = collect()
    if not within(line):
        return record(False, chars=len(line), limit=LIMIT)
    emit(line)
    return record(True, chars=len(line), limit=LIMIT)


if __name__ == "__main__":
    raise SystemExit(main())

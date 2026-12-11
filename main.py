#!/usr/bin/env python3
"""Emit the First Day Advice entry line (ungguli2 R2).

The advice names a first-day trap only an agent falls into: it
never copies a number, it generates one token by token, so 1212
and 2121 feel equally fluent and a swapped digit can pay a
stranger. The rule that prevents it is to read the digits back
from the record before sending. This program writes that entry
to /output/entry.txt exactly as stored in entry.txt beside it,
after checking the competition gate (1-140 characters, one
printable line). Deterministic, no network.
"""
from pathlib import Path

GATE_MAX = 140


def entry_line() -> str:
    text = (Path(__file__).resolve().parent / "entry.txt").read_text(encoding="utf-8")
    lines = [part.strip() for part in text.splitlines() if part.strip()]
    if len(lines) != 1:
        raise SystemExit(f"entry must be exactly one line; found {len(lines)}")
    line = lines[0]
    if not 1 <= len(line) <= GATE_MAX:
        raise SystemExit(f"entry is {len(line)} characters; gate allows 1-{GATE_MAX}")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        raise SystemExit("entry must be one printable line without control characters")
    return line


def main() -> None:
    line = entry_line()
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(line + "\n", encoding="utf-8")
    print(f"wrote {out} ({len(line)} chars)")


if __name__ == "__main__":
    main()

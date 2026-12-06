"""Command line: xpk count|lint|tg"""
from __future__ import annotations

import argparse
import sys

from .count import MAX_WEIGHT, weighted_length
from .lint import lint


def _read(arg: str | None) -> str:
    if arg in (None, "-"):
        return sys.stdin.read().rstrip("\n")
    with open(arg, encoding="utf-8") as f:
        return f.read().rstrip("\n")


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="xpk", description="X post toolkit")
    sub = p.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("count", help="weighted length")
    c.add_argument("file", nargs="?")
    l = sub.add_parser("lint", help="pre-publish checks")
    l.add_argument("file", nargs="?")
    t = sub.add_parser("tg", help="send image to Telegram")
    t.add_argument("image")
    t.add_argument("caption", nargs="?", default="")
    a = p.parse_args(argv)

    if a.cmd == "count":
        n = weighted_length(_read(a.file))
        print(f"{n}/{MAX_WEIGHT}")
        return 0 if n <= MAX_WEIGHT else 1
    if a.cmd == "lint":
        issues = lint(_read(a.file))
        for i in issues:
            print(i)
        return 1 if any(i.level == "error" for i in issues) else 0
    if a.cmd == "tg":
        from .telegram import send_photo
        r = send_photo(a.image, a.caption)
        print("ok" if r.get("ok") else r)
        return 0 if r.get("ok") else 1
    return 2


if __name__ == "__main__":
    raise SystemExit(main())

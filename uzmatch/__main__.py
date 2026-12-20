"""Stream matching spans as UTF-8 JSON Lines."""

import argparse
import json
import sys
from contextlib import nullcontext
from dataclasses import asdict

from . import finditer, search_key


def main() -> int:
    for stream in (sys.stdin, sys.stdout):
        if hasattr(stream, "reconfigure") and not stream.isatty():
            stream.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query", help="Literal text in Uzbek Latin or Cyrillic")
    parser.add_argument(
        "file", nargs="?", default="-", help="UTF-8 input file (default: stdin)"
    )
    parser.add_argument("--loose", action="store_true", help="Ignore apostrophes")
    parser.add_argument("--whole-word", action="store_true", help="Require word boundaries")
    args = parser.parse_args()
    if not search_key(args.query, loose=args.loose):
        parser.error("query has no searchable characters")
    found = False
    try:
        with (
            nullcontext(sys.stdin)
            if args.file == "-"
            else open(args.file, encoding="utf-8-sig")
        ) as source:
            for line, raw in enumerate(source, 1):
                for match in finditer(
                    raw.rstrip("\r\n"), args.query, loose=args.loose, whole_word=args.whole_word
                ):
                    print(json.dumps({"line": line, **asdict(match)}, ensure_ascii=False))
                    found = True
    except (OSError, UnicodeError) as exc:
        parser.error(str(exc))
    return 0 if found else 1


if __name__ == "__main__":
    sys.exit(main())

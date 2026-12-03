#!/usr/bin/env python3
"""Inline the skill stylesheet into an article so it is one self-contained file.

Usage: python3 inline_css.py article.html [more.html ...]
Replaces <link rel="stylesheet" href="article.css"> with a <style> block, in place.
"""
import pathlib
import re
import sys

CSS = pathlib.Path(__file__).resolve().parent.parent / "assets" / "article.css"
LINK = re.compile(r'<link[^>]*href="article\.css"[^>]*>')


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    style = "<style>\n" + CSS.read_text(encoding="utf-8") + "</style>"
    status = 0
    for name in sys.argv[1:]:
        path = pathlib.Path(name)
        html = path.read_text(encoding="utf-8")
        if not LINK.search(html):
            print(f"{name}: no article.css link found (already inlined?)")
            status = 1
            continue
        path.write_text(LINK.sub(lambda _: style, html, count=1), encoding="utf-8")
        print(f"{name}: stylesheet inlined")
    return status


if __name__ == "__main__":
    sys.exit(main())

"""Build the static site into ../site.

    python3 src/build.py

Every old URL is rebuilt at the same path with the same <title> and H1 (read from
audit/old-site-inventory.json). Writes the HTML pages, sitemap.xml, robots.txt and
audit/url-parity.md (the old-vs-new table).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib  # noqa: E402
import pages  # noqa: E402

if __name__ == "__main__":
    pages.build_pages()
    lib.write_all()

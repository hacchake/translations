#!/usr/bin/env python3
"""Verify a generated homepage body page kept its closing.

Usage: check_tail.py <page.html> [manuscript.md ...]

A long page fetched through a text-extraction crawler can appear to end
at the body text even when the closing (全体のまとめ・深掘り5件・書誌・出典)
is present in the HTML, because the crawler truncates long pages
(confirmed 2026-12-22 on 『超自然？』 and 『神託の歴史』: both pages were
complete in the repository, the fetch was not). Judge completeness on
the HTML itself, never on a fetched rendering of a long page.

Checks, on the article body only (scripts stripped):
- 書誌・出典 occurs, and its last occurrence is in the final 5% of the body
- 深掘り occurs at least once, or, when
  manuscripts are given, every closing sentinel found in the last
  manuscript (全体のまとめ / 深掘り / 書誌・出典 headings) is present
- the last non-empty manuscript line (hashtag line excluded) appears
  in the page text, when manuscripts are given
Exits non-zero and prints FAIL lines when a check fails.
"""
import html as htmlmod
import re
import sys


def page_body(path):
    t = open(path, encoding="utf-8", errors="ignore").read()
    t = re.sub(r"<script.*?</script>", "", t, flags=re.S)
    t = re.sub(r"<style.*?</style>", "", t, flags=re.S)
    i = t.find("</article>")
    return t[:i] if i >= 0 else t


def plain(t):
    return htmlmod.unescape(re.sub(r"<[^>]+>", "\n", t))


def check(page, manuscripts=()):
    body = page_body(page)
    text = plain(body)
    fails = []
    pos = body.rfind("書誌・出典")
    if pos < 0:
        fails.append("書誌・出典 missing")
    elif pos < len(body) * 0.95:
        fails.append(f"書誌・出典 not in final 5% (at {pos/len(body):.3f})")
    if body.count("深掘り") < 1:
        fails.append("深掘り missing")
    if manuscripts:
        last = open(manuscripts[-1], encoding="utf-8", errors="ignore").read()
        for kw in ("全体のまとめ", "深掘り", "書誌・出典"):
            if kw in last and kw not in body:
                fails.append(f"manuscript sentinel {kw} missing from page")
        lines = [ln.strip() for ln in last.splitlines()
                 if ln.strip() and not ln.strip().startswith("#")]
        if lines:
            tail = re.sub(r"[*`]", "", lines[-1])[:60]
            if tail and tail not in text:
                fails.append(f"manuscript last line not in page: {tail!r}")
    return fails


if __name__ == "__main__":
    fails = check(sys.argv[1], sys.argv[2:])
    for f in fails:
        print("FAIL", sys.argv[1], f)
    if not fails:
        print("OK", sys.argv[1])
    sys.exit(1 if fails else 0)

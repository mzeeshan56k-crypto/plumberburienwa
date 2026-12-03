#!/usr/bin/env python3
"""Merge content/expand/<slug>.md into content/blog/NN-<slug>.md.

An expansion file holds new sections for the article body, then an
optional line '=== FAQ ===' followed by extra FAQ entries. Body sections go
just before '## Frequently asked questions'; FAQ entries go at the end.
Each expansion is applied once: the merged file is marked so a rerun is a
no-op. Expansion files must not contain links, so link counts stay fixed.
"""
import glob, os, re, sys

DIRNAME = sys.argv[1] if len(sys.argv) > 1 else "expand"
MARK = f"<!-- {DIRNAME}ed -->" if DIRNAME != "expand" else "<!-- expanded -->"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
done = 0
for exp in sorted(glob.glob(os.path.join(ROOT, "content", DIRNAME, "*.md"))):
    slug = os.path.basename(exp)[:-3]
    [post] = glob.glob(os.path.join(ROOT, "content", "blog", f"*-{slug}.md"))
    text = open(post, encoding="utf-8").read()
    if MARK in text:
        continue
    add = open(exp, encoding="utf-8").read().strip()
    assert "](" not in add, f"{slug}: expansions must not add links"
    body, _, faq = add.partition("=== FAQ ===")
    head = "## Frequently asked questions"
    assert text.count(head) == 1, slug
    text = text.replace(head, body.strip() + "\n\n" + head)
    text = text.rstrip() + ("\n\n" + faq.strip() if faq.strip() else "") + "\n\n" + MARK + "\n"
    open(post, "w", encoding="utf-8").write(text)
    done += 1
print("expanded", done, "posts")

#!/usr/bin/env python3
"""Print the visible word count of each blog post body (content/blog/*.md)."""
import glob, re, sys

def count(path):
    body = open(path, encoding="utf-8").read().split("\n---\n", 1)[1]
    body = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", body)
    body = re.sub(r"<!--.*?-->", "", body)
    body = re.sub(r"^\|\s*-+.*$", "", body, flags=re.M)
    return len(re.findall(r"[A-Za-z0-9$][A-Za-z0-9$',.%/°]*", body))

if __name__ == "__main__":
    minimum = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    rows = sorted((count(f), f.split("/")[-1]) for f in glob.glob("content/blog/*.md"))
    for n, f in rows:
        if n < minimum or not minimum:
            print(n, f)
    print("posts under", minimum, ":", sum(n < minimum for n, _ in rows), "| min", rows[0][0], "| max", rows[-1][0])

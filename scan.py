"""
scan.py — Keyword-scan transcripts for hate-speech and threat terms.

The search terms live in a plain-text file, terms.txt, next to this
script — one term or phrase per line. Anyone can add, remove or replace
terms just by editing that file; no code changes needed. You can also
point the script at your own terms file (see Usage).

A hit is a flag for a human to read in context, never a verdict on its
own: the same word can be hate speech, a quote of someone else's hate
speech, or an ordinary sentence, and only the surrounding lines say
which.

Usage:
    python3 scan.py "<transcript-glob>"
    python3 scan.py "<transcript-glob>" <your-terms.txt>

Part of transcript-extractor by Chris Moisis. MIT Licence.
"""

import glob
import os
import re
import sys


def load_terms(path):
    """Read search terms from a plain-text file.

    One term per line. Blank lines and lines starting with # are ignored.
    A term ending in * matches any word starting with that stem
    (deport* finds deport, deported, deportation).
    """
    terms = []
    for line in open(path, encoding="utf-8", errors="replace"):
        term = line.strip()
        if term and not term.startswith("#"):
            terms.append(term)
    return terms


def build_pattern(terms):
    """Turn the plain term list into one case-insensitive search pattern."""
    parts = []
    for term in terms:
        stem = term.endswith("*")
        if stem:
            term = term[:-1].rstrip()
        part = re.escape(term).replace(r"\ ", r"\s+")
        if stem:
            part += r"\w*"
        if term[:1].isalnum():
            part = r"\b" + part
        if term[-1:].isalnum() and not stem:
            part += r"\b"
        parts.append(part)
    return re.compile("|".join(parts), re.I)


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return
    here = os.path.dirname(os.path.abspath(__file__))
    terms_path = sys.argv[2] if len(sys.argv) > 2 else os.path.join(here, "terms.txt")
    pattern = build_pattern(load_terms(terms_path))
    for path in sorted(glob.glob(sys.argv[1])):
        lines = open(path, encoding="utf-8", errors="replace").read().splitlines()
        hits = [i for i, line in enumerate(lines) if pattern.search(line)]
        if hits:
            print(f"\n##### {os.path.basename(path)} — {len(hits)} hit lines")
            shown = set()
            for i in hits:
                for j in range(max(0, i - 1), min(len(lines), i + 2)):
                    if j not in shown:
                        print((">> " if j == i else "   ") + lines[j][:300])
                        shown.add(j)


if __name__ == "__main__":
    main()

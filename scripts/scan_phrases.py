#!/usr/bin/env python3
"""Scan a CV or cover letter for AI-tell words, clichés and banned patterns.

Usage:
    python scan_phrases.py FILE [--type cv|letter] [--json]

FILE can be .txt, .md, .html or .pdf (PDF needs `pdftotext` or pypdf).
Exit code 0 = clean, 1 = hard violations found.
"""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

RULES = Path(__file__).resolve().parent.parent / "references" / "banned-phrases.json"

EMOJI_RE = re.compile("[\U0001F300-\U0001FAFF\U00002600-\U000027BF]")
PRONOUN_RE = re.compile(r"^\s*[-•*▪◦]?\s*(i|my|me)\b", re.I | re.M)
BULLET_RE = re.compile(r"^\s*[-•*▪◦]\s+", re.M)


def read_text(path: Path) -> str:
    suffix = path.suffix.lower()
    if suffix == ".pdf":
        try:
            return subprocess.run(["pdftotext", "-layout", str(path), "-"],
                                  capture_output=True, text=True, check=True).stdout
        except (FileNotFoundError, subprocess.CalledProcessError):
            from pypdf import PdfReader
            return "\n".join(p.extract_text() or "" for p in PdfReader(str(path)).pages)
    text = path.read_text(encoding="utf-8", errors="ignore")
    if suffix in (".html", ".htm"):
        text = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", text, flags=re.S | re.I)
        text = re.sub(r"<li[^>]*>", "\n• ", text, flags=re.I)
        text = re.sub(r"<br\s*/?>|</(p|div|h\d|li|tr)>", "\n", text, flags=re.I)
        text = re.sub(r"<[^>]+>", " ", text)
        text = re.sub(r"&nbsp;", " ", text)
        text = re.sub(r"&[a-z]+;", " ", text)
    return text


def find(term: str, text: str):
    pattern = r"(?<![\w-])" + re.escape(term).replace(r"\ ", r"\s+") + r"(?![\w-])"
    return [m.start() for m in re.finditer(pattern, text, re.I)]


def line_of(text: str, pos: int) -> str:
    start = text.rfind("\n", 0, pos) + 1
    end = text.find("\n", pos)
    return text[start:end if end != -1 else None].strip()[:140]


def scan(text: str, doc_type: str, rules: dict) -> dict:
    hard, soft = [], []
    for group, terms in rules["hard"].items():
        if group == "cover_letter_openers_closers" and doc_type == "cv":
            continue
        for term in terms:
            for pos in find(term, text):
                hard.append({"term": term, "group": group,
                             "suggest": rules["replace"].get(term.lower(), "rewrite or delete"),
                             "line": line_of(text, pos)})
    for term in rules["soft"]:
        hits = find(term, text)
        if len(hits) > 1:
            soft.append({"term": term, "count": len(hits),
                         "suggest": rules["replace"].get(term.lower(), "keep at most once")})

    limits = rules["pattern_limits"]
    pages = max(1, text.count("\f") + 1)
    patterns = []
    dashes = text.count("—")
    if dashes > limits["em_dash_per_page_max"] * pages:
        patterns.append(f"{dashes} em dashes (max {limits['em_dash_per_page_max'] * pages})")
    if text.count("!") > limits["exclamation_marks_max"]:
        patterns.append(f"{text.count('!')} exclamation mark(s)")
    if EMOJI_RE.search(text):
        patterns.append("emoji found")
    if re.search(r"\bnot only\b.{0,80}\bbut also\b", text, re.I | re.S):
        patterns.append("'not only … but also' construction")
    if re.search(r"\bit'?s not just\b", text, re.I):
        patterns.append("'it's not just X, it's Y' construction")
    if doc_type == "cv":
        n = len(PRONOUN_RE.findall(text))
        if n:
            patterns.append(f"{n} bullet(s) start with I/my/me")
        bullets, cur = [], None          # join wrapped bullet lines (PDF text breaks bullets across lines)
        for line in text.splitlines():
            if BULLET_RE.match(line):
                cur = line.strip()
                bullets.append(cur)
            elif cur is not None and line.strip() and line.startswith((" ", "\t")) and not line.strip().isupper():
                bullets[-1] = bullets[-1] + " " + line.strip()
            elif not line.strip():
                cur = None
            else:
                cur = None
        if len(bullets) >= 6:
            lens = [len(b.split()) for b in bullets]
            avg = sum(lens) / len(lens)
            spread = (sum((x - avg) ** 2 for x in lens) / len(lens)) ** 0.5
            if spread < 2.5:
                patterns.append(f"bullets all similar length (avg {avg:.0f} words, spread {spread:.1f}) — vary rhythm")
            with_num = sum(1 for b in bullets if re.search(r"\d", b))
            if with_num / len(bullets) < 0.5:
                patterns.append(f"only {with_num}/{len(bullets)} bullets carry a number — aim for half or more")
    if doc_type == "letter":
        words = len(re.findall(r"\b\w+\b", text))
        # whole page incl. header/recipient (~30–50 words) is counted
        if words > 450:
            patterns.append(f"letter is about {words} words (target 250–400 in the body)")
        elif words < 260:
            patterns.append(f"letter is about {words} words including header (body target 250–400): add one concrete detail")
    return {"hard": hard, "soft_overuse": soft, "patterns": patterns}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("--type", choices=["cv", "letter"], default="cv")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    rules = json.loads(RULES.read_text(encoding="utf-8"))
    report = scan(read_text(Path(a.file)), a.type, rules)
    if a.json:
        print(json.dumps(report, indent=2))
    else:
        print(f"Hard violations: {len(report['hard'])}")
        for h in report["hard"]:
            print(f"  ✗ '{h['term']}' ({h['group']}) → {h['suggest']}\n      in: {h['line']}")
        print(f"Soft words overused: {len(report['soft_overuse'])}")
        for s in report["soft_overuse"]:
            print(f"  ! '{s['term']}' ×{s['count']} → {s['suggest']}")
        print(f"Pattern issues: {len(report['patterns'])}")
        for p in report["patterns"]:
            print(f"  ! {p}")
        print("RESULT:", "CLEAN" if not report["hard"] else "FIX REQUIRED")
    sys.exit(1 if report["hard"] else 0)


if __name__ == "__main__":
    main()

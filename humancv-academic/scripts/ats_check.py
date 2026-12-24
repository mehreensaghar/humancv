#!/usr/bin/env python3
"""Check that a CV PDF will be read correctly by applicant tracking systems.

Usage:
    python ats_check.py CV.pdf [--content content.json] [--max-pages 2] [--json]

Checks: text layer present, fonts embedded (no Type 3), contact details in the
page body, standard headings, reading order (when --content is given), date
consistency, page count and a near-empty last page.
Exit code 0 = no FAIL, 1 = at least one FAIL.
"""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

STANDARD = {"summary", "profile", "experience", "work experience", "professional experience",
            "employment", "projects", "skills", "technical skills", "certifications",
            "licences", "licenses", "certifications and licences", "education", "languages",
            "awards", "volunteering", "leadership", "selected achievements", "publications",
            "training", "interests"}
CREATIVE = re.compile(r"\b(about me|my journey|what i bring|my toolkit|toolkit|my story|"
                      r"who i am|superpowers|career snapshot|a little about me)\b", re.I)
EMAIL = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")
PHONE = re.compile(r"\+?\d[\d\s().-]{7,}\d")
MONTH_DATE = re.compile(r"\b(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Sept|Oct|Nov|Dec)[a-z]*\.?\s+\d{4}\b")
NUM_DATE = re.compile(r"\b(0?[1-9]|1[0-2])/(\d{2}|\d{4})\b")


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True).stdout


def norm(s: str) -> str:
    s = s.replace("\u2019", "'").replace("\u2013", "-").replace("\u2014", "-")
    return re.sub(r"\s+", " ", s).strip().lower()


def page_fill(pdf: Path):
    """Fraction of page 1 height down to the last line of ink (approximate)."""
    try:
        from PIL import Image
        import tempfile, os
        with tempfile.TemporaryDirectory() as d:
            subprocess.run(["pdftoppm", "-r", "40", "-png", "-f", "1", "-l", "1", str(pdf),
                            os.path.join(d, "p")], check=True, capture_output=True)
            png = next(Path(d).glob("p*.png"))
            im = Image.open(png).convert("L")
            w, h = im.size
            px = im.load()
            last = max((y for y in range(h) if any(px[x, y] < 200 for x in range(0, w, 2))), default=0)
            return last / h
    except Exception:
        return None


def check(pdf: Path, content: dict | None, max_pages: int | None) -> list:
    results = []
    add = lambda level, name, msg: results.append({"level": level, "check": name, "detail": msg})

    info = run(["pdfinfo", str(pdf)])
    pages = int(re.search(r"Pages:\s+(\d+)", info).group(1)) if "Pages:" in info else 0
    text = run(["pdftotext", str(pdf), "-"])            # reading order, as most parsers see it
    pages_text = text.split("\f")

    # 1. Text layer
    if len(text.strip()) < 200:
        add("FAIL", "text layer", "Little or no extractable text: the PDF may be scanned or image-based.")
        return results
    add("PASS", "text layer", f"{len(text.split())} words extracted.")

    # 2. Fonts
    fonts = run(["pdffonts", str(pdf)]).splitlines()[2:]
    t3 = [f.split()[0] for f in fonts if "Type 3" in f]
    not_emb = [f.split()[0] for f in fonts if len(f.split()) > 3 and " no " in f]
    if t3:
        add("WARN", "fonts", f"Type 3 fonts ({', '.join(sorted(set(t3)))}) can extract badly in some ATS. Use static TrueType fonts.")
    elif not_emb:
        add("WARN", "fonts", f"Fonts not embedded: {', '.join(not_emb)}")
    else:
        add("PASS", "fonts", "All fonts embedded TrueType/CID.")

    # 3. Contact in body, near the top of page 1
    top = "\n".join(pages_text[0].splitlines()[:15]) if pages_text else ""
    e, p = EMAIL.search(top), PHONE.search(top)
    if e and p:
        add("PASS", "contact", "Email and phone found at the top of page 1.")
    else:
        missing = [n for n, m in (("email", e), ("phone", p)) if not m]
        level = "FAIL" if "email" in missing else "WARN"
        add(level, "contact", f"Not found at top of page 1: {', '.join(missing)}. Keep contact in the page body, not a header/footer.")
    if len(EMAIL.findall(text)) > 1 and len(set(EMAIL.findall(text))) == 1:
        add("WARN", "contact", "Email appears more than once (repeated header?).")

    # 4. Headings
    if CREATIVE.search(text):
        add("WARN", "headings", f"Non-standard heading found: '{CREATIVE.search(text).group(0)}'. Use Experience, Skills, Education, etc.")
    lowered = norm(text)
    must = {"experience": ("experience", "employment"), "education": ("education",), "skills": ("skills",)}
    missing = [k for k, alts in must.items() if not any(a in lowered for a in alts)]
    if missing:
        add("WARN", "headings", f"Standard heading(s) not found: {', '.join(missing)}.")
    else:
        add("PASS", "headings", "Experience, Education and Skills headings found.")

    # 5. Reading order (needs the source content)
    if content:
        titles = [s.get("title", "") for s in content.get("sections", [])]
        pos = [lowered.find(norm(t)) for t in titles]
        found = [(t, p) for t, p in zip(titles, pos) if p >= 0]
        lost = [t for t, p in zip(titles, pos) if p < 0]
        if lost:
            add("FAIL", "sections", f"Section title(s) missing from extracted text: {', '.join(lost)}")
        bullets = []
        for s in content.get("sections", []):
            for item in s.get("items", []) if isinstance(s.get("items"), list) else []:
                if isinstance(item, dict):
                    bullets += [b["text"] if isinstance(b, dict) else b for b in item.get("bullets", [])]
        cursor, broken, absent = 0, [], []
        for b in bullets:
            i = -1
            for probe in (norm(b)[:40], " ".join(norm(b).split()[:5])):
                i = lowered.find(probe, cursor)          # next occurrence after the previous bullet
                if i < 0 and lowered.find(probe) >= 0:
                    i = lowered.find(probe)              # exists, but earlier: out of order
                if i >= 0:
                    break
            if i < 0:
                absent.append(b[:50])
            elif i < cursor:
                broken.append(b[:50])
            else:
                cursor = i
        if absent:
            add("FAIL", "reading order", f"{len(absent)} bullet(s) not found intact, e.g. '{absent[0]}…' (text may be scrambled across columns).")
        elif broken:
            add("WARN", "reading order", f"{len(broken)} bullet(s) read out of order, e.g. '{broken[0]}…'.")
        else:
            add("PASS", "reading order", f"All {len(bullets)} bullets extracted intact and in order.")

    # 6. Dates
    m, n = len(MONTH_DATE.findall(text)), len(NUM_DATE.findall(text))
    if m and n:
        add("WARN", "dates", f"Mixed date formats ({m} 'Mon YYYY', {n} 'MM/YY'). Use one format.")
    else:
        add("PASS", "dates", "Date format consistent.")

    # 7. Pages
    if max_pages and pages > max_pages:
        add("FAIL", "length", f"{pages} pages; limit is {max_pages}.")
    else:
        add("PASS", "length", f"{pages} page(s).")
    if pages == 1:
        fill = page_fill(pdf)
        if fill is not None and fill < 0.75:
            add("WARN", "page fill", f"Page is about {fill:.0%} full. Add a relevant project, achievement or skill "
                "from the master CV, or switch off 'compact'. Never pad with filler.")
        elif fill is not None:
            add("PASS", "page fill", f"Page is about {fill:.0%} full.")
    if pages > 1:
        first_lines = [l for l in pages_text[0].splitlines() if l.strip()]
        last_lines = [l for l in pages_text[pages - 1].splitlines() if l.strip()]
        if len(last_lines) < max(5, 0.25 * len(first_lines)):
            add("WARN", "last page", f"Last page is under a quarter full ({len(last_lines)} lines). "
                "Trim to fewer pages, use 'compact', or move content.")
    return results


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pdf")
    ap.add_argument("--content", help="content JSON used to render the PDF (enables reading-order check)")
    ap.add_argument("--max-pages", type=int)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    content = json.loads(Path(a.content).read_text(encoding="utf-8")) if a.content else None
    res = check(Path(a.pdf), content, a.max_pages)
    if a.json:
        print(json.dumps(res, indent=2))
    else:
        for r in res:
            mark = {"PASS": "✓", "WARN": "!", "FAIL": "✗"}[r["level"]]
            print(f"  {mark} {r['level']:4}  {r['check']:<14} {r['detail']}")
        fails = sum(r["level"] == "FAIL" for r in res)
        print("RESULT:", "PASS" if not fails else f"FAIL ({fails})")
    sys.exit(1 if any(r["level"] == "FAIL" for r in res) else 0)


if __name__ == "__main__":
    main()

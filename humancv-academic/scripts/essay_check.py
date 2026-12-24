#!/usr/bin/env python3
"""Check scholarship essays, statements and motivation letters against a programme's rules.

Usage:
    python essay_check.py --program chevening \
        --essay leadership=leadership.txt --essay networking=networking.txt \
        --essay course=course.txt --essay career=career.txt [--home Pakistan] \
        [--avoid "Germany,TU Munich"] [--must "modules,Chevening network"] [--json]

Checks per essay: length against references/programs/limits.json (words, characters or
estimated pages), banned phrases (scan_phrases.py with the academic list), wrong-country
and avoided names, required mentions, Fulbright-style "no university names".
Across essays: repeated sentences and heavy text overlap (Chevening invalidates repeats).
Exit code 0 = no FAIL, 1 = at least one FAIL.
"""
import argparse
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from scan_phrases import read_text, scan  # noqa: E402

LIMITS = json.loads((HERE.parent / "references" / "programs" / "limits.json").read_text(encoding="utf-8"))
RULES = json.loads((HERE.parent / "references" / "banned-phrases.json").read_text(encoding="utf-8"))
WORDS_PER_PAGE = 500

COUNTRIES = ["Germany", "United Kingdom", "UK", "England", "Scotland", "United States", "USA", "America",
             "Canada", "Australia", "Japan", "Korea", "South Korea", "China", "Hungary", "Türkiye", "Turkey",
             "France", "Italy", "Spain", "Netherlands", "Sweden", "Norway", "Finland", "Denmark", "Belgium",
             "Austria", "Switzerland", "Ireland", "Portugal", "Poland", "Czech Republic", "New Zealand"]
ALIASES = {"United Kingdom": {"UK", "England", "Scotland", "Britain", "British"},
           "United States": {"USA", "America", "American", "US"},
           "South Korea": {"Korea", "Korean"}, "Türkiye": {"Turkey", "Turkish"},
           "Germany": {"German"}, "Japan": {"Japanese"}, "Hungary": {"Hungarian"}}


def counts(text: str) -> dict:
    words = len(re.findall(r"\b[\w'’-]+\b", text))
    return {"words": words, "chars": len(text.strip()), "pages": round(words / WORDS_PER_PAGE, 2)}


def sentences(text: str):
    parts = re.split(r"(?<=[.!?])\s+", re.sub(r"\s+", " ", text))
    return [p.strip().lower() for p in parts if len(p.split()) >= 8]


def shingles(text: str, n=6):
    w = re.findall(r"[a-z0-9']+", text.lower())
    return {" ".join(w[i:i + n]) for i in range(len(w) - n + 1)}


def name_hits(text: str, name: str) -> bool:
    return re.search(r"(?<![\w-])" + re.escape(name) + r"(?![\w-])", text, re.I) is not None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--program", required=True, help=f"one of: {', '.join(k for k in LIMITS if not k.startswith('_'))}")
    ap.add_argument("--essay", action="append", required=True, help="id=path (id from limits.json, or any id)")
    ap.add_argument("--home", help="applicant's home country (allowed to appear)")
    ap.add_argument("--avoid", default="", help="comma-separated names that must not appear (other programmes, universities)")
    ap.add_argument("--must", default="", help="comma-separated terms each essay should mention")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()

    prog = LIMITS.get(a.program)
    if not prog:
        sys.exit(f"unknown programme '{a.program}'. Options: {', '.join(k for k in LIMITS if not k.startswith('_'))}")
    unit = prog.get("unit", "words")
    target_country = prog.get("country")
    allowed = set()
    for c in filter(None, [target_country, a.home]):
        allowed |= {c} | ALIASES.get(c, set())

    essays = {}
    for spec in a.essay:
        eid, _, path = spec.partition("=")
        essays[eid] = read_text(Path(path))

    results = []
    add = lambda level, where, msg: results.append({"level": level, "where": where, "detail": msg})

    for eid, text in essays.items():
        c = counts(text)
        lim = prog.get("essays", {}).get(eid) or (next(iter(prog["essays"].values())) if len(prog.get("essays", {})) == 1 else None)
        val = c[unit]
        label = {"words": "words", "chars": "characters", "pages": "pages (est.)"}[unit]
        if lim:
            lo, hi = lim.get("min"), lim.get("max")
            if hi is not None and val > hi:
                add("FAIL", eid, f"{val} {label}; maximum is {hi}.")
            elif lo is not None and val < lo:
                add("FAIL", eid, f"{val} {label}; minimum is {lo}" + (" (below minimum can make the application ineligible)." if a.program == "chevening" else "."))
            else:
                rng = f"{lo or 0}–{hi}" if hi else f"≥{lo}"
                add("PASS", eid, f"{val} {label} (limit {rng}).")
            if lim.get("note"):
                add("NOTE", eid, lim["note"])
        else:
            add("NOTE", eid, f"{c['words']} words, {c['chars']} characters, ~{c['pages']} pages. No limit on file for '{eid}'.")
        if unit == "words" and lim and lim.get("max") and val < 0.7 * lim["max"] and a.program in ("commonwealth", "chevening"):
            add("WARN", eid, f"Uses {val} of {lim['max']} words. Readers say short answers rarely persuade; use the space for evidence.")

        rep = scan(text, "letter", RULES)
        if rep["hard"]:
            terms = sorted({h["term"] for h in rep["hard"]})
            add("FAIL", eid, f"Banned phrases: {', '.join(terms[:8])}" + (" …" if len(terms) > 8 else ""))
        for p in rep["patterns"]:
            if "letter is" in p:  # length handled above
                continue
            add("WARN", eid, p)
        for s in rep["soft_overuse"]:
            add("WARN", eid, f"'{s['term']}' used {s['count']}×")

        others = [x for x in COUNTRIES if x not in allowed and name_hits(text, x)]
        if others:
            add("WARN", eid, f"Mentions other countries: {', '.join(others)}. Fine if intended; a reused letter often leaves these in.")
        for name in filter(None, (s.strip() for s in a.avoid.split(","))):
            if name_hits(text, name):
                add("FAIL", eid, f"Contains '{name}', which you marked to avoid (wrong programme or university?).")
        for term in filter(None, (s.strip() for s in a.must.split(","))):
            if not name_hits(text, term):
                add("WARN", eid, f"Doesn't mention '{term}'.")
        if prog.get("forbid_university_names") and eid.startswith("study"):
            unis = set(re.findall(r"\b(?:University of [A-Z][\w-]+(?: [A-Z][\w-]+)*|[A-Z][\w-]+ University|MIT|Stanford|Harvard|Yale|Princeton|Berkeley|Columbia)\b", text))
            if unis:
                add("FAIL", eid, f"Names universities ({', '.join(sorted(unis))}). Fulbright study objectives must not name specific US universities.")

    ids = list(essays)
    for i in range(len(ids)):
        for j in range(i + 1, len(ids)):
            x, y = essays[ids[i]], essays[ids[j]]
            same = set(sentences(x)) & set(sentences(y))
            sx, sy = shingles(x), shingles(y)
            jac = len(sx & sy) / max(1, len(sx | sy))
            where = f"{ids[i]} ↔ {ids[j]}"
            if same:
                lvl = "FAIL" if prog.get("no_repeat_across_essays") else "WARN"
                add(lvl, where, f"{len(same)} identical sentence(s), e.g. '{next(iter(same))[:80]}…'")
            elif jac > 0.08:
                lvl = "FAIL" if prog.get("no_repeat_across_essays") else "WARN"
                add(lvl, where, f"Heavy overlap ({jac:.0%} shared phrasing). Use a different main story in each essay.")

    if prog.get("ai_policy") == "prohibited":
        add("NOTE", "programme", "This programme prohibits AI-generated answers. Make sure the final text is the applicant's own.")

    if a.json:
        print(json.dumps(results, indent=2, ensure_ascii=False))
    else:
        mark = {"PASS": "✓", "WARN": "!", "FAIL": "✗", "NOTE": "·"}
        for r in results:
            print(f"  {mark[r['level']]} {r['level']:4}  {r['where']:<22} {r['detail']}")
        fails = sum(r["level"] == "FAIL" for r in results)
        print("RESULT:", "PASS" if not fails else f"FAIL ({fails})")
    sys.exit(1 if any(r["level"] == "FAIL" for r in results) else 0)


if __name__ == "__main__":
    main()

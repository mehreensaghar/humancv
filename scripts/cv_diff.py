#!/usr/bin/env python3
"""List what changed between two CV content JSON files, for the change log.

Usage:
    python cv_diff.py old.json new.json
"""
import difflib
import json
import sys
from pathlib import Path


def text(b):
    return b["text"] if isinstance(b, dict) else str(b)


def index(data):
    out = {}
    for s in data.get("sections", []):
        title = s.get("title", s.get("kind"))
        entry = {"kind": s.get("kind"), "text": s.get("text"), "items": {}}
        if s.get("kind") == "skills":
            for g in s.get("groups", []):
                entry["items"][g.get("label") or "skills"] = list(g.get("items", []))
        elif isinstance(s.get("items"), list):
            for i, it in enumerate(s["items"]):
                if isinstance(it, dict):
                    key = it.get("name") or ", ".join(x for x in (it.get("title"), it.get("org")) if x) or f"#{i+1}"
                    entry["items"][key] = [text(b) for b in it.get("bullets", [])] + ([it["text"]] if it.get("text") else [])
                else:
                    entry["items"][str(it)] = []
        out[title] = entry
    return out


def short(s, n=70):
    return s if len(s) <= n else s[: n - 1] + "…"


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    old = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    new = json.loads(Path(sys.argv[2]).read_text(encoding="utf-8"))
    a, b = index(old), index(new)
    lines = []

    if list(a) != list(b) and set(a) == set(b):
        lines.append(f"Section order: {' > '.join(a)}  →  {' > '.join(b)}")
    for t in b:
        if t not in a:
            lines.append(f"+ Section added: {t}")
    for t in a:
        if t not in b:
            lines.append(f"- Section removed: {t}")

    for t in (x for x in b if x in a):
        sa, sb = a[t], b[t]
        if sa["text"] != sb["text"] and (sa["text"] or sb["text"]):
            lines.append(f"~ {t}: text rewritten")
        for k in sb["items"]:
            if k not in sa["items"]:
                lines.append(f"+ {t}: added '{short(k, 50)}'")
        for k in sa["items"]:
            if k not in sb["items"]:
                lines.append(f"- {t}: removed '{short(k, 50)}'")
        if list(sa["items"]) != list(sb["items"]) and set(sa["items"]) == set(sb["items"]):
            lines.append(f"~ {t}: items reordered")
        for k in (x for x in sb["items"] if x in sa["items"]):
            old_b, new_b = sa["items"][k], sb["items"][k]
            if old_b == new_b:
                continue
            label = f"{t}/{short(k, 30)}"
            common = [x for x in new_b if x in old_b]
            kept_order = [x for x in old_b if x in new_b]
            for x in common:  # bullets kept but in a new position
                if common.index(x) != kept_order.index(x) and kept_order.index(x) > common.index(x):
                    lines.append(f"↕ {label}: moved up '{short(x, 50)}' (now #{new_b.index(x) + 1})")
            removed = [x for x in old_b if x not in new_b]
            added = [x for x in new_b if x not in old_b]
            for r in list(removed):  # pair similar removed/added bullets as rewrites
                best = max(added, key=lambda a_: difflib.SequenceMatcher(a=r, b=a_).ratio(), default=None)
                if best and difflib.SequenceMatcher(a=r, b=best).ratio() >= 0.5:
                    lines.append(f"~ {label}: '{short(r, 40)}' → '{short(best, 60)}'")
                    removed.remove(r)
                    added.remove(best)
            lines += [f"- {label}: '{short(x)}'" for x in removed]
            lines += [f"+ {label}: '{short(x)}'" for x in added]

    for key in ("style", "accent", "paper", "photo", "sidebar", "compact"):
        if old.get("meta", {}).get(key) != new.get("meta", {}).get(key):
            lines.append(f"~ meta.{key}: {old.get('meta', {}).get(key)} → {new.get('meta', {}).get(key)}")

    print("\n".join(lines) if lines else "No changes.")


if __name__ == "__main__":
    main()

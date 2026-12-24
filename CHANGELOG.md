# Changelog

## Unreleased (academic branch)
- New skill **humancv-academic**: SOPs, personal statements, motivation letters, scholarship essays, PhD proposals, supervisor emails, academic CVs
- 14 programme packs with checked dates and sources; `limits.json` for numeric rules
- Story bank, refine-first workflow, academic voice rules, what-wins checklist
- `essay_check.py`: limits, banned clichés, cross-essay repetition, wrong-name and university-name checks

## v1.0.0 — 2026-12-21
First public release.

- **Modes:** build, tailor, audit, letter, edit, restyle
- **Master CV:** keep everything once; cut a version per job description with 0–3 relevance scoring and selection rules (never drops a recent job)
- **Chat edits** with numbered versions, undo and a change log (`cv_diff.py`)
- **Scoring:** 6 measures → light tailor / heavy rewrite / rebuild
- **12 domain packs** with global, Pakistan and Gulf credentials
- **Voice rules** and a ~100-term ban list enforced by `scan_phrases.py`
- **6 styles** (`classic`, `modern`, `minimal`, `bold`, `executive`, `ats-safe`) + modifiers (`accent`, `a4`/`letter`, `photo`, `sidebar`, `compact`)
- **PDF rendering** with bundled static TrueType fonts (no Type 3), designed + ATS-safe copy
- **ATS checks** (`ats_check.py`): text layer, fonts, contact placement, standard headings, reading order, dates, page count, page fill
- Regional norms for US/UK, EU, Gulf and Pakistan

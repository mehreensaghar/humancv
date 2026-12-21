---
name: humancv
description: Write, tailor, edit, score or restyle CVs/resumes and cover letters (including picking which jobs and projects fit a job description) for corporate jobs in any field and region, in a human voice, as designed and ATS-safe PDFs. Use for job applications, internships and career changes. Not for academic CVs, statements of purpose, scholarship or research applications.
---

# HumanCV: CVs and cover letters that sound like a person wrote them

Produce CVs and cover letters that read like a capable person wrote them: specific, plain, honest and checkable, never generic. Every output is a text-based PDF that passes the bundled voice and ATS checks.

## Reference files (load only what the step needs)
| File | Load when |
|---|---|
| `references/domains/_index.md` → one or two domain packs | Step 2, once the target role is known |
| `references/scoring.md` | Step 3, if the user gave an existing CV |
| `references/editing.md` | Master CV, picking content per job description, chat edits (modes **tailor** and **edit**) |
| `references/voice-rules.md` | Step 4, before writing anything |
| `references/content-schema.md` | Step 5, writing the content JSON |
| `references/formatting-rules.md`, `references/styles.md` | Step 5, choosing style, length and regional norms |
| `references/banned-phrases.json` | Read by `scan_phrases.py`; check it if unsure about a word |

## Modes
Work out the mode from the request. If unclear, ask once.

| Mode | Trigger examples | Output |
|---|---|---|
| **build** | "make me a CV", "I don't have a resume", raw notes or LinkedIn text | New CV (+ letter if asked) |
| **tailor** | "tailor my CV to this job", CV + job description | Scorecard → tailored CV (+ letter) |
| **audit** | "review / score my CV", "what's wrong with my resume" | Scorecard + prioritised fixes. No rewrite unless asked |
| **letter** | "write a cover letter for…" | Cover letter matching the CV's style |
| **edit** | "swap this project", "make bullet 2 stronger", "shorten to 1 page", "make it sound more senior" | Updated CV + short change log |
| **restyle** | "make it look more modern", "convert to ATS-friendly" | Same content, new style |

## Step 1 — Intake
Collect, asking only for what's missing, in one short message:
1. **Target**: job description (paste or link), or at least role + company + seniority
2. **Material**: existing CV (file or text) or raw experience: roles, dates, what they did, results, tools, education, certifications
3. **Region** where the job is (drives photo, personal details, paper size, length, spelling)
4. *Optional*: style keyword, accent colour, page limit, cover letter yes/no

If the user can't share a job description, use the domain pack's keyword bank as the target.

## Step 2 — Domain pack
Read `references/domains/_index.md`, then load only the matching pack (two if the role spans fields). Use its section order, keyword bank, credentials and "what to measure" list.

## Step 2b — Master CV (tailor, edit, and any repeat use)
Follow `references/editing.md` part A. Keep everything the user has done in `master.json`; every job gets its own `content-<company>-<role>.json` cut from it. Add new facts to the master whenever the user gives them. Never delete from the master unless asked.

## Step 3 — Score and decide (tailor / audit / any existing CV)
Follow `references/scoring.md`: gates → six measures → **REBUILD / HEAVY REWRITE / LIGHT TAILOR**. Show the scorecard (3–4 lines) and the decision, then list gap questions for missing evidence. Wait for answers if gaps affect must-haves; otherwise continue and mark gaps with `[ADD: …]`.

## Step 3b — Select content for this JD (tailor)
Follow `references/editing.md` part B. Score every role, project and bullet 0–3 against the JD's must-haves, apply the selection rules (never drop a recent job; include only projects scoring 2–3; JD-matching bullets first), and show the selection table. Proceed when the user agrees, or straight away if they said "just do it".

## Step 4 — Write
Follow `references/voice-rules.md` exactly. Key rules:
- **Never invent** employers, titles, dates, numbers, tools or results. Unknown number → ask, or write `[ADD: …]`.
- Bullet = verb → what (+ tool/context) → result with a number. 3–5 for recent roles; at least half carry a number.
- Mirror the job description's exact terms for skills and titles; don't stuff keywords.
- Summary: 2–3 lines, no pronouns, no adjective lists.
- Cover letter: 250–400 words; opening only this person could write; one story; one true fact about the company; plain ask.
- Keep the user's natural phrasing where it is clear.

## Step 5 — Build the content JSON and render
1. Write `content.json` per `references/content-schema.md` (sections in the domain pack's order, standard headings, one date format).
2. Choose style: user's keyword, else the domain default in `references/styles.md`. Apply regional norms from `formatting-rules.md` (photo, personal details, paper, length).
3. Render:
```bash
python scripts/render_pdf.py content.json --doc cv --out "Firstname-Lastname-CV.pdf" --ats-copy
python scripts/render_pdf.py content.json --doc letter --out "Firstname-Lastname-Cover-Letter.pdf"
```
`--ats-copy` also writes `*-ATS.pdf` (plain single column) for job-portal uploads. Options: `--style`, `--paper a4|letter`, `--accent "#0F766E"`. Modifiers `photo`, `sidebar`, `compact` go in `meta`.

## Step 6 — Check (loop until clean)
```bash
python scripts/scan_phrases.py "Firstname-Lastname-CV.pdf" --type cv
python scripts/scan_phrases.py "Firstname-Lastname-Cover-Letter.pdf" --type letter
python scripts/ats_check.py "Firstname-Lastname-CV.pdf" --content content.json --max-pages N
python scripts/ats_check.py "Firstname-Lastname-CV-ATS.pdf" --content content.json --max-pages N
```
- Fix every **hard violation** and every **FAIL**, re-render, re-run. Fix WARNs unless there's a good reason (state it).
- Too long → tighten wording and cut weak bullets first; then `compact`; never go below 10 pt or 0.75 in margins.
- `ats_check.py` also reports page fill. A one-page CV under 75% full → add relevant items from the master; never pad.
- Look at the rendered pages (convert to PNG) before delivering: no orphaned headings, no near-empty last page, nothing clipped.
- Before final delivery, no `[ADD: …]` markers may remain unless the user chose to leave them.

## Edit loop (mode **edit**, or any follow-up change)
Follow `references/editing.md` part C. Save the current version, change only what was asked, re-render, re-run both checks, then run `python scripts/cv_diff.py old.json new.json` and reply with a 2–6 line change log plus the check results. Keep numbered versions so "undo" works.

## Step 7 — Deliver
Send: designed CV PDF, ATS-safe CV PDF, cover letter PDF (if asked). In the reply: the before → after score line (tailor mode), which file to use where (designed = email or direct send; ATS = portal upload), and any open gaps. Keep it short.

## Defaults
- Style by domain (`styles.md`); `ats-safe` copy always produced for CVs
- A4, except US/Canada → Letter
- 1 page under 5 years' experience; 2 pages for 5+ years or managers
- UK spelling unless the job is US-based or the ad uses US spelling
- No photo unless the region expects it (Gulf, Germany) and the user supplies one

## Setup (first run only)
```bash
pip install jinja2 playwright pypdf
python -m playwright install chromium
# poppler-utils (pdftotext, pdfinfo, pdffonts) for the checks
```
Fonts are bundled in `assets/fonts/` (SIL OFL), so output looks the same on any machine.

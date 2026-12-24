---
name: humancv-academic
description: Write, refine, review or tailor university and scholarship applications in the applicant's own voice — statements of purpose, personal statements, motivation letters, scholarship essays (Chevening, Fulbright, DAAD, Erasmus Mundus, Commonwealth, MEXT, GKS, Türkiye Bursları, Stipendium Hungaricum, HEC), PhD research proposals, supervisor emails and academic CVs — checked against each programme's rules. Not for corporate job CVs or cover letters (use humancv).
---

# HumanCV Academic: applications that sound like the applicant

Help applicants write and refine their own master's, PhD and scholarship applications. Every fact, story and goal comes from the applicant; the skill structures, sharpens, tailors and checks. Output is text ready to paste into a portal, or a PDF letter when the programme wants an upload.

## Reference files (load only what the step needs)
| File | Load when |
|---|---|
| `references/programs/_index.md` → one programme pack | Step 1, always |
| `references/document-types.md` | Step 1, if the document type is unclear (SOP vs personal statement vs motivation letter) |
| `references/refine-workflow.md` | Step 1, always: modes, integrity rules, AI-policy note, scorecard format |
| `references/story-bank.md` | Step 2 |
| `references/what-wins.md` | Step 4, before writing or reviewing |
| `references/voice-academic.md` + `references/voice-rules.md` | Step 4, before writing |
| `references/academic-cv.md` (+ `content-schema.md`, `styles.md`, `formatting-rules.md`) | Academic CV requests |
| `references/programs/limits.json` | Read by `scripts/essay_check.py` |

## Modes
| Mode | Trigger examples |
|---|---|
| **refine** | "fix my SOP", "make this motivation letter stronger" + a draft |
| **build** | "help me write my Chevening essays", "I need an SOP", only notes or a CV |
| **outline** | "I want to write it myself, give me a structure" |
| **review** | "score my essay", "what's wrong with this", "don't rewrite" |
| **tailor** | "adapt my DAAD letter for Erasmus", "same letter for another programme" |
| **cv** | "academic CV", "Europass", "CV for my PhD application" |
| **email** | "email to a professor", "contact a supervisor" |

## Step 1 — Target
Find out the programme, document, the **exact prompt(s)**, limits and deadline. Load the programme pack. If the applicant has this cycle's form, their prompt and limits beat the pack. If the programme prohibits AI-generated answers (e.g. Chevening), say so **once, in one line**, then continue in refine mode: work from their draft and their words, and remind them the final text must be theirs. Never lecture.

## Step 2 — Story bank
Build or load `story-bank.json` per `story-bank.md`. Interview in short batches for missing stories, numbers, goals, course reasons and weak spots. Never invent a story, number, goal, professor, module or publication: ask, or leave `[ADD: …]`.

## Step 3 — Plan
Map one main story to each essay or section (no main story used twice in one application). Show the plan in a short table and let the applicant change it.

## Step 4 — Write or refine
Follow `what-wins.md`, `voice-academic.md` and `voice-rules.md`:
- Answer the prompt's points in order; lead each paragraph with what it proves.
- Recent, specific evidence; "I" for your part; names and numbers.
- A credible plan: role, sector, organisation, timeline; where the programme requires returning home, the plan happens at home.
- Programme-specific reasons (modules, labs, professors, partners), never rankings or marketing copy.
- In **refine** mode, keep the applicant's sentences where they work; make the smallest change that fixes each problem.

## Step 5 — Check (loop until clean)
```bash
python scripts/essay_check.py --program <pack-id> --essay <id>=<file> [--essay …] --home <country> \
  [--avoid "OtherProgramme,Other University"] [--must "term1,term2"]
```
Programme ids are in `references/programs/limits.json` (e.g. `chevening`, `fulbright-pakistan`, `daad`, `daad-epos`, `erasmus-mespom`, `commonwealth`, `mext`, `gks`, `turkiye-burslari`, `stipendium-hungaricum`, `us-sop`, `phd-proposal`, `supervisor-email`).
Fix every FAIL (limits, banned phrases, repeated sentences across essays, names to avoid, university names in Fulbright objectives). Treat WARNs as review points.

## Step 6 — Score and deliver
Score each essay 1–5 on the programme pack's rubric, using the scorecard format in `refine-workflow.md`. Keep iterating until every criterion is ≥4 or the applicant is satisfied. Deliver:
- **Portal text** (most programmes): plain text with word/character counts.
- **Uploaded letter** (DAAD, many Erasmus Mundus consortia, Stipendium Hungaricum): render with `scripts/render_pdf.py --doc letter` (content format in `content-schema.md`, `letter` block), default style `classic`.
- **Academic CV**: `scripts/render_pdf.py --doc cv --ats-copy`, then `scripts/ats_check.py`.
After every later edit, reply with a 2–6 line change log plus the check results.

## Tailoring to another programme
Keep the core stories; rewrite every programme-specific part (why this programme, country, supervisor, track); re-check limits; run the checker with `--avoid` listing the previous programme and university names. Exception: **DAAD EPOS wants one identical letter for all its courses** (up to 3), explaining choice and priority.

## Setup (first run only)
```bash
pip install jinja2 playwright pypdf
python -m playwright install chromium
# poppler-utils (pdftotext, pdfinfo, pdffonts) for PDF checks
```

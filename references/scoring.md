# Scoring an existing CV and deciding what to do

Run this whenever the user gives an existing CV. Do it from the CV text and the job description (JD). If there is no JD, score against the target role using its domain pack's keyword bank.

Show the user the scorecard (short table) and the decision before rewriting. If they disagree with the decision, follow them.

## Step 1 — Gates (check first; any "yes" = REBUILD)
- No usable CV (none given, or only a LinkedIn headline / a few lines)
- Wrong document type for the target (an academic CV for a corporate job, a 5-page CV for a US role)
- Career change: target domain differs from the domain of most of the CV
- Content is more than ~5 years out of date with nothing recent

## Step 2 — Six measures (0–100 each)

| # | Measure | How to score | Weight |
|---|---|---|---|
| R | **Relevance** | % of CV lines (bullets, summary, projects) that would matter to this hiring manager | 25% |
| C | **JD coverage** | List the JD's must-have skills/requirements (usually 6–12). % that the CV backs with evidence (not just a keyword in Skills) | 25% |
| I | **Impact density** | % of bullets with a number or concrete outcome | 20% |
| F | **Format fit** | Start at 100. −15 each: wrong length for level/region; non-standard headings; contact in header/footer; inconsistent dates; wrong region norms (photo/personal details); Education above Experience with 2+ yrs; text in images | 10% |
| V | **Voice** | Start at 100. −5 per hard violation from `scan_phrases.py`, −2 per soft overuse, −5 per pattern issue | 10% |
| P | **Parse** | 100 if text extracts in reading order with all sections; 60 if order is scrambled; 0 if image/scanned | 10% |

**Overall = 0.25R + 0.25C + 0.20I + 0.10F + 0.10V + 0.10P**

Round to whole numbers. When unsure between two values, pick the lower — under-scoring leads to more work, over-scoring leads to a weak application.

## Step 3 — Decision

| Decision | Rule | What you change |
|---|---|---|
| **REBUILD** | Any gate is hit, **or** R < 40, **or** Overall < 45 | New structure from scratch using the domain pack's section order. Reuse only facts from the old CV; re-interview the user for missing numbers and achievements. |
| **HEAVY REWRITE** | R 40–69, **or** C < 60, **or** I < 40, **or** Overall 45–69 | Keep the work history skeleton. Rewrite the summary and most bullets; reorder sections; cut irrelevant content; add missing evidence for JD must-haves (ask the user for it). |
| **LIGHT TAILOR** | R ≥ 70 **and** C ≥ 60 **and** Overall ≥ 70 | Rewrite the summary for this JD; reorder bullets so JD-matching ones come first; mirror the JD's exact terms; fix any voice/format issues. Leave the rest. |

If V < 70 or F < 70 in any decision, also fix all voice and format issues, even in a light tailor.

## Step 4 — Gap questions
For every JD must-have with no evidence, ask one plain question, e.g.:
- "The role asks for stakeholder reporting. Have you presented results to managers or clients? How often, to whom?"
- "Any numbers for the dashboard — how many users, or how much time it saved?"

Never fill a gap by inventing. If the user has no evidence for a must-have, leave it out of the CV and (optionally) address it honestly in the cover letter as something they are learning.

## Scorecard format to show the user
```
CV score for: [Role] at [Company]
Relevance 62 · JD coverage 50 · Impact 30 · Format 70 · Voice 75 · Parse 100
Overall 56 → HEAVY REWRITE
Biggest gaps: no evidence for SQL and stakeholder reporting; 2 of 14 bullets have numbers.
```

## After rewriting
Re-score the new version (same method) and show before → after in one line. Target: Overall ≥ 80, Voice = 100, Parse = 100.

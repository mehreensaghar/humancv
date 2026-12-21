# Editing: master CV, per-job selection, and chat edits

Users don't keep one CV. They keep a full record of everything they've done and send a different cut to each job. This file covers how to (A) build that record, (B) pick what goes into each job's version, and (C) handle back-and-forth edits.

---

## A. The master CV (`master.json`)
One file per user holding **everything**: every role, every project, every bullet they've ever written or told you, every skill and certification. It uses the same format as `content-schema.md`, plus optional fields on any entry or bullet:

```json
{ "title": "AI Engineer", "org": "Acme", "start": "Jan 2025", "end": "Present",
  "id": "acme-ai",
  "tags": ["llm", "agents", "python", "stakeholders"],
  "bullets": [
    { "text": "Built a multi-agent Q&A tool used by 4 internal teams.", "tags": ["llm", "agents"] },
    "Plain string bullets are fine too."
  ] }
```
(Bullets may be strings or objects with `text` + `tags`. The renderer accepts both.)

Rules:
- **Create it** from whatever the user gives: old CVs (PDF/DOCX → extract text), LinkedIn text, notes, answers to your questions. Merge duplicates; keep the strongest wording of each fact.
- **Grow it**: when the user gives a new fact in any session (a number, a project, a result), add it to the master as well as the tailored copy.
- **Never delete** from the master unless the user asks. Tailored versions drop things; the master keeps them.
- Save tailored versions as `content-<company>-<role>.json`. Never overwrite the master with a tailored version.

## B. Selecting content for a job description

### 1. Read the JD
Pull out **must-haves** (requirements, "you will", core tools) and **nice-to-haves** (preferred, bonus). Usually 6–12 must-haves. Note the seniority, the domain and the exact terms used.

### 2. Score every item 0–3 against the JD
| Score | Meaning |
|---|---|
| 3 | Directly proves a must-have (same task, tool or outcome) |
| 2 | Proves a nice-to-have, or a must-have in a nearby context |
| 1 | Shows general ability (leadership, ownership) with no direct match |
| 0 | Not relevant to this job |

Score roles, projects **and** individual bullets.

### 3. Apply the selection rules
**Work experience**
- **Never drop a role from the last ~10 years.** A missing job looks like a gap. Change how much space it gets instead.
- Role scoring 3 → 4–5 bullets. Score 2 → 2–3 bullets. Score 1 → 1–2 bullets. Score 0 → title, company and dates only, or fold several old ones into one "Earlier experience" line.
- Within each role, put the highest-scoring bullets first.
- Rewrite bullets to use the JD's terms **only where the fact is the same** (e.g. "reporting automation" → "BI automation" if that's what it was). Never change what was done.

**Projects**
- Include only projects scoring 2–3. Usually 2–4 projects.
- Order by score, then by recency.
- **Freshers / career changers:** put Projects above Experience when projects score higher than the jobs.
- Each project: one-line description (what it is, who used it) + 1–3 bullets with results, tools and a link if one exists.
- A strong project that scores 0 for this JD still gets dropped. It stays in the master for other jobs.

**Skills and certifications**
- Reorder so the JD's must-have skills come first; drop skills scoring 0.
- Never add a skill the master doesn't show evidence for.
- Certifications: keep the relevant ones; drop unrelated ones if space is tight.

**Summary**: rewrite for every JD (2–3 lines). Lead with the must-have the user is strongest on.

**Length budget**: fit the page limit by cutting score-1 bullets first, then score-0 detail, then condensing score-2 bullets. Never cut score-3 content to make room for anything else.

### 4. Show the selection plan before writing
Give the user a short table and let them override:

```
Selection for: Data Analyst at Careem
| Item                         | Score | Decision         | Why                              |
|------------------------------|-------|------------------|----------------------------------|
| AI Engineer, Acme (2025–now) | 3     | Keep, 5 bullets  | SQL, dashboards, stakeholder ask |
| Trainee SWE, QBS (2024)      | 1     | Keep, 1 bullet   | Avoids gap; little overlap       |
| Project: Sales forecaster    | 3     | Keep, 3 bullets  | Forecasting is a must-have       |
| Project: Music genre model   | 0     | Drop             | Not relevant to this role        |
| Skill: PyTorch               | 0     | Drop             | Not in JD                        |
Gaps: no evidence for A/B testing. Have you run one?
```
If the user says "just do it", proceed without waiting.

## C. Chat edits (iterating on a CV)
Users will refine in plain language. Handle each request on the **tailored JSON**, re-render, re-run both checks, and reply with a short change log. Common requests and how to handle them:

| User says | Do |
|---|---|
| "Swap project X for Y" | Replace; pull Y's best bullets from the master; re-check length |
| "Make bullet 3 stronger" | Add the missing result/number (ask if unknown); tighter verb; keep the fact |
| "Shorten it to one page" | Apply the length budget order above; then `compact`; tell the user what was cut |
| "Add my new certification" | Add to master **and** tailored version |
| "Make it sound more senior" | Lead bullets with scope and decisions (team size, budget, ownership); cut task-level bullets |
| "Move projects above experience" | Reorder sections; confirm it suits their level |
| "Change the style / colour" | Change `meta` only; content untouched |
| "This doesn't sound like me" | Ask for 2–3 sentences in their own words; match that register |
| "Undo that" | Restore the previous version (keep the last version before each edit) |

**Change log format** (after every edit, 2–6 lines):
```
Changes:
- Experience/Acme: bullet 2 now leads with the 40% time saving
- Projects: swapped "Music genre model" → "Sales forecaster" (matches forecasting must-have)
- Trimmed QBS role to 1 bullet to stay on 1 page
Checks: voice CLEAN · ATS PASS · 1 page, 88% full
```
Use `python scripts/cv_diff.py old.json new.json` to generate the change list, then summarise it in plain words.

### Editing rules
- Change only what was asked, plus anything the checks force. Don't silently rewrite other parts.
- If a request would break a rule (invent a number, add an unproven skill, drop a recent job), say so in one line and offer the honest alternative.
- Keep version files: `content-<company>-v1.json`, `-v2.json`, …

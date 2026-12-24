# Voice rules — how to sound like a person, not a model

Recruiters don't reject a CV for "being AI". They reject it for being **generic**, and unedited AI output is the most reliable source of generic text. Every rule below exists to make the document specific, plain and checkable.

The machine-readable list lives in `banned-phrases.json`. `scripts/scan_phrases.py` enforces it. This file explains the rules.

---

## 1. Honesty rules (non-negotiable)
1. **Never invent** employers, titles, dates, degrees, numbers, tools, clients or awards.
2. **No guessed metrics.** If a number would help but the user didn't give one, ask. If they can't answer, write the bullet without a number or leave a visible marker: `[ADD: how many / how much?]`. Never write "approximately 30%" from thin air.
3. Every claim must be something the person can **defend in an interview**.
4. Keep employment gaps honest. Don't stretch dates to hide them; offer a one-line reason instead if the user wants.
5. Confidential figures → use ranges, % or relative terms ("top 3 of 40 reps").

## 2. Banned words and phrases
Four groups are **hard-banned** (never appear): AI-tell words, cliché self-descriptions, filler phrases, and stock cover-letter openers/closers. A **soft** list may appear at most once per document and only when attached to something concrete.

**Most common offenders and what to write instead**

| Don't write | Write |
|---|---|
| Spearheaded | Led, started, set up |
| Orchestrated | Organised, ran |
| Leveraged / utilized | Used |
| Facilitated | Ran, led — or say what you actually did |
| Streamlined the process | Cut approval time from 5 days to 2 |
| Responsible for managing… | Managed… |
| Results-driven, detail-oriented team player | (delete — prove it with bullets) |
| Passionate about data | Built a cricket-stats dashboard in my own time |
| Delve, tapestry, realm, pivotal, beacon, testament | (delete — no human writes these in a CV) |
| In today's fast-paced landscape | (delete the clause) |

## 3. Banned patterns
- **"Not only X but also Y"** and **"It's not just X, it's Y"** constructions
- **Triplet adjective stacks** ("strategic, innovative and collaborative")
- **Identical bullet rhythm** — every bullet the same length and shape is an AI tell. Mix one-line and two-line bullets; vary the opening verb.
- **"Label: description" bullets** on every line (e.g. "**Leadership:** Led a team…")
- **Em dashes** — max 1 per page in prose. (They don't break ATS; they're an AI tell in English prose.)
- **Exclamation marks, emojis, rhetorical questions** — zero
- **First-person pronouns in CV bullets** — zero ("Built…", not "I built…"). Cover letters use "I" normally.
- **Summary written as a list of adjectives**
- **Bolding random words inside bullets** — bold only metrics, and only if the style allows it

## 4. Bullet formula
**Verb → what you did (object + key tool/context) → result (number + timeframe or comparison)**

- Bad: *Responsible for managing social media accounts and increasing engagement.*
- Good: *Ran Instagram and TikTok for 3 restaurant clients; grew combined followers from 4k to 19k in 6 months, with 2 posts reaching 100k+ views.*

Rules:
- 3–5 bullets per recent role, 1–3 for older roles
- Most recent role gets the most detail
- Present tense for the current job, past tense for past jobs
- At least half the bullets in each role carry a number or a concrete outcome
- Use the job ad's exact terms for skills and titles (ATS matches literally), but never stuff keywords

## 5. Summary (top of CV)
- 2–3 lines, no pronouns, no adjective lists
- Formula: **[Role/identity] with [X years] in [domain], known for [1 specific strength backed by proof]. [What you want next, aimed at this job].**
- Example: *Supply chain analyst with 3 years in FMCG distribution, focused on demand forecasting. Rebuilt the weekly forecast model that cut stock-outs by 18% across 40 stores. Looking to move into a regional S&OP role.*

## 6. Cover letter rules
- **Length:** 250–400 words, 3–4 paragraphs. Hiring managers who read letters prefer about 400 words.
- **The opening matters most** — it is the part hiring managers say leaves the biggest impression. Open with something only this applicant could write: a result, a link to the company, a specific observation. Never with name, the job title alone, or "I am writing to…".
- **Middle:** one story (situation → what you did → result) that matches their biggest need from the job ad. Not a CV recap.
- **Why them:** one specific, true fact about the company (product, market move, value) and why it matters to you. No flattery.
- **Close:** a plain ask for a conversation, plus availability/notice period if relevant. One line of thanks is fine.
- **Tone:** match the field (formal for law/finance, warmer for hospitality/marketing), but always plain words.
- **Same voice as the CV** — a polished CV next to a stiff letter (or the reverse) is itself a red flag.

## 7. The say-it-aloud test
Before finishing, read the summary and every cover-letter sentence as if speaking to a hiring manager across a table. If the person would never say it out loud ("committed to operational excellence"), rewrite it.

## 8. Language and spelling
- Match the region: US spelling for US roles; UK spelling for UK, Pakistan, Gulf, EU roles unless the ad uses US spelling.
- Keep the user's own natural phrasing where it is clear — edit for clarity, don't replace their voice with a generic one.
- Plain words over formal ones: *use* not *utilise*, *help* not *facilitate*, *start* not *commence*.

## Sources behind these rules
Recruiter surveys and guides from Robert Half, Greenhouse, TopResume, Resume Genius, Enhancv, Simplify, Dice and university career centres (2025–2026), plus Stanford research on words overused by AI. Wording here is original.

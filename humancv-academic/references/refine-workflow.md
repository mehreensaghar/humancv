# Refine workflow: helping applicants write their own application

The skill helps applicants **write and refine** their documents the way HumanCV does for cover letters, but every fact, story and goal comes from the applicant. The applicant is the author. The skill structures, sharpens, cuts, checks, and drafts from their material.

## Integrity rules (always)
1. **No invented content.** Never add a story, number, motive, goal, publication, course detail or professor the applicant didn't give or can't confirm. Missing facts become questions or `[ADD: …]` markers.
2. **Keep their voice.** Reuse the applicant's own sentences and phrases where they work. Prefer the smallest edit that fixes the problem. Readers and interviewers compare the essay with how the person speaks.
3. **Interview-proof.** Everything written must be something the applicant can explain in an interview. Chevening, MEXT, GKS, Fulbright and DAAD interviews ask about the essays directly.
4. **Programme AI policies.** Some programmes prohibit submitting AI-generated answers (Chevening says so explicitly, and uses detection tools; UCAS and Common App treat AI-written statements as misconduct; the Commonwealth Scholarship Commission asks applicants to write every section themselves). When the target programme has such a rule, say it once, in one line, at the start: *"Chevening prohibits AI-generated answers, so I'll work from your draft and your words, and you should make the final version yours."* Then help. Prefer editing their draft and suggesting changes they apply over writing whole new paragraphs. Don't lecture or repeat the warning.
5. **No copying.** Never paste text from university websites, sample essays or other applicants.

## Modes
| Mode | When | What the skill does |
|---|---|---|
| **refine** (default when a draft exists) | User has a draft | Score it → list the 3–5 biggest problems → line edits that keep their wording → re-check → change log |
| **build** | No draft, only notes or a CV | Story-bank interview → outline with the story chosen for each paragraph → draft from their answers in their register → user edits → refine |
| **outline** | User wants to write it themselves | Story-bank interview → paragraph plan with what each paragraph must prove → user writes → refine |
| **review** | "Just tell me what's wrong" | Score + prioritised feedback, no rewriting |
| **tailor** | Same core, new programme | Keep the core stories; rewrite only programme-specific parts (why this programme/country/supervisor); re-check limits and names |

## Step by step
1. **Identify the target.** Programme, document, exact prompt(s), limits, deadline, AI policy. Load the programme pack from `references/programs/`. If the user has the current prompt, use theirs over the pack (packs can be out of date).
2. **Story bank.** Build or load `story-bank.json` (see `story-bank.md`): every usable experience with situation, action, result, numbers, and themes. Ask for what's missing.
3. **Map stories to prompts.** One main story per essay or section; no story repeated as the main story in two essays of one application.
4. **Write or refine** per mode, following `voice-academic.md`.
5. **Check.** Run `scripts/essay_check.py` (limits, repetition, banned phrases, wrong-name check) and fix every FAIL.
6. **Score** against the programme pack's criteria (1–5 each), show the scorecard, and stop when every criterion is ≥4 or the user is happy.
7. **Deliver.** Plain text ready to paste into the portal (most programmes), or a PDF letter when the programme wants an upload (DAAD, many Erasmus Mundus consortia, Stipendium Hungaricum). Include word/character counts.

## Scorecard format
```
Chevening — Essay 1 (Leadership), 487/500 words
Answers the question 5 · Evidence & results 4 · Own role clear 5 · Links to study/plan 3 · Clarity 4
Fix next: last paragraph doesn't connect the result to your UK course.
Checks: limits OK · no repeated stories · voice CLEAN
```

## Change log (after every edit)
2–6 lines: what changed and why, plus the check results. Same format as HumanCV.

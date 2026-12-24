# Story bank

The academic version of HumanCV's master CV. Collect every usable experience **once**, then reuse it across programmes without repeating a main story within one application.

## File: `story-bank.json`
```json
{
  "applicant": { "name": "…", "field": "…", "home_country": "…" },
  "stories": [
    {
      "id": "flood-dashboard",
      "title": "Built flood-relief tracking dashboard",
      "when": "Aug 2025",
      "situation": "District relief office tracked 40 camps on paper; supplies went to the wrong camps.",
      "action": "I proposed and built a shared sheet + dashboard, trained 12 volunteers, ran daily stand-ups.",
      "result": "Duplicate deliveries fell from ~30% to under 5% in three weeks; office adopted it for 2026.",
      "numbers": ["40 camps", "12 volunteers", "30% -> 5%", "3 weeks"],
      "themes": ["leadership", "influence", "data", "development-impact"],
      "people_or_networks": ["District relief office", "NGO volunteer network"],
      "evidence": "Letter from district officer",
      "used_in": []
    }
  ],
  "goals": {
    "short_term": "…", "mid_term": "…", "long_term": "…",
    "target_roles": ["…"], "target_orgs": ["…"]
  },
  "weak_spots": ["2nd-year GPA dip: family illness"],
  "courses": [ { "programme": "…", "university": "…", "why": ["module X because …"] } ]
}
```

## Interview questions to fill it
Ask in small batches, plain language. Accept rough answers, then ask one follow-up for numbers.
1. Times you **changed how something was done** at work, university or in your community. What did *you* do? What changed?
2. Times you **got people who didn't report to you** to act (influence).
3. **Relationships** that got something done: who, how you built it, what came of it.
4. A **problem in your field at home** you keep running into. Evidence it exists?
5. What exactly you want to **learn** that you can't learn at home. Which modules, methods, labs?
6. Where you want to be in **2, 5 and 10 years**: role, sector, organisation.
7. Anything a reader might **question**: grades, gaps, a field change.
8. **Research** you've done: question, method, result, what you'd do next.

## Rules
- Every story keeps the applicant's own words in `action`/`result` where possible.
- Mark `used_in` per application so the checker can flag a story used as the main story in two essays.
- Never add a story the applicant didn't tell.

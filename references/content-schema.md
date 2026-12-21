# Content JSON format (input to `scripts/render_pdf.py`)

Write the CV content as one JSON file. The same file can hold the cover letter under `letter`. Sections render **in the order listed** — use the domain pack's section order.

```json
{
  "meta": {
    "style": "modern",            // classic | modern | minimal | bold | executive | ats-safe
    "paper": "a4",                // a4 | letter
    "accent": "#1F4E79",          // optional; modern, bold, executive only; must be dark enough to read
    "photo": false,               // true only for Gulf / Germany etc. and only if basics.photo is set
    "sidebar": false,             // modern, bold only: moves skills / certs / lists to a left column
    "compact": false,             // tighter spacing before cutting content
    "lang": "en-GB"
  },
  "basics": {
    "name": "Ayesha Khan",
    "headline": "Supply Chain Analyst · Demand Forecasting",
    "location": "Karachi, Pakistan",
    "phone": "+92 300 1234567",
    "email": "ayesha.khan@email.com",
    "links": [{ "url": "https://linkedin.com/in/ayeshakhan" }, { "text": "Portfolio", "url": "https://..." }],
    "photo": "photo.jpg",          // path relative to the JSON file
    "personal": [{ "label": "Nationality", "value": "Pakistani" }, { "label": "Notice period", "value": "1 month" }]
  },
  "sections": [
    { "kind": "text", "title": "Summary", "text": "..." },
    { "kind": "highlights", "title": "Selected Achievements", "items": ["...", "..."] },
    { "kind": "entries", "title": "Experience", "items": [
        { "title": "Supply Chain Analyst", "org": "Company", "location": "Karachi",
          "start": "Mar 2023", "end": "Present", "subtitle": "optional one line", "bullets": ["...", "..."] }
    ]},
    { "kind": "entries", "title": "Projects", "items": [ { "title": "...", "text": "one-line description", "bullets": [] } ] },
    { "kind": "skills", "title": "Skills", "groups": [ { "label": "Planning", "items": ["Demand forecasting", "S&OP"] } ] },
    { "kind": "certs", "title": "Certifications", "items": [ { "name": "CSCP", "issuer": "ASCM", "date": "2025" } ] },
    { "kind": "entries", "title": "Education", "items": [ { "title": "BBA, Supply Chain", "org": "IBA Karachi", "end": "2022" } ] },
    { "kind": "list", "title": "Languages", "items": ["English (fluent)", "Urdu (native)"] }
  ],
  "letter": {
    "date": "21 December 2026",
    "recipient": { "name": "Sara Malik", "title": "Head of Planning", "company": "Company", "location": "Dubai, UAE" },
    "salutation": "Dear Ms Malik,",
    "paragraphs": ["...", "...", "..."],
    "closing": "Kind regards,",
    "signature": "Ayesha Khan"
  }
}
```
(Comments above are for explanation only — real JSON has no comments.)

## Section kinds
| kind | Fields | Use for |
|---|---|---|
| `text` | `text` | Summary |
| `highlights` | `items` (strings) | Executive "Selected Achievements" |
| `entries` | `items`: `title`, `org`, `location`, `start`, `end`, `subtitle`, `text`, `bullets` | Experience, Projects, Education, Volunteering, Leadership |
| `skills` | `groups`: `label`, `items` | Skills (grouped) |
| `certs` | `items`: `name`, `issuer`, `date` | Certifications, Licences |
| `list` | `items` (strings) | Languages, Awards, Interests |

## Master CV extras
In `master.json` (see `editing.md`), entries may also have `"id"` and `"tags"`, and bullets may be objects: `{ "text": "...", "tags": ["sql", "stakeholders"] }`. The renderer prints only the text, so a master file renders as-is (useful to preview everything).

## Rules
- Use standard section titles only (see `formatting-rules.md`).
- Dates: one format everywhere, e.g. `Jan 2024`, `Present`.
- Text is plain — no HTML, no markdown, no emojis. Characters are escaped automatically.
- Leave out empty fields rather than writing placeholders, except `[ADD: …]` markers while waiting on the user (remove before final render).

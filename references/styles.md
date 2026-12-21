# Style keywords

The user picks a style with a keyword (e.g. "make it `modern`, accent teal, a4"). If they don't, pick by domain using the "Default for" column. Every style follows `formatting-rules.md`.

Fonts are all free/open-licence (Google Fonts / SIL OFL) so the skill can embed them in the PDF. Each has a fallback stack.

| Keyword | Headings font | Body font | Body size | Colour | Layout | Default for |
|---|---|---|---|---|---|---|
| `classic` | Gelasio, small caps | Gelasio | 10.5 pt | Black + charcoal (#222) only | Single column, centred name, thin rules under headings | Finance, law, government, banking |
| `modern` | Inter SemiBold | Inter | 10 pt | One accent (default navy #1F4E79) on name, headings, rules | Single column, left-aligned name, dates right | Tech, data, business, operations, HR |
| `minimal` | Source Sans 3 SemiBold | Source Sans 3 | 10.5 pt | Greys only (#111 text, #777 labels, #DDD hairlines) | Single column, generous white space, section labels in a narrow left gutter | Senior ICs, consulting, product |
| `bold` | Poppins SemiBold | Open Sans | 10 pt | Strong accent band behind name block (in body, not page header) | Designed: name band + optional left sidebar for skills/contact | Marketing, sales, media, design |
| `executive` | Lora SemiBold | Source Sans 3 | 10.5 pt | Deep accent (default #2F3B4C) sparingly | 2 pages; summary + "Selected achievements" block first | Managers, directors, C-level |
| `ats-safe` | Carlito Bold | Carlito | 11 pt | Black only | Plain single column, no rules, no icons, no colour, no tables | Any job-portal upload |

## Modifiers (combine with any style)
| Modifier | Effect |
|---|---|
| `accent <colour>` | Replace the accent (named colour or hex). Must keep 4.5:1 contrast for headings. Ignored for `classic`, `ats-safe`. |
| `a4` / `letter` | Paper size (default: A4, or Letter for US/Canada) |
| `1-page` / `2-page` | Force length; skill trims or expands content, never font size below 10 pt |
| `photo` | Adds a passport-style photo slot (Gulf, Germany). Not allowed with `ats-safe`. |
| `sidebar` | Moves skills/contact/languages to a left sidebar (`modern`, `bold` only). Designed version only. |
| `compact` | Tighter spacing (line height 1.2, smaller gaps) — use before cutting content |

## Font fallback stacks
- Gelasio → Georgia → Caladea → serif
- Inter → "Segoe UI" → Roboto → Arial → sans-serif
- Source Sans 3 → "Segoe UI" → "Helvetica Neue" → Arial → sans-serif
- Poppins → Montserrat → Arial → sans-serif
- Open Sans → Roboto → Arial → sans-serif
- Lora → Georgia → serif
- Carlito → Calibri → Arial → sans-serif

## Two outputs by default
Unless the user says otherwise, produce:
1. **Designed PDF** in the chosen style — for emailing a person or uploading where design is seen
2. **`ats-safe` PDF** — same content, for job-portal uploads

The cover letter always matches the designed CV's style (header block, fonts, accent).

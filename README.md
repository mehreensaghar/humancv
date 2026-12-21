<h1 align="center">🌿 HumanCV</h1>

<p align="center"><b>ATS-ready CVs and cover letters, made in Claude. Edit them endlessly. No AI slop.</b></p>

<p align="center">
  <a href="https://github.com/mehreensaghar/humancv/releases"><img src="https://img.shields.io/badge/version-1.0.0-87A96B?style=for-the-badge" alt="version 1.0.0"></a>
  <img src="https://img.shields.io/badge/Claude-Skill-E8A0BF?style=for-the-badge" alt="Claude skill">
  <img src="https://img.shields.io/badge/ATS-checked-9CAF88?style=for-the-badge" alt="ATS checked">
  <img src="https://img.shields.io/badge/AI%20slop-0-F4C2D7?style=for-the-badge&labelColor=6B8E5A" alt="AI slop: 0">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-B5C9A8?style=for-the-badge" alt="MIT licence"></a>
</p>

<h3 align="center">Stop paying resume sites. Stop fixing formatting by hand. Stop sending CVs that sound like a chatbot.</h3>

<p align="center">
HumanCV is a free Claude skill that builds an <b>ATS-approved CV</b> from your experience, <b>tailors it to every job</b>,<br>
lets you <b>edit it as many times as you want</b> just by asking, and <b>blocks AI-sounding writing</b> before you hit send.
</p>

<p align="center">
  <a href="#-quick-start"><b>Quick start</b></a> ·
  <a href="#-see-it"><b>Samples</b></a> ·
  <a href="#-talk-to-it"><b>Prompts</b></a> ·
  <a href="#-styles"><b>Styles</b></a> ·
  <a href="#-how-it-works"><b>How it works</b></a>
</p>

---

## 🌸 Why HumanCV

<table>
<tr>
<td width="50%" valign="top">

### 😩 The usual way
- Pay a resume site, re-export every time
- Fix spacing and fonts by hand after every change
- *"Results-driven team player who spearheaded synergies"*
- Hope the ATS can read it
- One generic CV for every job

</td>
<td width="50%" valign="top">

### ✅ With HumanCV
- Free, inside the Claude you already use
- Ask in plain words; get a clean PDF back
- ~100 AI-tell words and patterns blocked automatically
- Every PDF checked: text, headings, reading order, fonts
- One master CV, cut to fit each job description

</td>
</tr>
</table>

---

## 🌿 Quick start

1. **Download** [`humancv.skill`](https://github.com/mehreensaghar/humancv/releases/latest) from Releases.
2. **Add it to Claude**: upload the file as a skill in the Claude app, or copy this folder into your Claude skills directory (Claude Code: `~/.claude/skills/`).
3. **Ask Claude:**
   > *"Build my CV for a supply chain analyst role in Dubai. Here's my experience: …"*

That's it. You get a designed PDF, an ATS-safe PDF, and (if you ask) a matching cover letter.

> [!TIP]
> Paste the **full job description** and give **real numbers** (team size, money saved, time cut). HumanCV mirrors the job's exact wording and **never invents** numbers. It asks you instead.

---

## 🌸 See it

Every sample below was generated from one file, [`examples/sample-content.json`](examples/sample-content.json) (a fictional supply chain analyst). Full PDFs: [`examples/output/`](examples/output/).

| `modern` | `classic` | `minimal` |
|:---:|:---:|:---:|
| <img src="docs/previews/cv-modern.png" width="260" alt="modern"> | <img src="docs/previews/cv-classic.png" width="260" alt="classic"> | <img src="docs/previews/cv-minimal.png" width="260" alt="minimal"> |
| **`bold`** | **`executive`** | **`ats-safe`** |
| <img src="docs/previews/cv-bold.png" width="260" alt="bold"> | <img src="docs/previews/cv-executive.png" width="260" alt="executive"> | <img src="docs/previews/cv-ats-safe.png" width="260" alt="ats-safe"> |

<details>
<summary><b>📄 Matching cover letter</b> (click to open)</summary>
<br>
<p align="center"><img src="docs/previews/cover-letter-modern.png" width="60%" alt="cover letter"></p>
</details>

---

## 🌿 Talk to it

Just talk to Claude. These patterns work best:

| 🎯 You want | 🗣️ Say something like |
|---|---|
| **A new CV** | "Build my CV for a supply chain analyst role in Dubai. Here's my experience: …" |
| **Tailor to a job** | "Tailor my CV to this job: [paste JD]" + attach your CV |
| **Pick what goes in** | "Here are all my jobs and projects. For this JD, which ones should go in?" |
| **A score only** | "Audit my CV for this role, don't rewrite yet" |
| **Cover letter** | "Write the cover letter for this job, same style as my CV" |
| **Edit in chat** | "Swap the music project for the forecasting one" · "Make bullet 2 stronger" · "Cut to one page" · "Undo that" |
| **A new look** | "Restyle my CV as `executive`, accent `#2F3B4C`, 2 pages" |

After every edit you get a short **change log** and the **check results**:
```text
Changes:
- Experience/Acme: bullet 2 now leads with the 40% time saving
- Projects: swapped "Music genre model" → "Sales forecaster" (matches a must-have)
Checks: voice CLEAN · ATS PASS · 1 page, 88% full
```

> [!IMPORTANT]
> Give HumanCV **everything once**. It keeps a **master CV** and cuts a different version for each job. It never drops a recent job (gaps look worse than a short entry) and never adds a skill you can't back up.

---

## 🌸 Styles

| Keyword | Look | Best for |
|---|---|---|
| 🏛️ `classic` | Serif, black and charcoal, centred name | Finance, law, government |
| 🔷 `modern` | Inter, one accent colour | Tech, data, business, HR |
| ⬜ `minimal` | Greys, labels in a left gutter | Senior roles, consulting, product |
| 🟧 `bold` | Colour band behind the name | Marketing, sales, media |
| 👔 `executive` | Serif headings, achievements block, 2 pages | Managers, directors |
| 🤖 `ats-safe` | Plain single column, black only | Job-portal uploads |

**Modifiers:** `accent <colour>` · `a4` / `letter` · `1-page` / `2-page` · `photo` (Gulf, Germany) · `sidebar` (modern, bold) · `compact`

> [!NOTE]
> You always get **two CVs**: the designed one for emailing a person, and an `ats-safe` copy for job portals. The cover letter matches the designed one.

---

## 🌿 How it works

```mermaid
%%{init: {'theme':'base','themeVariables':{'primaryColor':'#DCE8D3','primaryTextColor':'#2F3E2A','primaryBorderColor':'#87A96B','lineColor':'#C77A9E','secondaryColor':'#F8DCE8','tertiaryColor':'#F8DCE8'}}}%%
flowchart LR
    A[Your experience<br/>or old CV] --> B[Master CV]
    J[Job description] --> C{Score &<br/>select}
    B --> C
    C --> D[Write in<br/>human voice]
    D --> E[Render PDF]
    E --> F{Voice +<br/>ATS checks}
    F -- fix --> D
    F -- pass --> G[Designed CV<br/>ATS CV<br/>Cover letter]
```

| Step | What happens |
|---|---|
| 🧭 **Domain packs** | 12 fields (tech, finance, healthcare, sales, trades…) with keywords, credentials, metrics and section order, including Pakistan and Gulf credentials |
| 📊 **Scoring** | 6 measures (relevance, job-description coverage, impact, format, voice, parse) decide: light tailor, heavy rewrite or rebuild |
| ✍️ **Voice rules** | Bullet = verb → what → measurable result. No *delve, spearheaded, results-driven*. No invented facts. |
| 🌍 **Regional norms** | Photo, personal details, paper size, length and spelling for US/UK, EU, Gulf and Pakistan |
| 🔍 **Self-checks** | `scan_phrases.py` blocks AI-tell words; `ats_check.py` verifies text layer, fonts, contact placement, headings, reading order, page count and fill |

---

## 🌸 What's inside

```
humancv/
├── SKILL.md                    # Workflow Claude follows
├── references/
│   ├── domains/                # 12 domain packs
│   ├── voice-rules.md          # How to sound human; banned words and patterns
│   ├── banned-phrases.json     # Machine-readable ban list
│   ├── scoring.md              # Scorecard + tailor / rewrite / rebuild rules
│   ├── editing.md              # Master CV, per-job selection, chat edits
│   ├── formatting-rules.md     # Page, type, layout, dates, regional norms
│   ├── styles.md               # Style keywords + modifiers
│   └── content-schema.md       # JSON format the renderer reads
├── assets/
│   ├── templates/              # HTML/CSS: 6 styles, CV + cover letter
│   └── fonts/                  # Bundled open-licence fonts (SIL OFL)
├── scripts/
│   ├── render_pdf.py           # content JSON → designed / ATS-safe PDF
│   ├── scan_phrases.py         # AI-phrase and pattern checker
│   ├── ats_check.py            # ATS readability checks
│   └── cv_diff.py              # Change log between two versions
├── examples/                   # Sample content + rendered PDFs
└── docs/                       # README images
```

<details>
<summary><b>🛠️ Run the scripts yourself</b></summary>
<br>

```bash
pip install -r requirements.txt
python -m playwright install chromium
# plus poppler-utils (pdftotext, pdfinfo, pdffonts)

python scripts/render_pdf.py examples/sample-content.json --doc cv --out Ayesha-Khan-CV.pdf --ats-copy
python scripts/render_pdf.py examples/sample-content.json --doc letter --out Ayesha-Khan-Cover-Letter.pdf
python scripts/scan_phrases.py Ayesha-Khan-CV.pdf
python scripts/ats_check.py Ayesha-Khan-CV.pdf --content examples/sample-content.json --max-pages 1
python scripts/cv_diff.py old.json new.json
```
</details>

<details>
<summary><b>🖼️ Add a sample to this README</b></summary>
<br>

1. Render it: `python scripts/render_pdf.py your.json --out examples/output/Name-CV.pdf`
2. Make a preview: `pdftoppm -r 90 -png -singlefile examples/output/Name-CV.pdf docs/previews/name`
3. Embed it: `<img src="docs/previews/name.png" width="260">`

Use fictional people or fully anonymised CVs only.
</details>

---

## 🌿 Contributing

The most useful contribution is a **real CV or cover letter that got an interview**. Remove all personal details, then open a PR into `examples/` with the job description (or a summary) and the outcome. New banned phrases, domain packs and regional notes are welcome too.

> [!WARNING]
> Never commit real names, phone numbers, emails, ID numbers or employer-confidential figures.

## 🌸 Credits

Rules informed by recruiter surveys and guides (Robert Half, Greenhouse, TopResume, Resume Genius, Enhancv, Simplify, Dice), Harvard career-centre guidance, an independent 2026 ATS parsing benchmark, and Indeed's job-title resume guides. All text in this repo is original.

## 🌿 License

Code and text: **MIT** (see [`LICENSE`](LICENSE)). Fonts: **SIL OFL 1.1** (see [`assets/fonts/OFL.txt`](assets/fonts/OFL.txt)).

<p align="center"><sub>Made for people who'd rather spend their time applying than formatting.</sub></p>

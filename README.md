<h1 align="center">HumanCV</h1>

<p align="center"><i>ATS-ready CVs and cover letters, made in Claude. Edit them endlessly. No AI slop.</i></p>

<p align="center">
  <a href="https://github.com/mehreensaghar/humancv/releases"><img src="https://img.shields.io/badge/version-1.1.0-87A96B?style=for-the-badge" alt="version 1.1.0"></a>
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
  <a href="#installation"><b>Install</b></a> ·
  <a href="#quick-start"><b>Quick start</b></a> ·
  <a href="#see-it"><b>Samples</b></a> ·
  <a href="#talk-to-it"><b>Prompts</b></a> ·
  <a href="#styles"><b>Styles</b></a> ·
  <a href="#how-it-works"><b>How it works</b></a>
</p>

---

## Why HumanCV

<table>
<tr>
<td width="50%" valign="top">

### The usual way
- Pay a resume site, re-export every time
- Fix spacing and fonts by hand after every change
- *"Results-driven team player who spearheaded synergies"*
- Hope the ATS can read it
- One generic CV for every job

</td>
<td width="50%" valign="top">

### With HumanCV
- Free, inside the Claude you already use
- Ask in plain words; get a clean PDF back
- ~100 AI-tell words and patterns blocked automatically
- Every PDF checked: text, headings, reading order, fonts
- One master CV, cut to fit each job description

</td>
</tr>
</table>

---

## Installation

### Option 1: Claude app (claude.ai or desktop)

1. Download **[`humancv.zip`](https://github.com/mehreensaghar/humancv/releases/download/v1.1.0/humancv.zip)**.
2. Make sure code execution is on: **Settings > Capabilities > Code execution and file creation** (called *Create and edit files* in the newer layout).
3. Go to **Customize > Skills**, click **+**, then **Create skill > Upload a skill**, and upload `humancv.zip`.
   (If your sidebar shows **Plugins** instead, open it, click **Add > Upload plugin** and upload the same file.)
4. Check that **humancv** appears in your skills list and is switched on.

### Option 2: Claude Code (recommended for developers)

1. Install with one command:

```bash
npx skills add mehreensaghar/humancv -g -a claude-code
```

   Or clone the repository into your skills folder:

```bash
git clone https://github.com/mehreensaghar/humancv.git ~/.claude/skills/humancv
```

2. Install the rendering tools:

```bash
cd ~/.claude/skills/humancv
pip install -r requirements.txt
python -m playwright install chromium
```

3. Verify the installation:

```bash
ls ~/.claude/skills/humancv
```

You should see `SKILL.md`, `references/`, `assets/`, `scripts/`, `examples/` and `README.md`.

4. Restart Claude Code if it was already running, then type `/skills`. **humancv** should be in the list.

### Option 3: Manual installation

1. Create the skill folder: `mkdir -p ~/.claude/skills/humancv`
2. Download this repository (Code > Download ZIP) and copy its contents into that folder.
3. Install the rendering tools as in Option 2, step 2.

> [!NOTE]
> The skill folder must be named `humancv`, matching the `name` in `SKILL.md`. Claude won't recognise it under another name.

---

## Prerequisites

**Required**
- Claude with skills enabled (Claude app with code execution on, or Claude Code)
- Python 3.9+ with `jinja2`, `playwright` and `pypdf` (`pip install -r requirements.txt`)
- Chromium for PDF rendering (`python -m playwright install chromium`)
- `poppler-utils` for the ATS checks (`pdftotext`, `pdfinfo`, `pdffonts`)
  - macOS: `brew install poppler` · Ubuntu/Debian: `sudo apt install poppler-utils` · Windows: `choco install poppler`

In the Claude app, Claude installs the Python packages itself on first use. This needs package downloads allowed in your network settings.

**Optional but recommended**
- Your **existing CV** (PDF, DOCX or pasted text), or rough notes on your jobs, projects, numbers and tools
- The **full job description** for each application
- Web search on, so Claude can look up the company for your cover letter
- A photo (only for regions that expect one, such as the Gulf or Germany)

No resume library or templates needed. HumanCV builds a **master CV** from whatever you give it the first time and keeps it for later applications.

---

## Quick start

### One job

1. Ask Claude:

```text
I want to apply for [Role] at [Company] in [Country]. Here's the job description: [paste]
Here's my CV: [attach or paste]
```

2. HumanCV will:
   1. Build your master CV from what you gave it
   2. Pick the domain pack for the role and the norms for the country
   3. Score your current CV and decide: light tailor, heavy rewrite or rebuild (**checkpoint**)
   4. Show which jobs, projects and bullets it will keep or drop, and ask about gaps (**checkpoint**)
   5. Write in a human voice, with no invented numbers
   6. Render a designed PDF, an ATS-safe PDF and (if you asked) a cover letter
   7. Run the voice and ATS checks and fix anything that fails
3. Review, then edit in plain words: *"make bullet 2 stronger"*, *"cut to one page"*, *"switch to classic"*. Every edit comes back with a short change log.

### Another job later

```text
Same master CV. Tailor it for this job: [paste the new job description]
```

HumanCV reuses everything it already knows and only asks about new gaps.

> [!TIP]
> Paste the **full job description** and give **real numbers** (team size, money saved, time cut). HumanCV mirrors the job's exact wording and **never invents** numbers. It asks you instead.

---

## See it

Every sample below was generated from one file, [`examples/sample-content.json`](examples/sample-content.json) (a fictional supply chain analyst). Full PDFs: [`examples/output/`](examples/output/).

| `modern` | `classic` | `minimal` |
|:---:|:---:|:---:|
| <img src="docs/previews/cv-modern.png" width="260" alt="modern"> | <img src="docs/previews/cv-classic.png" width="260" alt="classic"> | <img src="docs/previews/cv-minimal.png" width="260" alt="minimal"> |
| **`bold`** | **`executive`** | **`ats-safe`** |
| <img src="docs/previews/cv-bold.png" width="260" alt="bold"> | <img src="docs/previews/cv-executive.png" width="260" alt="executive"> | <img src="docs/previews/cv-ats-safe.png" width="260" alt="ats-safe"> |

<details>
<summary><b>Matching cover letter</b> (click to open)</summary>
<br>
<p align="center"><img src="docs/previews/cover-letter-modern.png" width="60%" alt="cover letter"></p>
</details>

---

## Talk to it

Just talk to Claude. These patterns work best:

| You want | Say something like |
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

## Styles

| Keyword | Look | Best for |
|---|---|---|
| `classic` | Serif, black and charcoal, centred name | Finance, law, government |
| `modern` | Inter, one accent colour | Tech, data, business, HR |
| `minimal` | Greys, labels in a left gutter | Senior roles, consulting, product |
| `bold` | Colour band behind the name | Marketing, sales, media |
| `executive` | Serif headings, achievements block, 2 pages | Managers, directors |
| `ats-safe` | Plain single column, black only | Job-portal uploads |

**Modifiers:** `accent <colour>` · `a4` / `letter` · `1-page` / `2-page` · `photo` (Gulf, Germany) · `sidebar` (modern, bold) · `compact`

> [!NOTE]
> You always get **two CVs**: the designed one for emailing a person, and an `ats-safe` copy for job portals. The cover letter matches the designed one.

---

## How it works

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
| **Domain packs** | 12 fields (tech, finance, healthcare, sales, trades…) with keywords, credentials, metrics and section order, including Pakistan and Gulf credentials |
| **Scoring** | 6 measures (relevance, job-description coverage, impact, format, voice, parse) decide: light tailor, heavy rewrite or rebuild |
| **Voice rules** | Bullet = verb → what → measurable result. No *delve, spearheaded, results-driven*. No invented facts. |
| **Regional norms** | Photo, personal details, paper size, length and spelling for US/UK, EU, Gulf and Pakistan |
| **Self-checks** | `scan_phrases.py` blocks AI-tell words; `ats_check.py` verifies text layer, fonts, contact placement, headings, reading order, page count and fill |

---

## Files

**Core**
- `SKILL.md`: the workflow Claude follows (intake, scoring, selection, writing, rendering, checks, edits)
- `references/editing.md`: master CV, per-job selection rules, chat edits and change log
- `references/scoring.md`: the 6-measure scorecard and tailor / rewrite / rebuild rules
- `references/voice-rules.md` + `banned-phrases.json`: how to sound human, and the ban list

**Knowledge**
- `references/domains/`: 12 domain packs (keywords, credentials, metrics, section order)
- `references/formatting-rules.md`: page, type, layout, dates and regional norms
- `references/styles.md`: style keywords and modifiers
- `references/content-schema.md`: the JSON format the renderer reads

**Tools**
- `scripts/render_pdf.py`: content JSON to designed / ATS-safe PDF
- `scripts/scan_phrases.py`: AI-phrase and pattern checker
- `scripts/ats_check.py`: ATS readability checks
- `scripts/cv_diff.py`: change log between two versions
- `assets/templates/`, `assets/fonts/`: HTML/CSS styles and bundled open-licence fonts

**Docs**
- `examples/`: sample content and rendered PDFs
- `CHANGELOG.md`: release history

<details>
<summary><b>Run the scripts yourself</b></summary>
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
<summary><b>Add a sample to this README</b></summary>
<br>

1. Render it: `python scripts/render_pdf.py your.json --out examples/output/Name-CV.pdf`
2. Make a preview: `pdftoppm -r 90 -png -singlefile examples/output/Name-CV.pdf docs/previews/name`
3. Embed it: `<img src="docs/previews/name.png" width="260">`

Use fictional people or fully anonymised CVs only.
</details>

---

## HumanCV Academic (beta)

A second skill in this repo, in [`humancv-academic/`](humancv-academic/), for **university and scholarship applications**: statements of purpose, personal statements, motivation letters, scholarship essays, PhD research proposals, supervisor emails and academic CVs.

- **Programme packs** built from official guidance and reader feedback: Chevening, Fulbright (Pakistan), DAAD and EPOS, Erasmus Mundus (per consortium), Commonwealth and QECS, MEXT, GKS, Türkiye Bursları, Stipendium Hungaricum, HEC, US SOPs, UK/EU master's, PhD proposals, supervisor emails.
- **Refine-first:** works from your draft and your stories, keeps your voice, never invents facts. Flags programmes that prohibit AI-generated answers.
- **Story bank:** tell it your experiences once; it picks one main story per essay and never repeats a story within an application.
- **`essay_check.py`:** word, character and page limits per programme, banned clichés ("since childhood", "esteemed university", "help my country"), repeated sentences across essays, a leftover wrong country or university, and university names in Fulbright study objectives.

Install it in the Claude app with [`humancv-academic.zip`](https://github.com/mehreensaghar/humancv/releases/download/v1.1.0/humancv-academic.zip), or in Claude Code with:

```bash
npx skills add mehreensaghar/humancv --full-depth --skill humancv-academic -g -a claude-code
```

> [!IMPORTANT]
> Prompts and limits change every cycle. Each pack shows the date it was checked; always confirm on the programme's official page.

---

## Contributing

The most useful contribution is a **real CV or cover letter that got an interview**. Remove all personal details, then open a PR into `examples/` with the job description (or a summary) and the outcome. New banned phrases, domain packs and regional notes are welcome too.

> [!WARNING]
> Never commit real names, phone numbers, emails, ID numbers or employer-confidential figures.

## More from me

[Kinetik](https://github.com/mehreensaghar/kinetik): a Claude skill that turns an idea or your clips into a finished 9:16 reel.

## Credits

Rules informed by recruiter surveys and guides (Robert Half, Greenhouse, TopResume, Resume Genius, Enhancv, Simplify, Dice), Harvard career-centre guidance, an independent 2026 ATS parsing benchmark, and Indeed's job-title resume guides. All text in this repo is original.

## License

Code and text: **MIT** (see [`LICENSE`](LICENSE)). Fonts: **SIL OFL 1.1** (see [`assets/fonts/OFL.txt`](assets/fonts/OFL.txt)).

<p align="center"><sub>Made for people who'd rather spend their time applying than formatting.</sub></p>

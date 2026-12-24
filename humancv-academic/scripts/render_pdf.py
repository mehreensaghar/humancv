#!/usr/bin/env python3
"""Render a CV or cover letter from content JSON to a text-based PDF.

Usage:
    python render_pdf.py content.json --doc cv --out Name-CV.pdf [--style modern] [--paper a4|letter]
                         [--accent "#0F766E"] [--ats-copy] [--keep-html]
    python render_pdf.py content.json --doc letter --out Name-Cover-Letter.pdf

Content format: see references/content-schema.md.
Needs: jinja2, playwright (python -m playwright install chromium).
"""
import argparse
import json
import re
import subprocess
import sys
import uuid
from pathlib import Path

from jinja2 import Environment, FileSystemLoader, StrictUndefined, ChainableUndefined

ROOT = Path(__file__).resolve().parent.parent
TPL = ROOT / "assets" / "templates"
STYLES = {"classic", "modern", "minimal", "bold", "executive", "ats-safe"}
MARGINS = {"classic": "0.75in", "modern": "0.75in", "minimal": "0.85in",
           "bold": "0.75in", "executive": "0.8in", "ats-safe": "0.8in"}
ACCENT_OK = {"modern", "bold", "executive"}
SIDEBAR_OK = {"modern", "bold"}
SIDE_KINDS = {"skills", "certs", "list"}
KINDS = {"text", "highlights", "entries", "skills", "certs", "list"}
HEX = re.compile(r"^#([0-9a-fA-F]{3}|[0-9a-fA-F]{6})$")


def contrast_ok(hex_colour: str) -> bool:
    """WCAG contrast of colour against white >= 4.5."""
    h = hex_colour.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    rgb = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    lin = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
    lum = 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]
    return (1.05) / (lum + 0.05) >= 4.5


def build_context(data: dict, args, style: str) -> dict:
    meta = dict(data.get("meta", {}))
    basics = data.get("basics") or {}
    if not basics.get("name"):
        sys.exit("content error: basics.name is required")

    paper = (args.paper or meta.get("paper") or "a4").lower()
    page_size = "Letter" if paper == "letter" else "A4"

    accent = args.accent or meta.get("accent")
    if accent and style in ACCENT_OK:
        if HEX.match(accent) and not contrast_ok(accent):
            print(f"warning: accent {accent} is too light for text (contrast < 4.5:1); using style default",
                  file=sys.stderr)
            accent = None
    else:
        accent = None

    photo = basics.get("photo")
    show_photo = bool(meta.get("photo") and photo and style != "ats-safe")
    if show_photo:
        p = Path(photo)
        if not p.is_absolute():
            p = (Path(args.content).resolve().parent / p)
        if not p.exists():
            print(f"warning: photo not found at {p}; skipping photo", file=sys.stderr)
            show_photo = False
        else:
            basics = {**basics, "photo": p.as_uri()}

    contact = []
    for key in ("location", "phone"):
        if basics.get(key):
            contact.append({"text": basics[key]})
    if basics.get("email"):
        contact.append({"text": basics["email"], "url": "mailto:" + basics["email"]})
    for link in basics.get("links", []):
        url = link.get("url", "")
        text = link.get("text") or re.sub(r"^https?://(www\.)?", "", url).rstrip("/")
        contact.append({"text": text, "url": url})

    sections = data.get("sections", [])
    for sec in sections:  # master files may hold bullets as {"text", "tags"}: render the text only
        for item in sec.get("items", []) if isinstance(sec.get("items"), list) else []:
            if isinstance(item, dict) and item.get("bullets"):
                item["bullets"] = [b["text"] if isinstance(b, dict) else b for b in item["bullets"]]
    for s in sections:
        if s.get("kind") not in KINDS:
            sys.exit(f"content error: section '{s.get('title')}' has unknown kind '{s.get('kind')}'. "
                     f"Use one of {sorted(KINDS)}")

    use_sidebar = bool(meta.get("sidebar") and style in SIDEBAR_OK)
    side = [s for s in sections if s["kind"] in SIDE_KINDS] if use_sidebar else []
    main = [s for s in sections if s not in side]

    return {
        "meta": meta, "basics": basics, "style": style, "page_size": page_size,
        "margin": MARGINS[style], "accent": accent, "show_photo": show_photo,
        "contact_items": contact, "use_sidebar": use_sidebar,
        "all_sections": sections, "side_sections": side, "main_sections": main,
        "letter": data.get("letter", {}),
    }


def render_html(data: dict, args, style: str) -> str:
    env = Environment(loader=FileSystemLoader(str(TPL)), autoescape=True,
                      undefined=ChainableUndefined, trim_blocks=True, lstrip_blocks=True)
    tpl = env.get_template("letter.html.j2" if args.doc == "letter" else "cv.html.j2")
    return tpl.render(**build_context(data, args, style))


def html_to_pdf(html: str, out: Path, keep_html: bool) -> Path:
    from playwright.sync_api import sync_playwright
    tmp = TPL / f"_render_{uuid.uuid4().hex[:8]}.html"
    tmp.write_text(html, encoding="utf-8")
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page()
            page.goto(tmp.as_uri(), wait_until="networkidle")
            page.evaluate("document.fonts.ready")
            out.parent.mkdir(parents=True, exist_ok=True)
            page.pdf(path=str(out), prefer_css_page_size=True, print_background=True)
            browser.close()
    finally:
        if keep_html:
            kept = out.with_suffix(".html")
            kept.write_text(html.replace('href="', f'href="{TPL.as_uri()}/')
                                .replace(f'href="{TPL.as_uri()}/mailto:', 'href="mailto:')
                                .replace(f'href="{TPL.as_uri()}/http', 'href="http'), encoding="utf-8")
        tmp.unlink(missing_ok=True)
    return out


def page_count(pdf: Path) -> int:
    try:
        info = subprocess.run(["pdfinfo", str(pdf)], capture_output=True, text=True).stdout
        m = re.search(r"Pages:\s+(\d+)", info)
        if m:
            return int(m.group(1))
    except FileNotFoundError:
        pass
    from pypdf import PdfReader
    return len(PdfReader(str(pdf)).pages)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("content")
    ap.add_argument("--doc", choices=["cv", "letter"], default="cv")
    ap.add_argument("--out", required=True)
    ap.add_argument("--style", choices=sorted(STYLES))
    ap.add_argument("--paper", choices=["a4", "letter"])
    ap.add_argument("--accent")
    ap.add_argument("--ats-copy", action="store_true", help="also write an ats-safe copy (*-ATS.pdf)")
    ap.add_argument("--keep-html", action="store_true")
    args = ap.parse_args()

    data = json.loads(Path(args.content).read_text(encoding="utf-8"))
    style = args.style or data.get("meta", {}).get("style") or "modern"
    if style not in STYLES:
        sys.exit(f"unknown style '{style}'")

    out = Path(args.out)
    html_to_pdf(render_html(data, args, style), out, args.keep_html)
    print(f"wrote {out}  ({page_count(out)} page(s), style={style})")

    if args.ats_copy and args.doc == "cv" and style != "ats-safe":
        ats_out = out.with_name(out.stem + "-ATS.pdf")
        html_to_pdf(render_html(data, args, "ats-safe"), ats_out, False)
        print(f"wrote {ats_out}  ({page_count(ats_out)} page(s), style=ats-safe)")


if __name__ == "__main__":
    main()

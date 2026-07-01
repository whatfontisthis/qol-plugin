---
name: qol-branded-document
description: >-
  Produce a Quiet Operators Lab (QOL) branded document: author a polished HTML
  report in the QOL house style (Pretendard type, monochrome editorial design,
  a classic serif-style title page, clean data tables, callout cards, stat
  cards, inline SVG diagrams, APA references) and render it to a print-ready
  PDF with proper page margins and a black-lined, center-page-numbered footer.
  Use this whenever Woobin wants a "branded document / report / whitepaper /
  portfolio / one-pager / client deliverable / proposal" that should look like
  Quiet Operators Lab, mentions QOL branding, or asks to turn a report/markdown
  into a designed PDF that carries the quietoperatorslab look. Also use it when
  a plain HTML→PDF render has broken footers or margins and needs the QOL
  print pipeline. Prefer this over ad-hoc CSS or the generic md-to-Word flow
  whenever a QOL-branded, presentation-grade PDF is the goal.
---

# QOL branded document

Turn content into a Quiet Operators Lab branded HTML report, then a polished
PDF. The look is monochrome, editorial, and restrained: Pretendard type, thin
black rules, square corners, generous whitespace, one optional blue accent.

The value here is a consistent house style plus a print pipeline that actually
works. Chrome's plain `--print-to-pdf` cannot place a footer in the page
margin, so footers overlap content; this skill renders through the DevTools
Protocol so the footer sits in a real margin and pages are numbered cleanly.

## Workflow

1. **Understand the content and pick the title-page style.** Default to the
   classic serif-style title page (`.titlepage-classic`) for reports and
   academic/portfolio pieces. Use the photo `.cover` variant only for
   client-facing marketing-flavored pieces. One style per document.

2. **Copy the template into the working directory** and fill it in:
   ```bash
   cp "<skill>/assets/template.html" ./document.html
   cp "<skill>/assets/render_pdf.py" ./render_pdf.py
   ```
   Edit `document.html`: replace the `{{PLACEHOLDER}}` fields on the title page,
   build the table of contents (one `<li>` per section), and add one
   `<section class="page">` per section. Reach for the components documented in
   `references/design-system.md` — read it before writing markup so you use the
   right classes (`.sechead`, `.lead`, `table.grid`, `.tag`, `.rk`, `.num`,
   `.panel`, `.refs`, etc.) instead of inventing new CSS.

3. **Respect the house rules** (they define the brand):
   - Monochrome by default. Turn on the blue accent only if asked: set
     `--accent: var(--blue)` in `:root` (affects section numbers only).
   - No footers in the HTML — the renderer adds them. The **title page must be
     the first `.page`** so it prints without a footer.
   - Square corners, thin black dividers, generous space. No em dashes in prose
     (use a comma or two sentences). Do not nest a table inside a bordered card.
   - For diagrams, hand-author inline SVG in the monochrome style (ink strokes,
     square rects, Pretendard labels), framed in `<figure><div class="figframe">`.

4. **Render to PDF:**
   ```bash
   python3 render_pdf.py document.html Output.pdf "QUIET OPERATORS LAB · CONFIDENTIAL" "DOCUMENT TITLE"
   ```
   Arg 3 is the footer's left label, arg 4 the right label (either can be
   empty). The center of the footer is the page number, added automatically.
   Requires Google Chrome, the `websocket-client` python package, and
   `pdfunite` (poppler). Set `CHROME_BIN` if Chrome is not at the macOS default
   path. Render takes ~4s.

5. **Verify visually.** Read a few pages of the output PDF (title page has no
   footer; content pages have a black rule + centered page number, no content
   overlapping the footer, generous margins). Fix and re-render as needed. The
   title page fills one page via `.titlepage-classic{min-height:240mm}` in the
   print CSS — if the title content is very long or very short and the logo/year
   no longer sits near the bottom, nudge that value.

## Iterating on layout

The screen view (open `document.html` in a browser) approximates the PDF but is
not identical — always trust the rendered PDF for final layout. For quick
visual checks without producing the deliverable, screenshot a page with
headless Chrome at A4 aspect. Common tuning knobs live at the top of
`render_pdf.py` (`MARGINS`) and in the `:root` / print `@media` blocks of the
template.

## Files

- `assets/template.html` — the full QOL design system + a fillable skeleton
  (title page, TOC, a demo content section, references). Copy and edit this.
- `assets/render_pdf.py` — the two-pass CDP → pdfunite renderer. Copy and run.
- `references/design-system.md` — tokens and the component/class cheat sheet.
  Read this before authoring markup.

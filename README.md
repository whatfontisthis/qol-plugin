# qol-plugin

Quiet Operators Lab tools for Claude Code — a plugin bundling the QOL house
style and document pipeline.

## What's inside

| Type | Name | What it does |
|------|------|--------------|
| Skill | `qol-branded-document` | Author a QOL-branded HTML report (Pretendard, monochrome editorial design, classic title page, data tables, callout/stat cards, inline SVG diagrams, APA references) and render it to a print-ready PDF with proper margins and a black-lined, center-page-numbered footer. |

More QOL skills, agents, and commands will be added here over time.

## Install

```
/plugin marketplace add whatfontisthis/qol-plugin
/plugin install qol-plugin@qol
```

## The document pipeline

Authoring the HTML and rendering the PDF are decoupled:

1. Author `document.html` from `skills/qol-branded-document/assets/template.html`
   using the components in `references/design-system.md`.
2. Render:
   ```bash
   python3 render_pdf.py document.html Output.pdf "LEFT LABEL" "RIGHT LABEL"
   ```

The renderer uses Chrome's DevTools Protocol so the footer sits in a real page
margin (the plain `--print-to-pdf` flag can't do this and overlaps content).
The title page (page 1) prints without a footer; every page after gets a black
rule and a centered page number.

### Requirements

- Google Chrome (set `CHROME_BIN` if not at the macOS default path)
- Python `websocket-client` (`pip install websocket-client`)
- `pdfunite` (poppler)

## License

MIT

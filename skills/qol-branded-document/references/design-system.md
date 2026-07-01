# Quiet Operators Lab — design system

Monochrome, editorial, Pretendard. Restrained: thin black rules, generous
whitespace, square corners, no decorative fluff. One optional accent (electric
blue) for section numbers only. All the CSS lives in `assets/template.html`;
this file is the cheat sheet for which class to reach for.

## Tokens (CSS variables)

| Variable | Value | Use |
|----------|-------|-----|
| `--ink` | `#111` | primary text, rules, borders |
| `--graphite` | `#3a3a3a` | secondary text, sub-labels |
| `--slate` | `#767676` | muted labels, captions |
| `--silver` | `#c9c9c9` | section numbers (default accent) |
| `--line` | `#e6e6e4` | hairlines inside cards / TOC leaders |
| `--surface` | `#f5f5f4` | panel / card fills |
| `--blue` | `#1b3ce5` | brand accent (off by default) |
| `--accent` | `var(--silver)` | set to `var(--blue)` to make section numbers brand blue |

Type: Pretendard (loaded from jsDelivr CDN). No serif, no monospace anywhere.

## Page model

Each `<section class="page">` is one logical page and starts on a new printed
page. The **title page must be the first `.page`** — the renderer prints page 1
without a footer. Do not add footers in the HTML; the renderer adds them.

## Components

**Section header** — big quiet number + title + black underline:
```html
<div class="sechead"><span class="secno">03</span><h2 class="sec">Threat Model</h2></div>
```

**Lead paragraph** — heavier opening paragraph (one per section):
`<p class="lead">…</p>` then normal `<p>…</p>`.

**Sub-headings**: `<h3>3.1 Title</h3>` and mono-free `<h4>` for card headings.

**Bulleted list** — small black square markers (automatic on `ul>li`).

**Stat cards** — three across, white with black outline:
```html
<div class="num">
  <div><div class="big">~$5.5K</div><div class="cap">Per-day cost</div></div>
  … (3 total)
</div>
```

**Data / mapping table** — black grid, bold header row, zebra rows:
```html
<table class="grid">
  <tr><th>Col</th><th class="c">Centered col</th></tr>
  <tr><td>cell</td><td class="c">…</td></tr>
</table>
```
- `<th class="c">` / `<td class="c">` center + nowrap a column.
- `.tag` = outlined chip for framework IDs (e.g. `<span class="tag">OWASP LLM06</span>`).
- `.rk` = rating pill: `.rk.h` (black), `.rk.m` (gray), `.rk.l` (outlined) — e.g. `<span class="rk h">HIGH</span>`.

**Callout / panel** — light surface box for takeaways:
```html
<div class="panel"><h4>Bottom line</h4><p class="small" style="margin-bottom:0">…</p></div>
```
Prefer a `.panel` over nesting a table inside a bordered card — do not wrap a
table in another box.

**Figure** — bordered frame + caption (inline SVG diagrams welcome):
```html
<figure><div class="figframe"><svg …></svg></div>
  <figcaption>Figure 1. …</figcaption></figure>
```
For monochrome architecture/flow diagrams, hand-author inline SVG using
`--ink` strokes, square `rect`s (rx="0"), and Pretendard text.

**References** — APA hanging indent: `<div class="refs"><p>…<em>Title</em>…</p></div>`.
Italicize the journal+volume or work title per APA 7.

## Title page (page 1)

`.titlepage-classic` centers everything: double rules above/below an uppercase
title, small-caps subtitle, italic `.tp-note` (author's note / abstract),
`.tp-editedby` + `.tp-authors`, non-italic `.tp-inst` (affiliation / course),
and `.tp-foot` pinned to the bottom with the boxed `quiet`**operators**`lab`
logo + year. Fill the `{{…}}` placeholders in the template.

## Editorial cover (optional alternative to the classic title page)

For a client-facing (non-academic) look, the template also supports a photo
cover: `.cover` with a full-width grayscale `.hero` image, a full-width title +
`.sub`, then a `.coversplit` (30/70 grid) with a left meta rail (`.cov-meta`,
`.cov-prep`, `.cov-desc`) and a right `.specbox` of `.specrow` label/value
pairs. Use one title page style per document, not both.

## Optional blue accent

Monochrome by default. To turn on the brand accent, change one line in `:root`:
`--accent: var(--blue);` — section numbers (and TOC numbers) go electric blue,
nothing else changes.

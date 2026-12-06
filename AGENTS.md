# AGENTS.md — personal academic site of Dr. Thu-Le Tran

Read this first. Owner: thầy Lễ (male math lecturer; address as "thầy", reply in Vietnamese; code and comments in English). Do not use subagents / agent0 unless asked.

Live site: https://tran-thu-le.github.io (repo `Tran-Thu-Le/tran-thu-le.github.io`, branch `main`, GitHub Pages serves `docs/`).

## Architecture

```
kgsrc/                  SOURCE of the new site (edit here)
  schema.kg.md          KING schema: node types, link types, tag docs (tag-*), Topic nodes
  *.kg.md               posts, one KING Markdown file each (e.g. set-theory.kg.md)
  build.py              runs `king parse --strict`, embeds JSON in template, writes docs/index.html
  template.html         the whole single-page app (CSS + JS + page data constants)
docs/index.html         GENERATED. Never edit by hand; rebuild.
docs/img/               images (e.g. cantor-watercolor.svg)
docs/data/              PDFs (CV)
_quarto.yml, *.qmd, posts/, _freeze/, styles.css   OLD Quarto blog (legacy; its other outputs still sit in docs/)
.infor/                 private notes, gitignored (see below)
```

Build and preview: `python kgsrc/build.py`, then open `docs/index.html` in a browser (single file, no server needed).
Needs the `king` CLI (KING Markdown 0.3; repo at `C:/Users/LENOVO-PC/Documents/research/tools/apps/KING-markdown`). Use the `king` skill for syntax; do not answer KING syntax from memory.

### Add a post
1. Create `kgsrc/<name>.kg.md` with `use: - schema`, one `Post` node holding `date, source, level, status, folder, topics`, then content nodes (`- link needs: (x)`).
2. Add the file to `POSTS` in `build.py`.
3. `python kgsrc/build.py` (fails on bad tags or unknown topics).
New tag keys: add a `tag-<key>` node in schema. New topic: add a `Topic` node in schema (maths, code, ai, research, teaching exist).

### template.html layout
- Constants near the top of the JS: `PAPERS`, `CONFS`, `COURSES`, `NOTE_LINKS`, `NOTE_FOLDERS`, `ABOUT_LINKS`, `I18N` (en/vi). Research, Teaching, Notes-link and About content live here, not in .kg.md.
- Pages: `pageHome/pageNotes/pageResearch/pageTeaching/pageAbout` in `PAGES`; `render()` re-renders everything.
- Post views (synced with KING web app): Lecture, KGMD (read-only source), Book, Tree, Graph. Right pane: file attributes (top) and node attributes on hover (bottom). Centre pane is pure content.
- State is in localStorage key `st2` (theme, lang, view, filters, pane widths, showL/showR).

## Rules from the owner (do not break)
- 3 panes: left = navigation/controls (hidden by default), centre = pure scientific content with NO node attributes, right = attributes (shown by default). One toggle at the top-left of the centre.
- Style: ivory/white, thin blue-violet lines, typography-driven, airy; avoid cards, badges, borders, buttons. Controls are dropdowns/ticks/selects, not button-like.
- Themes: academic (default), light, dark, sepia. Math uses KaTeX, kept visually balanced with body text.
- Lecture view: hide node type / @id / relations; ←/→ navigate units when pointer is over the content.
- Every `a[href]` opens in a new tab (`target=_blank`, done in `render()`).
- Research papers are numbered `[1]…`.
- About page = the owner's OLD text. Research interests are only: Applied Optimization, Machine Learning, Operations Research. Supervisors are people who supervised the owner ("my PhD supervisor"), not the reverse. Education/Awards/Skills are deliberately hidden. Pasted material is only for adding facts, never for replacing the owner's wording.
- Do NOT commit or push unless asked. Confirm before pushing. `.gitignore` has an uncommitted change that is the owner's; leave it.

## Gotchas / experience
- `king parse` needs `schema.kg.md` in the same folder as the post and `use: - schema`; links to schema nodes do not resolve across files, so topics are a plain `- topics: (maths)` attribute validated in `build.py`.
- Section nodes have no `label`; use `n.get("label")`.
- Dark-theme KGMD colours: the light palette selector must be `[data-theme=academic],[data-theme=light],[data-theme=sepia]`, not `:root`.
- Graph SVG needs `fill:none` on edge paths and explicit `viewBox`/width with `max-width:100%`.
- Windows: use `PYTHONPATH` or installed `king`; paths with spaces need quotes; Git Bash vs PowerShell syntax differ.
- Testing: headless Edge screenshots (`msedge.exe --headless --screenshot=out.png --window-size=1400,900 file:///…`) on a temp copy of `docs/index.html` with injected state JS. Real mouse/keyboard behaviour has not been automatically tested.
- Gemini image models currently return 429 (quota); image work was done as hand-written SVG. Gemini key lives in the research project (see the `gemini` skill); never print or copy it.

## Known open items
- ABOUT_LINKS entries without URL: Can Tho lecturers, Gitlab, Scopus, Orcid, HAL.
- Teaching lists only the ENSAI course; Can Tho courses (since 2024) missing.
- PageViews counter is local only (localStorage).
- Research stats are as of Dec 2023 (from the old blog); "Stability Radius" paper still says "under review"; "Fast Optimal Transport" has only a title.
- Cantor watercolor SVG exists but is not embedded in the set-theory post yet.
- Book view still shows node attributes; body font could be Latin Modern.

## Where private notes are
`.infor/infor.kg.md` (gitignored): project status, milestones, next steps. Read it, and log new milestones there (`@node log`). Project knowledge also lives in the `research` skill conventions.

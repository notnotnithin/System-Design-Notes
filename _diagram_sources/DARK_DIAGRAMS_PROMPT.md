# Prompt: regenerate a notes repo's diagrams in the flat dark style

Paste this into a Claude Code session opened in the project. It assumes the `diagram-design` skill is
installed (https://github.com/cathrynlavery/diagram-design, MIT; review it before installing).

---

I want every diagram in this repo regenerated as a dark-mode PNG with the same file name, so the
markdown notes need no edits. Work like this:

1. **Inventory first.** Find where the diagram sources live (Mermaid `.mmd`, or `mermaid` fenced blocks
   in the notes) and where the PNGs live. Count them by type (flowchart, sequence, class, state,
   mindmap). Tell me the counts and your plan before rendering. Keep file names identical.
2. **Setup (once).** Create a venv, `pip install playwright`, `playwright install chromium`. Install
   `diagram-design` as an editable clone and link `skills/diagram-design` into `~/.claude/skills/`.
   Read its `SKILL.md` and scripts before running anything. Do not file issues or send anything out.
3. **Style.** Use the skill's dark palette: paper `#2d3142`, node fill `#393e53`, ink `#f5f5f5`,
   muted `#bfc0c0`, accent `#f08a59` on at most 1-2 focal elements per diagram, Geist / Geist Mono fonts,
   flat (no shadows), 1px borders, `rx` 6-8, orthogonal rounded connectors, labels on opaque masks.
4. **Small, important diagrams (state machines, a class diagram or two): hand-draw with the skill.**
   Start from `assets/example-<type>-dark.html`, respect the type reference and complexity budget
   (9 nodes, 12 arrows, labels at most 14 characters, all caps), then run
   `python3 scripts/self_check.py` and `python3 scripts/verify_geometry.py` until both report nothing,
   export with `scripts/export_png.py <html> <png> 2`, and look at the PNG.
5. **Bulk diagrams (flowcharts, sequence, large class diagrams): render the existing Mermaid with a dark
   theme** (mermaid `theme: base` plus `themeVariables`/`themeCSS` using the palette above, rendered in
   headless Chromium at 2x). Map any source `classDef`/`style` colours (red, amber, pink) to the palette so
   no light fills or black text remain. Load the fonts and wait for `document.fonts.ready` before rendering,
   and do not change font size or weight in CSS (Mermaid measures labels before CSS applies).
6. **Check before replacing.** View at least one of each diagram type, fix problems, then re-render.
   Report failures. Only then overwrite the PNGs.
7. **Keep sources.** Save the hand-drawn `.html` files and the render script in the repo (for example
   `_diagram_sources/hand-drawn/` and `_diagram_sources/tools/`).
8. Commit and push to `main` only if I have said so for this repo.

Rules: no secrets or personal details in anything you generate; do not edit the note text; tell me
which diagrams were hand-drawn and which were restyled, and anything you changed in meaning (for example
shortened labels).

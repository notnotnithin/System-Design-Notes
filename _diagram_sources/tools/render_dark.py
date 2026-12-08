#!/usr/bin/env python3
"""Render Mermaid sources to flat dark PNGs (diagram-design dark palette)."""
import sys, json, pathlib
from playwright.sync_api import sync_playwright

MERMAID = pathlib.Path(__file__).parent / "node_modules/mermaid/dist/mermaid.min.js"
PAPER, NODE, INK, MUTED, ACCENT = "#2d3142", "#393e53", "#f5f5f5", "#bfc0c0", "#f08a59"
FONT = "'Geist', system-ui, sans-serif"
MONO = "'Geist Mono', ui-monospace, monospace"

THEME = {
  "darkMode": True, "background": PAPER, "fontFamily": FONT, "fontSize": "15px",
  "primaryColor": NODE, "primaryBorderColor": INK, "primaryTextColor": INK,
  "secondaryColor": NODE, "secondaryBorderColor": MUTED, "secondaryTextColor": INK,
  "tertiaryColor": PAPER, "tertiaryBorderColor": MUTED, "tertiaryTextColor": INK,
  "lineColor": MUTED, "textColor": INK, "mainBkg": NODE, "nodeBorder": INK, "nodeTextColor": INK,
  "clusterBkg": PAPER, "clusterBorder": "rgba(245,245,245,0.35)",
  "edgeLabelBackground": PAPER, "titleColor": INK,
  "noteBkgColor": "rgba(240,138,89,0.12)", "noteBorderColor": ACCENT, "noteTextColor": INK,
  "actorBkg": NODE, "actorBorder": INK, "actorTextColor": INK, "actorLineColor": "rgba(245,245,245,0.35)",
  "signalColor": MUTED, "signalTextColor": INK, "labelBoxBkgColor": NODE, "labelBoxBorderColor": MUTED,
  "labelTextColor": INK, "loopTextColor": INK, "activationBkgColor": "#4a5068", "activationBorderColor": MUTED,
  "sequenceNumberColor": PAPER,
  "classText": INK, "stateBkg": NODE, "stateLabelColor": INK, "transitionColor": MUTED,
  "transitionLabelColor": INK, "specialStateColor": INK, "altBackground": NODE,
  "compositeBackground": PAPER, "compositeBorder": "rgba(245,245,245,0.35)",
  "compositeTitleBackground": NODE, "innerEndBackground": INK,
  "attributeBackgroundColorOdd": NODE, "attributeBackgroundColorEven": NODE,
  "relationColor": MUTED, "relationLabelBackground": PAPER, "relationLabelColor": INK,
  "cScale0": NODE, "cScale1": "#454b63", "cScale2": "#50566e", "cScale3": "#5b617a",
  "cScaleLabel0": INK, "cScaleLabel1": INK, "cScaleLabel2": INK, "cScaleLabel3": INK,
}
CSS = f"""
 * {{ filter: none !important; }}
 .node rect, .node polygon, .node circle, .node ellipse, .node path, .actor, .classBox, rect.basic {{ stroke-width: 1px !important; }}
 .node rect {{ rx: 6px; ry: 6px; }}
 .edgePath .path, .flowchart-link, .messageLine0, .messageLine1, .relation {{ stroke-width: 1.2px !important; }}
 .edgeLabel, .edgeLabel p, .edgeLabel span {{ background-color: {PAPER} !important; color: {MUTED} !important;  }}
 .messageText, .loopText, .labelText, .noteText {{ font-family: {FONT}; }}
 .cluster rect {{ rx: 6px; }}
 .mindmap-node text, .mindmap-node .nodeLabel, .mindmap-node span {{ fill: {INK} !important; color: {INK} !important; }}
 .mindmap-node rect, .mindmap-node path, .mindmap-node circle {{ stroke-width: 0 !important; }}
 .edge {{ stroke: {MUTED} !important; stroke-opacity: .5; }}
"""
INIT = {
  "startOnLoad": False, "theme": "base", "themeVariables": THEME, "themeCSS": CSS,
  "flowchart": {"curve": "basis", "htmlLabels": True, "padding": 14, "nodeSpacing": 44, "rankSpacing": 56, "useMaxWidth": False},
  "sequence": {"useMaxWidth": False, "actorMargin": 60, "messageMargin": 38, "boxMargin": 10, "mirrorActors": False, "wrap": False},
  "class": {"useMaxWidth": False}, "state": {"useMaxWidth": False}, "mindmap": {"useMaxWidth": False},
  "securityLevel": "loose",
}
HTML = f"""<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Geist:wght@400;500;600&family=Geist+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>html,body{{margin:0;background:{PAPER}}} #wrap{{display:inline-block;padding:28px;background:{PAPER}}} svg{{max-width:none!important}}</style>
</head><body><div id="wrap"></div></body></html>"""

import re
REMAP = {
  "bad": "fill:#4a3a44,stroke:#f08a59,color:#f5f5f5", "no": "fill:#4a3a44,stroke:#f08a59,color:#f5f5f5",
  "hi": "fill:#4a3a44,stroke:#f08a59,color:#f5f5f5",
  "srv": "fill:#4a5068,stroke:#f5f5f5,color:#f5f5f5", "key": "fill:#4a5068,stroke:#f5f5f5,color:#f5f5f5",
  "good": "fill:#3f4d5c,stroke:#bfc0c0,color:#f5f5f5",
}
def restyle(code):
    out = []
    for line in code.split("\n"):
        m = re.match(r"^(\s*classDef\s+)(\w+)\s+.*$", line)
        if m and m.group(2) in REMAP:
            line = m.group(1) + m.group(2) + " " + REMAP[m.group(2)]
        elif re.match(r"^\s*style\s+\w+\s+fill:", line):
            line = re.sub(r"fill:#\w+,stroke:#\w+", "fill:#4a5068,stroke:#f5f5f5", line)
        out.append(line)
    return "\n".join(out)

def main(jobs, scale=2):
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(device_scale_factor=scale, viewport={"width": 1800, "height": 1200})
        pg.set_content(HTML, wait_until="networkidle")
        pg.add_script_tag(path=str(MERMAID))
        pg.evaluate("document.fonts.load('600 15px Geist'); document.fonts.load('400 12px \"Geist Mono\"')")
        pg.evaluate("document.fonts.ready")
        pg.evaluate("cfg => mermaid.initialize(cfg)", INIT)
        for i, (src, out) in enumerate(jobs):
            code = restyle(pathlib.Path(src).read_text())
            try:
                svg = pg.evaluate("async ([c,i]) => (await mermaid.render('d'+i, c)).svg", [code, i])
            except Exception as e:
                print("FAIL", src, str(e)[:200]); continue
            pg.evaluate("s => { document.getElementById('wrap').innerHTML = s; }", svg)
            pg.evaluate("document.fonts.ready")
            pg.locator("#wrap").screenshot(path=out, omit_background=False)
            print("ok", out)
        b.close()

if __name__ == "__main__":
    args = sys.argv[1:]
    jobs = [(args[i], args[i+1]) for i in range(0, len(args), 2)]
    main(jobs)

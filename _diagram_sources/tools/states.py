import math, sys, pathlib
OUT = pathlib.Path("/Users/apple/Downloads/System Design/_pilot/states")
PAPER, NODE, INK, MUTED, ACC = "#2d3142", "#393e53", "#f5f5f5", "#bfc0c0", "#f08a59"
MONO = "'Geist Mono', monospace"
HEAD = open("/Users/apple/Downloads/diagram-design/skills/diagram-design/assets/example-state-dark.html").read().split("<body>")[0]
HEAD = HEAD.replace("svg { width: 100%; min-width: 900px; display: block; }", ".diagram-container { width: 100%; overflow-x: auto; }\n    svg { width: 100%; min-width: 700px; display: block; }\n    @media print { .diagram-container { overflow-x: visible; } svg { min-width: 0; } }")
import re as _re
HEAD = _re.sub(r"<title>.*?</title>", "<title>Circuit breaker states · State machine</title>", HEAD)

def rounded(pts, r=8):
    d = f"M {pts[0][0]} {pts[0][1]}"
    for i in range(1, len(pts) - 1):
        (x0, y0), (x1, y1), (x2, y2) = pts[i-1], pts[i], pts[i+1]
        a = (x1-x0, y1-y0); b = (x2-x1, y2-y1)
        la = math.hypot(*a); lb = math.hypot(*b)
        ra = min(r, la/2); rb = min(r, lb/2)
        p1 = (x1 - a[0]/la*ra, y1 - a[1]/la*ra); p2 = (x1 + b[0]/lb*rb, y1 + b[1]/lb*rb)
        cross = a[0]*b[1] - a[1]*b[0]
        sweep = 1 if cross > 0 else 0
        d += f" L {p1[0]:g} {p1[1]:g} A {ra:g} {ra:g} 0 0 {sweep} {p2[0]:g} {p2[1]:g}"
    d += f" L {pts[-1][0]} {pts[-1][1]}"
    return d

def build(slug, title, desc, W, H, states, edges, starts=(), ends=(), labels=()):
    P = slug
    s = []
    for e in edges:
        col = ACC if e.get("accent") else MUTED
        mk = f"{P}-arrow-accent" if e.get("accent") else f"{P}-arrow"
        dash = ' stroke-dasharray="5,4"' if e.get("dash") else ""
        s.append(f'        <path d="{rounded(e["pts"])}" fill="none" stroke="{col}" stroke-width="{1.4 if e.get("accent") else 1.2}"{dash} marker-end="url(#{mk})"/>')
    for (cx, cy) in starts:
        pass
    lab = []
    for (txt, x, y, accent) in labels:   # x,y = top-left of mask
        w = int(len(txt) * 5.44 + 10)
        col = ACC if accent else MUTED
        lab.append(f'        <rect x="{x}" y="{y}" width="{w}" height="12" rx="2" fill="{PAPER}"/>\n        <text x="{x + w/2:g}" y="{y+9}" fill="{col}" font-size="8" font-family="{MONO}" text-anchor="middle" letter-spacing="0.08em">{txt}</text>')
    nodes = []
    for (cx, cy) in starts:
        nodes.append(f'        <circle cx="{cx}" cy="{cy}" r="6" fill="{INK}"/>')
    for (cx, cy) in ends:
        nodes.append(f'        <circle cx="{cx}" cy="{cy}" r="8" fill="none" stroke="{INK}" stroke-width="1"/>\n        <circle cx="{cx}" cy="{cy}" r="5" fill="{INK}"/>')
    for (name, x, y, w, h, focal) in states:
        stroke = ACC if focal else INK
        fill = "rgba(240,138,89,0.10)" if focal else NODE
        tagc = ACC if focal else INK
        tags = "rgba(240,138,89,0.50)" if focal else "rgba(245,245,245,0.40)"
        cx = x + w // 2
        nodes.append(f'''        <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{fill}" stroke="{stroke}" stroke-width="1"/>
        <rect x="{x+8}" y="{y+8}" width="40" height="12" rx="2" fill="transparent" stroke="{tags}" stroke-width="0.8"/>
        <text x="{x+28}" y="{y+17}" fill="{tagc}" font-size="7" font-family="{MONO}" text-anchor="middle" letter-spacing="0.08em">STATE</text>
        <text x="{cx}" y="{y + h//2 + 12}" fill="{INK}" font-size="14" font-weight="600" font-family="'Geist', sans-serif" text-anchor="middle">{name}</text>''')
    head = HEAD.replace("Circuit breaker states · State machine", f"{title} · State machine").replace("min-width: 700px", f"min-width: {W}px")
    body = f'''<body>
  <div class="frame">
    <p class="eyebrow">State machine · Diagram Design</p>
    <h1>{title}</h1>

    <div class="diagram-container">
    <svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-labelledby="{P}-title {P}-desc">
      <title id="{P}-title">{title}</title>
      <desc id="{P}-desc">{desc}</desc>
        <defs>
          <pattern id="{P}-dots" width="22" height="22" patternUnits="userSpaceOnUse">
            <circle cx="1" cy="1" r="0.9" fill="rgba(245,245,245,0.10)"/>
          </pattern>
          <marker id="{P}-arrow" markerWidth="8" markerHeight="6" refX="7" refY="3" orient="auto"><polygon points="0 0, 8 3, 0 6" fill="{MUTED}"/></marker>
          <marker id="{P}-arrow-accent" markerWidth="8" markerHeight="6" refX="7" refY="3" orient="auto"><polygon points="0 0, 8 3, 0 6" fill="{ACC}"/></marker>
        </defs>

        <rect width="100%" height="100%" fill="{PAPER}"/>
        <rect width="100%" height="100%" fill="url(#{P}-dots)" opacity="0.55"/>

{chr(10).join(s)}

{chr(10).join(lab)}

{chr(10).join(nodes)}
      </svg>
    </div>
  </div>
</body>
</html>
'''
    # head has ids from circuit-breaker; head only contains css/meta so fine
    (OUT / f"{slug}.html").write_text(head + body)

# helpers: state box w=160,h=72 default
def S(name, x, y, focal=False, w=160, h=72): return (name, x, y, w, h, focal)

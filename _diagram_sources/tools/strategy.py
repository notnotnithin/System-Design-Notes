import re, pathlib
P = "strategy-pattern-class"
PAPER, NODE, INK, MUTED, ACC = "#2d3142", "#393e53", "#f5f5f5", "#bfc0c0", "#f08a59"
M = "'Geist Mono', monospace"
head = open("/Users/apple/Downloads/diagram-design/skills/diagram-design/assets/example-uml-class-dark.html").read().split("<body>")[0]
head = re.sub(r"<title>.*?</title>", "<title>Strategy pattern · UML class</title>", head)
head = head.replace("svg { width: 100%; min-width: 900px; display: block; }", ".diagram-container { width: 100%; overflow-x: auto; }\n    svg { width: 100%; min-width: 980px; display: block; }\n    @media print { .diagram-container { overflow-x: visible; } svg { min-width: 0; } }")
def cls(x, y, w, name, attrs, ops, focal=False, iface=False):
    o = []
    stroke = ACC if focal else INK; fill = "rgba(240,138,89,0.05)" if focal else NODE
    hh = 48 if iface else 40; ah = 32 if attrs else 0; h = hh + ah + 12 + 20 * len(ops)
    o.append(f'      <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{fill}" stroke="{stroke}" stroke-width="1"/>')
    if focal:
        o.append(f'      <path d="M {x} {y+hh} V {y+6} A 6 6 0 0 1 {x+6} {y} H {x+w-6} A 6 6 0 0 1 {x+w} {y+6} V {y+hh} Z" fill="rgba(240,138,89,0.12)"/>')
    line = "rgba(240,138,89,0.40)" if focal else "rgba(245,245,245,0.22)"
    cx = x + w // 2
    if iface:
        o.append(f'      <text x="{cx}" y="{y+18}" fill="{ACC}" font-size="8" font-family="{M}" text-anchor="middle" letter-spacing="0.08em">«interface»</text>')
        o.append(f'      <text x="{cx}" y="{y+36}" fill="{INK}" font-size="12" font-weight="600" font-family="\'Geist\', sans-serif" text-anchor="middle">{name}</text>')
    else:
        o.append(f'      <text x="{cx}" y="{y+24}" fill="{INK}" font-size="12" font-weight="600" font-family="\'Geist\', sans-serif" text-anchor="middle">{name}</text>')
    o.append(f'      <line x1="{x}" y1="{y+hh}" x2="{x+w}" y2="{y+hh}" stroke="{line}" stroke-width="1"/>')
    yy = y + hh
    for i, a in enumerate(attrs):
        o.append(f'      <text x="{x+16}" y="{yy+20+20*i}" fill="{INK}" font-size="9" font-family="{M}">{a}</text>')
    if attrs:
        yy += ah
        o.append(f'      <line x1="{x}" y1="{yy}" x2="{x+w}" y2="{yy}" stroke="{line}" stroke-width="1"/>')
    for i, t in enumerate(ops):
        o.append(f'      <text x="{x+16}" y="{yy+20+20*i}" fill="{INK}" font-size="9" font-family="{M}">{t}</text>')
    return "\n".join(o) + "\n"
def mult(x, y, w, t):
    return f'      <rect x="{x}" y="{y}" width="{w}" height="12" rx="2" fill="{PAPER}"/>\n      <text x="{x+w/2:g}" y="{y+9}" fill="{INK}" font-size="8" font-family="{M}" text-anchor="middle" font-weight="600">{t}</text>\n'
classes = (cls(340,40,300,"ShoppingCart",["- paymentStrategy: PaymentStrategy"],["+ checkout(): void"]) +
  cls(340,220,300,"PaymentStrategy",[],["+ pay(): void"],focal=True,iface=True) +
  cls(60,400,240,"CreditCardPayment",["- cardNumber: String"],["+ pay(): void"]) +
  cls(370,400,240,"PayPalPayment",["- email: String"],["+ pay(): void"]) +
  cls(680,400,240,"UPIPayment",["- upiId: String"],["+ pay(): void"]))
items = [("Inheritance",0,"tri",40),("Realization",1,"tri",188),("Composition · owns",0,"dfil",336),("Aggregation · has",0,"dhol",484),("Association",0,"open",632),("Dependency · uses",1,"open",780)]
legend = ""
for name, dash, kind, x in items:
    col = MUTED if kind == "open" else INK
    d = f' stroke-dasharray="{"4,3" if kind=="open" else "5,4"}"' if dash else ""
    mk = {"tri": f"marker-end=\"url(#{P}-triangle)\"", "dfil": f"marker-start=\"url(#{P}-diamond-filled)\"", "dhol": f"marker-start=\"url(#{P}-diamond-hollow)\"", "open": f"marker-end=\"url(#{P}-open)\""}[kind]
    legend += f'      <line x1="{x}" y1="576" x2="{x+28}" y2="576" stroke="{col}" stroke-width="1"{d} {mk}/>\n      <text x="{x+36}" y="580" fill="{MUTED}" font-size="8.5" font-family="\'Geist\', sans-serif">{name}</text>\n\n'
body = f'''<body>
  <div class="frame">
    <p class="eyebrow">UML class · Diagram Design</p>
    <h1>Strategy pattern · payment example</h1>

    <div class="diagram-container">
    <svg viewBox="0 0 980 612" xmlns="http://www.w3.org/2000/svg" role="img" aria-labelledby="{P}-title {P}-desc">
      <title id="{P}-title">Strategy pattern · UML class diagram</title>
      <desc id="{P}-desc">Class diagram: ShoppingCart holds a PaymentStrategy, and CreditCardPayment, PayPalPayment and UPIPayment each realize the PaymentStrategy interface.</desc>
      <defs>
        <marker id="{P}-triangle" markerWidth="16" markerHeight="12" refX="15" refY="6" orient="auto" markerUnits="userSpaceOnUse"><polygon points="0 0, 16 6, 0 12" fill="{PAPER}" stroke="{INK}" stroke-width="1"/></marker>
        <marker id="{P}-diamond-filled" markerWidth="18" markerHeight="10" refX="0" refY="5" orient="auto" markerUnits="userSpaceOnUse"><polygon points="0 5, 9 0, 18 5, 9 10" fill="{INK}"/></marker>
        <marker id="{P}-diamond-hollow" markerWidth="18" markerHeight="10" refX="0" refY="5" orient="auto" markerUnits="userSpaceOnUse"><polygon points="0 5, 9 0, 18 5, 9 10" fill="{PAPER}" stroke="{INK}" stroke-width="1"/></marker>
        <marker id="{P}-open" markerWidth="10" markerHeight="8" refX="9" refY="4" orient="auto" markerUnits="userSpaceOnUse"><path d="M0,0 L9,4 L0,8" fill="none" stroke="{MUTED}" stroke-width="1"/></marker>
      </defs>

      <rect width="100%" height="100%" fill="{PAPER}"/>

      <line x1="490" y1="144" x2="490" y2="220" stroke="{MUTED}" stroke-width="1" marker-end="url(#{P}-open)"/>
      <path d="M 180 400 V 358 A 8 8 0 0 1 188 350 H 407 A 8 8 0 0 0 415 342 V 300" fill="none" stroke="{ACC}" stroke-width="1" stroke-dasharray="5,4" marker-end="url(#{P}-triangle)"/>
      <line x1="490" y1="400" x2="490" y2="300" stroke="{ACC}" stroke-width="1" stroke-dasharray="5,4" marker-end="url(#{P}-triangle)"/>
      <path d="M 800 400 V 358 A 8 8 0 0 0 792 350 H 573 A 8 8 0 0 1 565 342 V 300" fill="none" stroke="{ACC}" stroke-width="1" stroke-dasharray="5,4" marker-end="url(#{P}-triangle)"/>

{mult(498,152,28,"0..*")}{mult(498,196,16,"1")}
{classes}
      <line x1="40" y1="544" x2="940" y2="544" stroke="rgba(245,245,245,0.10)" stroke-width="0.8"/>
      <text x="40" y="560" fill="{MUTED}" font-size="8" font-family="{M}" letter-spacing="0.18em">LEGEND · RELATIONSHIPS</text>

{legend}    </svg>
    </div>
  </div>
</body>
</html>
'''
out = pathlib.Path("/Users/apple/Downloads/System Design/_pilot/states"); (out / f"{P}.html").write_text(head + body)

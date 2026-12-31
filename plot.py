"""Generate the README chart with Python's standard library."""
from pathlib import Path
from altitude import simulate

svg = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 420" font-family="sans-serif" font-size="16" fill="#21344c">',
       '<rect width="920" height="420" fill="#f7fafc"/>',
       '<text x="60" y="35" font-size="22" font-weight="bold">Height relative to initial hover (m)</text>',
       '<rect x="392" y="78" width="82" height="276" fill="#e1e7ef"/>',
       '<text x="433" y="68" text-anchor="middle">−5 N</text>']
for y in (-2, 0, 2, 4, 5, 6, 8, 10, 12):
    py = 314 - 19*y
    color = "#536378" if y == 5 else "#d2dbe6"
    svg.append(f'<path d="M64 {py}h820" stroke="{color}" stroke-dasharray="5 4"/>')
    svg.append(f'<text x="48" y="{py+5}" text-anchor="end">{y}</text>')
for t in range(0, 21, 2):
    svg.append(f'<text x="{64+41*t}" y="382" text-anchor="middle">{t}</text>')
svg.append('<text x="474" y="407" text-anchor="middle">Time (s)</text>')
for mode, color, label, x in [(False, "#b54917", "PID", 542),
                               (True, "#007676", "PID with anti-windup", 646)]:
    points = " ".join(f"{64+41*r.time:.1f},{314-19*r.height:.1f}"
                      for r in list(simulate(mode))[::5])
    dash = "" if mode else 'stroke-dasharray="8 4"'
    svg.append(f'<polyline points="{points}" stroke="{color}" {dash} stroke-width="3" fill="none"/>')
    svg.append(f'<path d="M{x} 30h32" stroke="{color}" {dash} stroke-width="3"/>')
    svg.append(f'<text x="{x+40}" y="35" fill="{color}">{label}</text>')
Path(__file__).with_name("response.svg").write_text("\n".join(svg + ["</svg>"]), encoding="utf-8")

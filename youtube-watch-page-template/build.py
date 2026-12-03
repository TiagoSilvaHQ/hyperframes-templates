# Writes index.html, the 1920x1080 YouTube watch page with a see-through video area.
import re
V = dict(x=24, y=92, w=1328, h=747, r=18)   # video area, 16:9
o = []
def box(x, y, w, h, r=8, c="#e9e9e9"):
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}"/>')
def dot(cx, cy, r, c="#e4e4e4"):
    o.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{c}"/>')
def icon(d, x, y, s=30):
    o.append(f'<path transform="translate({x} {y}) scale({s/24})" d="{d}" fill="none" stroke="#0f0f0f" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/>')

# page, with the video area cut out
o.append(f'<mask id="hole"><rect width="1920" height="1080" fill="#fff"/><rect x="{V["x"]}" y="{V["y"]}" width="{V["w"]}" height="{V["h"]}" rx="{V["r"]}" fill="#000"/></mask>')
o.append('<rect width="1920" height="1080" fill="#fff" mask="url(#hole)"/>')

# header
icon("M3 6h18M3 12h18M3 18h18", 34, 27)
box(94, 28, 37, 27, 8, "#ff0033")
o.append('<path d="M108 35l12 6.5-12 6.5z" fill="#fff"/>')
o.append('<text x="135" y="52" font-family="Roboto, Arial, sans-serif" font-weight="700" font-size="29" letter-spacing="-1.4" fill="#0f0f0f">YouTube</text>')
o.append('<rect x="560.5" y="17.5" width="720" height="49" rx="24.5" fill="#fff" stroke="#d3d3d3"/>')
o.append('<path d="M1208 18v49" stroke="#d3d3d3"/>')
box(582, 36, 90, 12, 6)
icon("M10.5 4a6.5 6.5 0 1 0 0 13 6.5 6.5 0 0 0 0-13zM15.5 15.5L20 20", 1229, 28)
dot(1328, 42, 25, "#f2f2f2")
icon("M12 3a3 3 0 0 0-3 3v5a3 3 0 0 0 6 0V6a3 3 0 0 0-3-3zM6 11a6 6 0 0 0 12 0M12 17v4", 1313, 27)
dot(1740, 42, 17); dot(1800, 42, 17); dot(1862, 42, 21, "#d9d9d9")

# title, channel row
box(24, 861, 760, 26)
dot(49, 934, 26)
box(88, 915, 140, 16); box(88, 941, 104, 12, 6)
box(260, 909, 76, 50, 25, "#d9d9d9")
box(350, 909, 116, 50, 25, "#f2f2f2")
# actions
box(920, 909, 180, 50, 25, "#f2f2f2")
icon("M7 10v10H3V10zM7 10l4-7c2 0 3 1 2.500 3l-.5 3h6c1.500 0 2 1 1.700 2.300l-1.700 7c-.3 1-1 1.700-2 1.700H7", 940, 919)
box(980, 928, 38, 12, 6, "#dcdcdc")
o.append('<path d="M1032 919v30" stroke="#d6d6d6"/>')
icon("M17 14V4h4v10zM17 14l-4 7c-2 0-3-1-2.500-3l.5-3H5c-1.500 0-2-1-1.700-2.300L5 5.700C5.300 4.700 6 4 7 4h10", 1048, 920)
for x in (1112, 1174, 1236):
    dot(x + 25, 934, 25, "#f2f2f2")
dot(1327, 934, 25, "#f2f2f2")
icon("M13 5l8 7-8 7v-4c-5 0-8 1-10 4 0-6 3-10 10-11z", 1122, 919)
icon("M6 3h12v18l-6-5-6 5z", 1184, 919)
icon("M5 12h.01M12 12h.01M19 12h.01", 1312, 919)

# description box, no text
box(24, 982, 1328, 130, 16, "#f2f2f2")
box(42, 1003, 230, 14, 7, "#dedede")
box(42, 1033, 1180, 12, 6, "#e2e2e2"); box(42, 1058, 900, 12, 6, "#e2e2e2")

# sidebar: chips and empty placeholders
x = 1376
for i, w in enumerate((56, 150, 100, 100)):
    box(x, 92, w, 40, 10, "#d9d9d9" if i == 0 else "#f2f2f2"); x += w + 12
for i in range(5):
    y = 146 + i * 188
    box(1376, y, 312, 176, 12)
    box(1704, y + 10, 190, 15); box(1704, y + 36, 150, 15)
    box(1704, y + 70, 100, 11, 5); box(1704, y + 92, 130, 11, 5)

page = ('<!DOCTYPE html><html><head><meta charset="UTF-8"><style>html,body{margin:0;background:transparent;overflow:hidden}svg{display:block}</style></head><body>\n'
        '<svg width="1920" height="1080" viewBox="0 0 1920 1080">\n' + "\n".join(o) + '\n</svg></body></html>\n')
open("index.html", "w").write(page)

# dark mode: same page, other colors (the mask and the white play triangle stay)
DARK = {"#fff": "#0f0f0f", "#0f0f0f": "#f1f1f1", "#d3d3d3": "#303030", "#d6d6d6": "#3f3f3f",
        "#f2f2f2": "#222222", "#e9e9e9": "#272727", "#e4e4e4": "#272727", "#e2e2e2": "#333333",
        "#dedede": "#373737", "#dcdcdc": "#3a3a3a", "#d9d9d9": "#3a3a3a"}
def dark(el):
    if el.startswith("<mask") or el.startswith('<path d="M108'):
        return el
    return re.sub(r'(fill|stroke)="(#\w+)"', lambda m: f'{m[1]}="{DARK.get(m[2], m[2])}"', el)
dark_page = page.replace("\n".join(o), "\n".join(map(dark, o)))
open("index-dark.html", "w").write(dark_page)

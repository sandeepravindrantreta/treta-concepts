import base64, io
from PIL import Image

RAW = "/home/claude/b2/raw/"

def photo(name, w=1200, q=70):
    im = Image.open(RAW + name + ".jpg").convert("RGB")
    if im.width > w:
        im = im.resize((w, int(w * im.height / im.width)))
    b = io.BytesIO()
    im.save(b, "JPEG", quality=q, optimize=True, progressive=True)
    return "data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode(), im.width, im.height

def img(name, alt, w=1200, q=70, extra=""):
    d, iw, ih = photo(name, w, q)
    return f'<img src="{d}" alt="{alt}" width="{iw}" height="{ih}" loading="lazy" decoding="async"{extra}>'

INTER = '<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">'

def finish(html, font_href, three=False):
    html = html.replace("</style>", ".proto b{color:#fff}.ph .fignum{background:#fff!important}.logos span{color:var(--mute)}.app .h4{margin:0 0 4px}</style>", 1)
    html = html.replace(INTER, f'<link href="{font_href}" rel="stylesheet">')
    if three:
        lib = open("/home/claude/fx/three-lite2.js").read()
        i = html.rfind("<script>")
        html = html[:i] + "<script>" + lib + "</script>\n" + html[i:]
    return html

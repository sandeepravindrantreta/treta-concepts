"""Professional prototype builder: one base, per-company theme + content."""
import html, json

def e(s):
    return html.escape(s, quote=True)

BASE_CSS = r"""
*{box-sizing:border-box}html{scroll-behavior:smooth;-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--ink);font:400 17px/1.65 var(--body);-webkit-font-smoothing:antialiased}
img{max-width:100%;display:block}a{color:inherit}
h1,h2,h3{font-family:var(--display);font-weight:var(--dw,500);letter-spacing:var(--dls,-.01em);line-height:1.08;margin:0;color:var(--head,var(--ink))}
h1{font-size:clamp(40px,5.6vw,76px)}h2{font-size:clamp(30px,3.6vw,48px)}h3{font-size:21px;line-height:1.25}
p{margin:0}.wrap{max-width:1200px;margin:0 auto;padding:0 28px}
.eyebrow{display:block;font:600 13px/1 var(--body);letter-spacing:.16em;text-transform:uppercase;color:var(--accent);margin-bottom:18px}
.lead{font-size:19px;color:var(--mute);max-width:56ch}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:10px;min-height:48px;padding:0 24px;border-radius:var(--r-btn,4px);background:var(--accent);color:var(--on-accent,#fff);font:600 15px var(--body);text-decoration:none;border:1.5px solid var(--accent);transition:background .2s,color .2s}
.btn:hover{background:var(--accent-d);border-color:var(--accent-d)}
.btn.line{background:transparent;color:var(--ink);border-color:var(--line2)}.btn.line:hover{border-color:var(--ink)}
.on-dark .btn.line{color:#fff;border-color:rgba(255,255,255,.55)}.on-dark .btn.line:hover{border-color:#fff}
/* prototype notice */
.proto{background:#141414;color:#d9d9d9;font:500 13px/1.45 var(--body);padding:9px 0;text-align:center}
.proto .wrap{padding:0 20px}.proto b{color:#fff}
.badge{position:fixed;left:14px;bottom:14px;z-index:60;background:#141414;color:#fff;font:600 12.5px var(--body);letter-spacing:.06em;text-transform:uppercase;padding:7px 11px;border-radius:3px;opacity:.88;pointer-events:none}
/* header */
header.site{position:sticky;top:0;z-index:50;background:var(--hdr,rgba(255,255,255,.94));backdrop-filter:saturate(1.4) blur(10px);border-bottom:1px solid var(--line)}
header.site .wrap{display:flex;align-items:center;justify-content:space-between;gap:24px;height:76px}
.brand{display:flex;align-items:center;gap:12px;text-decoration:none;color:var(--head,var(--ink))}
.brand img{height:var(--logo-h,44px);width:auto}.brand span{font:var(--brand-font);letter-spacing:var(--brand-ls,0)}
#links{display:flex;align-items:center;gap:30px}
#links a{text-decoration:none;font:500 15px var(--body);color:var(--ink)}#links a:hover{color:var(--accent)}
#links a.btn{color:var(--on-accent,#fff);min-height:44px;padding:0 20px}
#menu{display:none;width:46px;height:46px;border:1px solid var(--line2);background:transparent;border-radius:4px;color:var(--ink);cursor:pointer}
/* hero variants */
.hero{position:relative}
.hero-full{min-height:min(86vh,820px);display:flex;align-items:flex-end;color:#fff;overflow:hidden}
.hero-full .bg{position:absolute;inset:0;overflow:hidden}
.hero-full .bg img{width:100%;height:100%;object-fit:cover;transform:scale(1.06);transition:transform 2.4s cubic-bezier(.2,.7,.2,1)}
.loaded .hero-full .bg img{transform:none}
.hero-full .bg:after{content:"";position:absolute;inset:0;background:var(--shade,linear-gradient(180deg,rgba(0,0,0,.15) 0%,rgba(0,0,0,.25) 40%,rgba(0,0,0,.72) 100%))}
.hero-full .wrap{position:relative;padding-top:120px;padding-bottom:72px;width:100%}
.hero-full h1{color:#fff;max-width:15ch}.hero-full .lead{color:rgba(255,255,255,.88);margin-top:22px}
.hero-full .eyebrow{color:var(--hero-eyebrow,#fff)}
.hero-split{padding:72px 0 88px}
.hero-split .wrap{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.08fr);gap:64px;align-items:center}
.hero-split .lead{margin-top:22px}
.hero-split figure{margin:0;position:relative;border-radius:var(--r-img,6px);overflow:hidden;aspect-ratio:var(--hero-ar,4/5);background:var(--soft)}
.hero-split figure img{width:100%;height:100%;object-fit:cover;transform:scale(1.04);transition:transform 2.4s cubic-bezier(.2,.7,.2,1)}
.loaded .hero-split figure img{transform:none}
.cta{display:flex;flex-wrap:wrap;gap:12px;margin-top:34px}
.hero-meta{display:flex;flex-wrap:wrap;gap:10px 28px;margin-top:40px;padding-top:24px;border-top:1px solid var(--line);font-size:15px;color:var(--mute)}
.hero-full .hero-meta{border-color:rgba(255,255,255,.28);color:rgba(255,255,255,.85)}
.hero-meta b{color:var(--head,var(--ink));font-weight:600}.hero-full .hero-meta b{color:#fff}
/* sections */
section.s{padding:112px 0}section.s.tight{padding:80px 0}
.s.alt{background:var(--soft)}.s.dark{background:var(--dark);color:var(--dark-ink)}
.s.dark h2,.s.dark h3{color:#fff}.s.dark .lead,.s.dark p.mute{color:var(--dark-mute)}
.head{display:flex;justify-content:space-between;align-items:flex-end;gap:32px;margin-bottom:48px}
.head .lead{margin-top:14px}
.mute{color:var(--mute)}
/* facts row */
.facts{display:grid;grid-template-columns:repeat(var(--fcols,3),minmax(0,1fr));gap:0;border-top:1px solid var(--line)}
.facts div{padding:30px 28px 6px 0}.facts div+div{padding-left:28px;border-left:1px solid var(--line)}
.facts strong{display:block;font:var(--fact-font);color:var(--accent);margin-bottom:6px}
.facts span{color:var(--mute);font-size:15.5px}
/* products */
.chips{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:34px}
.chips button{min-height:42px;padding:0 18px;border-radius:999px;border:1px solid var(--line2);background:transparent;color:var(--ink);font:500 14.5px var(--body);cursor:pointer}
.chips button[aria-pressed=true]{background:var(--ink);border-color:var(--ink);color:var(--bg)}
.grid{display:grid;grid-template-columns:repeat(var(--gcols,4),minmax(0,1fr));gap:34px 24px}
.grid.g4{--gcols:4}.grid.g3{--gcols:3}.grid.g2{--gcols:2}
.card{text-decoration:none;color:inherit;display:block}
.card .ph{aspect-ratio:var(--card-ar,4/5);border-radius:var(--r-img,6px);overflow:hidden;background:var(--soft);margin-bottom:16px}
.card .ph img{width:100%;height:100%;object-fit:cover;transition:transform .6s cubic-bezier(.2,.7,.2,1)}
.card:hover .ph img{transform:scale(1.035)}
.card h3{font:600 16.5px/1.35 var(--body);color:var(--ink);letter-spacing:0}
.card .price{margin-top:5px;font-size:15px;color:var(--mute)}.card .tag{display:inline-block;margin-top:8px;font-size:13px;color:var(--accent)}
.card[hidden]{display:none}
/* story */
.story{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:72px;align-items:center}
.story figure{margin:0;border-radius:var(--r-img,6px);overflow:hidden;aspect-ratio:var(--story-ar,4/5)}
.story figure img{width:100%;height:100%;object-fit:cover}
.story p+p{margin-top:16px}.story .lead{margin:18px 0 22px}
figcaption{font-size:13.5px;color:var(--mute);margin-top:10px}
.timeline{list-style:none;padding:0;margin:30px 0 0;border-top:1px solid var(--line)}
.timeline li{display:grid;grid-template-columns:90px minmax(0,1fr);gap:18px;padding:16px 0;border-bottom:1px solid var(--line)}
.timeline b{font:var(--fact-font);font-size:20px;color:var(--accent)}
.duo{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:24px}
.duo figure{margin:0;border-radius:var(--r-img,6px);overflow:hidden;aspect-ratio:4/3}.duo img{width:100%;height:100%;object-fit:cover}
.trio{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px}
.trio.quad{grid-template-columns:repeat(4,minmax(0,1fr))}
.tile{border-top:2px solid var(--accent);padding-top:22px}.tile h3{margin-bottom:10px}.tile p{color:var(--mute)}
.s.dark .tile p{color:var(--dark-mute)}
/* visit */
.visit{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:40px}
.visit h3{font:600 13px var(--body);letter-spacing:.14em;text-transform:uppercase;color:var(--accent);margin-bottom:14px}
.visit p,.visit li{font-size:16.5px}.visit ul{list-style:none;padding:0;margin:0}.visit li{display:flex;justify-content:space-between;gap:16px;padding:7px 0;border-bottom:1px solid var(--line)}
.visit a{overflow-wrap:anywhere}
.s.dark .visit li{border-color:rgba(255,255,255,.14)}
/* form */
.formwrap{display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr);gap:64px;align-items:start}
form.req{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px;background:var(--card,#fff);padding:32px;border-radius:var(--r-img,6px);border:1px solid var(--line)}
form.req label{display:grid;gap:7px;font:500 14px var(--body);color:var(--ink)}
form.req .full{grid-column:1/-1}
form.req input,form.req select,form.req textarea{font:400 16px var(--body);min-height:46px;padding:10px 12px;border:1px solid var(--line2);border-radius:4px;background:#fff;color:#1b1b1b;width:100%}
form.req textarea{min-height:96px;resize:vertical}
form.req button{grid-column:1/-1}
[data-form-msg]{grid-column:1/-1;font-size:14.5px;color:var(--accent);min-height:20px}
/* faq */
.faq details{border-bottom:1px solid var(--line);padding:20px 0}.faq summary{cursor:pointer;font:600 17px var(--body);list-style:none;display:flex;justify-content:space-between;gap:20px}
.faq summary::-webkit-details-marker{display:none}.faq summary:after{content:"+";color:var(--accent);font-size:22px;line-height:1}.faq details[open] summary:after{content:"\2013"}
.faq p{margin-top:10px;color:var(--mute)}
/* footer */
footer.site{background:var(--foot,#141414);color:#c9c9c9;padding:72px 0 40px;font-size:15px}
footer.site .cols{display:grid;grid-template-columns:1.4fr 1fr 1fr 1fr;gap:40px}
footer.site h4{margin:0 0 14px;color:#fff;font:600 13px var(--body);letter-spacing:.14em;text-transform:uppercase}
footer.site a{color:#c9c9c9;text-decoration:none;display:block;padding:4px 0;overflow-wrap:anywhere}footer.site a:hover{color:#fff}
footer.site .fname{font:var(--brand-font);color:#fff;font-size:22px;margin-bottom:12px}
footer.site .legal{margin-top:56px;padding-top:24px;border-top:1px solid rgba(255,255,255,.14);display:flex;flex-wrap:wrap;justify-content:space-between;gap:12px;font-size:13.5px;color:#a3a3a3}
/* motion */
.rv{opacity:0;transform:translateY(18px);transition:opacity .9s cubic-bezier(.2,.7,.2,1),transform .9s cubic-bezier(.2,.7,.2,1)}
.rv.in{opacity:1;transform:none}
@media (prefers-reduced-motion:reduce){.rv{opacity:1;transform:none;transition:none}.hero-full .bg img,.hero-split figure img{transform:none!important;transition:none}html{scroll-behavior:auto}}
:focus-visible{outline:2px solid var(--accent);outline-offset:3px}
[hidden]{display:none!important}
@media(max-width:1020px){.grid.g4{--gcols:3}.story,.formwrap{grid-template-columns:minmax(0,1fr);gap:40px}.hero-split .wrap{grid-template-columns:minmax(0,1fr);gap:40px}footer.site .cols{grid-template-columns:1fr 1fr}}
@media(max-width:860px){.trio.quad{grid-template-columns:repeat(2,minmax(0,1fr))}#menu{display:inline-flex;align-items:center;justify-content:center}#links{display:none;position:absolute;left:0;right:0;top:76px;background:var(--bg);flex-direction:column;align-items:stretch;gap:0;padding:8px 28px 24px;border-bottom:1px solid var(--line)}
#links.open{display:flex}#links a{padding:14px 0;border-bottom:1px solid var(--line);min-height:44px}#links a.btn{margin-top:14px;border-bottom:0}
.visit,.trio{grid-template-columns:minmax(0,1fr)}.facts{grid-template-columns:minmax(0,1fr)}.facts div,.facts div+div{padding:20px 0;border-left:0;border-bottom:1px solid var(--line)}
section.s{padding:76px 0}.head{flex-direction:column;align-items:flex-start}.hero-split{padding:40px 0 64px}}
@media(max-width:600px){.wrap{padding:0 20px}.grid.g4,.grid.g3{--gcols:2}.grid{gap:26px 14px}.duo{grid-template-columns:minmax(0,1fr)}form.req{grid-template-columns:minmax(0,1fr);padding:22px}footer.site .cols{grid-template-columns:minmax(0,1fr)}
.hero-full{min-height:78vh}.hero-full .wrap{padding-bottom:48px}.lead{font-size:17.5px}.badge{left:10px;bottom:10px}.brand span{font-size:18px!important}}
"""

JS = r"""
(function(){
const d=document;d.documentElement.classList.add('js');
requestAnimationFrame(()=>d.body.classList.add('loaded'));
const m=d.getElementById('menu'),l=d.getElementById('links');
if(m){m.addEventListener('click',()=>{const o=l.classList.toggle('open');m.setAttribute('aria-expanded',o)});l.querySelectorAll('a').forEach(a=>a.addEventListener('click',()=>{l.classList.remove('open');m.setAttribute('aria-expanded','false')}))}
const rv=[...d.querySelectorAll('.rv')];
if('IntersectionObserver' in window&&!matchMedia('(prefers-reduced-motion: reduce)').matches){const io=new IntersectionObserver(es=>es.forEach(x=>{if(x.isIntersecting){x.target.classList.add('in');io.unobserve(x.target)}}),{rootMargin:'0px 0px -8% 0px'});rv.forEach(x=>io.observe(x));setTimeout(()=>rv.forEach(x=>x.classList.add('in')),2500)}else rv.forEach(x=>x.classList.add('in'));
const chips=d.getElementById('chips');
if(chips){const cards=[...d.querySelectorAll('[data-grid] .card')];chips.addEventListener('click',ev=>{const b=ev.target.closest('button');if(!b)return;chips.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',x===b));const c=b.dataset.cat;cards.forEach(k=>k.hidden=!(c==='all'||k.dataset.cat===c))})}
d.querySelectorAll('form.req').forEach(f=>f.addEventListener('submit',ev=>{ev.preventDefault();f.querySelector('[data-form-msg]').textContent="Prototype: this form doesn't send anything."}));
})();
"""

def img(src, alt, eager=False, w=None, h=None):
    dims = f' width="{w}" height="{h}"' if w and h else ''
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return f'<img src="{e(src)}" alt="{e(alt)}"{dims} {load} decoding="async">'

def page(c):
    import re
    b = c['body']; i = b.find('</section>')
    c['body'] = b[:i].replace(' class="rv"', '').replace('class="rv" ', '').replace('"rv crop"', '"crop"') + b[i:]
    t = c["theme"]
    theme = ":root{" + ";".join(f"--{k}:{v}" for k, v in t.items()) + "}"
    links = "".join(f'<a href="#{h}">{e(n)}</a>' for n, h in c["nav"]) + f'<a class="btn" href="#{c["cta"][1]}">{e(c["cta"][0])}</a>'
    logo = f'<img src="{e(c["logo"])}" alt="" aria-hidden="true">' if c.get("logo") else ""
    brand = f'<a class="brand" href="#top" aria-label="{e(c["name"])} home">{logo}<span>{e(c["brand_text"])}</span></a>' if c.get("brand_text") is not None else f'<a class="brand" href="#top" aria-label="{e(c["name"])} home">{logo}</a>'
    proto = (f'<div class="proto"><div class="wrap"><b>Prototype concept.</b> Not the official {e(c["name"])} website. '
             f'Unofficial redesign by Dhruva Sandeep, Treta Partners, built from public information on {e(c["domain"])}. Demo only.</div></div>')
    foot = c["footer"]
    fcols = "".join(f'<div><h4>{e(h)}</h4>{"".join(x for x in items)}</div>' for h, items in foot["cols"])
    return f"""<!DOCTYPE html>
<html lang="{c.get('lang','en')}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{e(c['name'])} (prototype concept)</title>
<meta name="description" content="Prototype concept for {e(c['name'])}. Not the official website.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="{c['fonts']}" rel="stylesheet">
<style>{theme}{BASE_CSS}{c.get('css','')}</style>
</head>
<body>
{proto}
<header class="site"><div class="wrap">{brand}<button id="menu" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="links"><svg width="20" height="20" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M3 6h14M3 10h14M3 14h14"/></svg></button><nav id="links" aria-label="Main">{links}</nav></div></header>
<main id="top">
{c['body']}
</main>
<footer class="site"><div class="wrap"><div class="cols"><div><div class="fname">{e(c['name'])}</div><p>{e(foot['about'])}</p></div>{fcols}</div>
<div class="legal"><span>Prototype by Dhruva Sandeep, Treta Partners. Not affiliated with {e(c['legal'])}.</span><span>{foot['credit']}</span></div></div></footer>
<div class="badge" aria-hidden="true">Prototype</div>
<script>{JS}</script>
</body>
</html>"""

def product_grid(items, cats=None, cols=4, ar="4/5"):
    chips = ""
    if cats:
        chips = '<div class="chips" id="chips" role="group" aria-label="Filter">' + "".join(
            f'<button type="button" data-cat="{e(k)}" aria-pressed="{"true" if i == 0 else "false"}">{e(n)}</button>' for i, (k, n) in enumerate(cats)) + "</div>"
    cards = "".join(
        f'<article class="card rv" data-cat="{e(it.get("cat",""))}"><div class="ph">{img(it["img"], it["name"])}</div><h3>{e(it["name"])}</h3>'
        + (f'<p class="price">{e(it["price"])}</p>' if it.get("price") else "")
        + (f'<span class="tag">{e(it["tag"])}</span>' if it.get("tag") else "") + "</article>"
        for it in items)
    return f'{chips}<div class="grid g{cols}" data-grid style="--card-ar:{ar}">{cards}</div>'

def facts(rows, cols=3):
    return f'<div class="facts rv" style="--fcols:{cols}">' + "".join(f'<div><strong>{e(a)}</strong><span>{e(b)}</span></div>' for a, b in rows) + "</div>"

def timeline(rows):
    return '<ol class="timeline">' + "".join(f'<li><b>{e(a)}</b><span>{e(b)}</span></li>' for a, b in rows) + "</ol>"

def form(fields, button, note=""):
    out = []
    for f in fields:
        kind, label = f[0], f[1]
        full = ' class="full"' if (len(f) > 2 and f[2] == "full") or kind == "textarea" else ""
        nm = label.lower().split()[0].strip(",:")
        if kind == "select":
            opts = "".join(f"<option>{e(o)}</option>" for o in f[3])
            ctrl = f'<select name="{nm}">{opts}</select>'
        elif kind == "textarea":
            ctrl = f'<textarea name="{nm}"></textarea>'
        else:
            ctrl = f'<input type="{kind}" name="{nm}" autocomplete="off">'
        out.append(f'<label{full}>{e(label)}{ctrl}</label>')
    return f'<form class="req rv" novalidate>{"".join(out)}<button class="btn" type="submit">{e(button)}</button><p data-form-msg aria-live="polite">{e(note)}</p></form>'

def visit(cols):
    return '<div class="visit">' + "".join(f'<div class="rv"><h3>{e(h)}</h3>{body}</div>' for h, body in cols) + "</div>"

def hours(rows):
    return "<ul>" + "".join(f"<li><span>{e(a)}</span><span>{e(b)}</span></li>" for a, b in rows) + "</ul>"

def flink(text, href="#top"):
    return f'<a href="{href}">{e(text)}</a>'

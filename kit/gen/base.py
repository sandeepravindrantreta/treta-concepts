"""Shared design system for the prototype sites (Stripe / Linear inspired)."""
import math, html

def esc(s):
    return html.escape(str(s), quote=True)

# ---------- isometric line figures (Linear "Fig" style) ----------
C, S = math.cos(math.radians(30)), math.sin(math.radians(30))

def P(x, y, z, ox=160, oy=150, k=1.0):
    return (ox + (x - y) * C * k, oy + (x + y) * S * k - z * k)

def box(x, y, z, w, d, h, ox=160, oy=150, k=1.0, cls="ln", hidden=False):
    pts = {}
    for i, (a, b, c) in enumerate([(0,0,0),(w,0,0),(w,d,0),(0,d,0),(0,0,h),(w,0,h),(w,d,h),(0,d,h)]):
        pts[i] = P(x + a, y + b, z + c, ox, oy, k)
    vis = [(4,5),(5,6),(6,7),(7,4),(1,5),(2,6),(3,7),(1,2),(2,3)]
    hid = [(0,1),(0,3),(0,4)]
    out = []
    face = " ".join(f"{pts[i][0]:.1f},{pts[i][1]:.1f}" for i in (4,5,6,7))
    out.append(f'<polygon points="{face}" class="face"/>')
    for a, b in vis:
        out.append(f'<line x1="{pts[a][0]:.1f}" y1="{pts[a][1]:.1f}" x2="{pts[b][0]:.1f}" y2="{pts[b][1]:.1f}" class="{cls}"/>')
    if hidden:
        for a, b in hid:
            out.append(f'<line x1="{pts[a][0]:.1f}" y1="{pts[a][1]:.1f}" x2="{pts[b][0]:.1f}" y2="{pts[b][1]:.1f}" class="hid"/>')
    return "".join(out)

def line3(a, b, ox=160, oy=150, k=1.0, cls="ln"):
    p, q = P(*a, ox, oy, k), P(*b, ox, oy, k)
    return f'<line x1="{p[0]:.1f}" y1="{p[1]:.1f}" x2="{q[0]:.1f}" y2="{q[1]:.1f}" class="{cls}"/>'

def fig(inner, label):
    return (f'<div class="fig"><span class="fignum">{esc(label)}</span>'
            f'<svg viewBox="0 0 320 240" aria-hidden="true">{inner}</svg></div>')

def stack(n=6, w=120, d=120, h=10, gap=8, ox=160, oy=110):
    return "".join(box(0, 0, i * (h + gap), w, d, h, ox, oy) for i in range(n))

def steps_fig(n=7, ox=150, oy=120):
    return "".join(box(i * 16, 0, 0, 12, 90, 20 + i * 14, ox - 40, oy - 10) for i in range(n))

def cubes(ox=160, oy=120):
    spots = [(0,0,0),(50,0,0),(0,50,0),(50,50,0),(25,25,50),(75,25,50)]
    return "".join(box(x, y, z, 42, 42, 42, ox - 30, oy - 20) for x, y, z in spots)

# ---------- page shell ----------
BASE_CSS = r"""
*{box-sizing:border-box;min-width:0}
[hidden]{display:none!important}
html{scroll-behavior:smooth;scroll-padding-top:76px;-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.6 Inter,system-ui,-apple-system,"Segoe UI",sans-serif;font-feature-settings:"cv11","ss01";overflow-x:clip;-webkit-font-smoothing:antialiased}
a{color:inherit}
svg{max-width:100%}
h1,h2,h3{font-weight:600;letter-spacing:-.035em;line-height:1.04;text-wrap:balance;margin:0}
h1{font-size:clamp(40px,5.6vw,72px)}
h2{font-size:clamp(30px,3.6vw,48px)}
h3{font-size:18px;letter-spacing:-.015em;line-height:1.3}
h1 .m,h2 .m{color:var(--mute2)}
p{margin:0 0 12px}
.wrap{max-width:1200px;margin:0 auto;padding:0 max(4vw,16px)}
.band{padding:clamp(64px,8vw,120px) 0}
.proto{position:relative;z-index:40;background:var(--protoBg);color:var(--protoInk);font-size:13px;line-height:1.45;padding:8px 16px;text-align:center}
.proto b{font-weight:600;color:var(--accent)}
.badge{position:fixed;left:12px;bottom:12px;z-index:50;background:var(--ink);color:var(--bg);font-size:13px;font-weight:600;padding:6px 12px;border-radius:999px;box-shadow:0 6px 20px rgba(0,0,0,.2)}
header.nav{position:sticky;top:0;z-index:30;background:color-mix(in srgb,var(--bg) 78%,transparent);backdrop-filter:saturate(1.4) blur(14px);-webkit-backdrop-filter:saturate(1.4) blur(14px);border-bottom:1px solid var(--line)}
header.nav .wrap{display:flex;align-items:center;gap:20px;height:64px;position:relative}
.logo{display:flex;align-items:center;gap:10px;text-decoration:none;font-weight:600;letter-spacing:-.02em;font-size:16px;margin-right:auto;white-space:nowrap}
.logo svg{width:26px;height:26px;flex:none}
.links{display:flex;gap:4px;list-style:none;margin:0;padding:0}
.links a{display:flex;align-items:center;min-height:44px;padding:0 12px;text-decoration:none;font-size:14px;color:var(--mute);border-radius:8px;transition:color .15s,background .15s}
.links a:hover{color:var(--ink);background:var(--hover)}
.menu{display:none;width:44px;height:44px;border:1px solid var(--line);border-radius:10px;background:transparent;color:inherit;cursor:pointer}
.menu svg{width:18px;height:18px}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:44px;padding:0 18px;border-radius:999px;font:500 15px Inter,system-ui,sans-serif;text-decoration:none;background:var(--btn);color:var(--btnInk);border:1px solid var(--btn);cursor:pointer;transition:transform .15s,opacity .15s,box-shadow .2s;white-space:nowrap}
.btn:hover{opacity:.92;box-shadow:0 6px 24px var(--glow)}
.btn.sec{background:transparent;color:var(--ink);border-color:var(--line2)}
.btn.sec:hover{background:var(--hover)}
.btn .ar{transition:transform .15s}
.btn:hover .ar{transform:translateX(3px)}
:focus-visible{outline:2px solid var(--accent);outline-offset:3px}
.pill{display:inline-flex;align-items:center;gap:8px;min-height:32px;padding:4px 12px 4px 4px;border:1px solid var(--line);border-radius:999px;font-size:13px;color:var(--mute);text-decoration:none;background:var(--card)}
.pill b{font-weight:600;color:var(--ink);background:var(--hover);border-radius:999px;padding:2px 8px}
.hero{position:relative;overflow:hidden;padding:clamp(48px,7vw,104px) 0 clamp(40px,5vw,72px)}
.hero .wrap{position:relative;z-index:2}
.hero .sub{font-size:clamp(17px,1.5vw,19px);color:var(--mute);max-width:52ch;margin:22px 0 0}
.hero .cta{display:flex;flex-wrap:wrap;gap:10px;margin-top:30px}
.shot{margin-top:clamp(40px,5vw,64px);position:relative}
.window{background:var(--win);border:1px solid var(--line2);border-radius:14px;box-shadow:0 30px 80px -20px rgba(0,0,0,.35),0 0 0 1px rgba(255,255,255,.02) inset;overflow:hidden}
.bar{display:flex;align-items:center;gap:8px;height:40px;padding:0 14px;border-bottom:1px solid var(--line);background:var(--winBar)}
.dots{display:flex;gap:6px}.dots i{width:10px;height:10px;border-radius:50%;background:var(--line2)}
.url{flex:1;max-width:420px;margin:0 auto;height:26px;border-radius:7px;background:var(--hover);font-size:13px;color:var(--mute);display:flex;align-items:center;justify-content:center;overflow:hidden;white-space:nowrap;text-overflow:ellipsis;padding:0 10px}
.samp{font-size:13px;color:var(--mute);margin-top:12px}
.logos{border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
.logos .wrap{display:flex;flex-wrap:wrap;justify-content:space-between;gap:14px 28px;padding-top:26px;padding-bottom:26px}
.logos span{font-weight:600;letter-spacing:-.02em;color:var(--mute2);font-size:17px;white-space:nowrap}
.stats{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));border:1px solid var(--line);border-radius:16px;overflow:hidden;margin-top:40px}
.stats div{padding:28px 24px;border-left:1px solid var(--line)}
.stats div:first-child{border-left:0}
.stats strong{display:block;font-size:clamp(30px,3.6vw,44px);font-weight:600;letter-spacing:-.04em;line-height:1;white-space:nowrap;font-variant-numeric:tabular-nums}
.stats span{display:block;color:var(--mute);font-size:14px;margin-top:10px}
.bento{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin-top:40px}
.cell{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:22px;display:flex;flex-direction:column;gap:6px;transition:border-color .2s}
.cell:hover{border-color:var(--line2)}
.cell.tint{--c:var(--accent);background:linear-gradient(180deg,color-mix(in srgb,var(--c) 13%,var(--card)) 0%,var(--card) 72%);border-color:color-mix(in srgb,var(--c) 28%,var(--line))}
.cell.tint .fig .ln{stroke:color-mix(in srgb,var(--c) 75%,var(--figInk))}
.cell.tint .fig .hid{stroke:var(--c)}
.cell.tint .fig .face{fill:color-mix(in srgb,var(--c) 9%,transparent)}
.cell.tint .fig .acc{stroke:var(--c);stroke-width:2}
.cell.tint .fig .accf{fill:var(--c)}
.cell.tint .fignum{color:var(--c)}
.cell.tint h3::before{content:"";display:inline-block;width:8px;height:8px;border-radius:50%;background:var(--c);margin-right:8px;vertical-align:middle;position:relative;top:-2px}
.cell p{color:var(--mute);margin:0;font-size:15px}
.fig{position:relative;border-radius:10px;margin:-6px -6px 14px;aspect-ratio:4/3}
.fig svg{position:absolute;inset:0;width:100%;height:100%}
.fignum{position:absolute;left:8px;top:6px;font:500 13px ui-monospace,SFMono-Regular,Menlo,monospace;color:var(--mute2);letter-spacing:.04em}
.fig .ln{stroke:var(--figInk);stroke-width:1;fill:none;vector-effect:non-scaling-stroke}
.fig .hid{stroke:var(--figInk);stroke-width:1;stroke-dasharray:2 3;opacity:.4;fill:none}
.fig .face{fill:var(--figFace)}
.fig .acc{stroke:var(--accent);stroke-width:1.5;fill:none}
.fig .accf{fill:var(--accent)}
.head{display:flex;flex-wrap:wrap;gap:20px;align-items:end;justify-content:space-between}
.head p{color:var(--mute);max-width:48ch;margin:14px 0 0}
.tools{display:flex;flex-wrap:wrap;gap:10px;align-items:center;justify-content:space-between;margin-top:32px}
.chips{display:flex;flex-wrap:wrap;gap:6px}
.chips button{min-height:40px;padding:0 14px;border-radius:999px;border:1px solid var(--line);background:transparent;color:var(--mute);font:500 14px Inter,system-ui,sans-serif;cursor:pointer;transition:all .15s}
.chips button:hover{color:var(--ink);border-color:var(--line2)}
.chips button[aria-pressed=true]{background:var(--ink);color:var(--bg);border-color:var(--ink)}
.search{display:flex;align-items:center;gap:8px;border:1px solid var(--line);border-radius:999px;padding:0 14px;min-height:44px;background:var(--card);width:min(100%,320px)}
.search svg{width:16px;height:16px;flex:none;color:var(--mute)}
.search input{border:0;background:transparent;color:inherit;font:16px Inter,system-ui,sans-serif;width:100%;min-height:42px;outline:none}
.list{margin-top:16px;border:1px solid var(--line);border-radius:14px;overflow:hidden;background:var(--card)}
.row{display:grid;grid-template-columns:36px minmax(0,1.1fr) minmax(0,2fr) 150px 20px;gap:16px;align-items:center;padding:14px 18px;border-top:1px solid var(--line);text-decoration:none;transition:background .15s}
.row:first-child{border-top:0}
.row:hover{background:var(--hover)}
.row .ic{width:36px;height:36px;border-radius:9px;display:grid;place-items:center;background:color-mix(in srgb,var(--c,var(--accent)) 14%,transparent);color:var(--c,var(--accent))}
.row .ic svg{width:18px;height:18px}
.row b{font-weight:600;font-size:15px;letter-spacing:-.01em}
.row .d{color:var(--mute);font-size:14px}
.row .tag{justify-self:end}
.tag{font-size:13px;font-weight:500;padding:3px 9px;border-radius:999px;border:1px solid color-mix(in srgb,var(--c,var(--mute)) 35%,transparent);color:var(--c,var(--mute));background:color-mix(in srgb,var(--c,var(--mute)) 8%,transparent);white-space:nowrap}
.row .go{color:var(--mute2)}
.empty{display:none;padding:28px;text-align:center;color:var(--mute);border:1px dashed var(--line2);border-radius:14px;margin-top:16px}
.split{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.1fr);gap:clamp(28px,5vw,72px);align-items:center}
.seg{display:inline-flex;border:1px solid var(--line);border-radius:999px;padding:3px;background:var(--card);margin-top:24px}
.seg button{min-height:40px;padding:0 16px;border:0;border-radius:999px;background:transparent;color:var(--mute);font:500 14px Inter,system-ui,sans-serif;cursor:pointer}
.seg button[aria-pressed=true]{background:var(--ink);color:var(--bg)}
.panel{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:22px}
.cards3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin-top:36px}
.cards3 .panel p{margin:4px 0;color:var(--mute);font-size:15px}
.cards3 .panel strong{color:var(--ink);font-weight:600}
.kicker{font:500 13px ui-monospace,SFMono-Regular,Menlo,monospace;color:var(--mute2);letter-spacing:.05em;display:block;margin-bottom:14px}
.note{margin-top:28px;border:1px dashed var(--line2);border-radius:16px;padding:22px;display:grid;grid-template-columns:minmax(0,.7fr) minmax(0,2fr);gap:20px}
.note ul{margin:0;padding-left:18px;color:var(--mute);font-size:15px}
.note li{margin-bottom:6px}
.final{position:relative;overflow:hidden;text-align:left}
.final .wrap{position:relative;z-index:2;display:flex;flex-wrap:wrap;gap:24px;align-items:end;justify-content:space-between}
footer{border-top:1px solid var(--line);font-size:14px;color:var(--mute)}
footer .wrap{display:grid;grid-template-columns:minmax(0,1.4fr) repeat(3,minmax(0,1fr));gap:24px;padding-top:48px;padding-bottom:48px}
footer h4{margin:0 0 10px;font-size:13px;font-weight:600;color:var(--ink)}
footer a{display:block;text-decoration:none;padding:3px 0;overflow-wrap:anywhere}
footer p,.cards3 p{overflow-wrap:anywhere}
footer a:hover{color:var(--ink)}
footer .legal{grid-column:1/-1;border-top:1px solid var(--line);padding-top:20px;display:flex;flex-wrap:wrap;justify-content:space-between;gap:10px}
.nowrap{white-space:nowrap}
.js .rv{opacity:0;transform:translateY(16px);transition:opacity .8s cubic-bezier(.2,.7,.2,1),transform .8s cubic-bezier(.2,.7,.2,1)}
.js .rv.in{opacity:1;transform:none}
@media(max-width:960px){.bento,.cards3{grid-template-columns:minmax(0,1fr) minmax(0,1fr)}.split,.note{grid-template-columns:minmax(0,1fr)}.stats{grid-template-columns:repeat(2,minmax(0,1fr))}.stats div:nth-child(3){border-left:0}.stats div:nth-child(n+3){border-top:1px solid var(--line)}footer .wrap{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:760px){.links{display:none;position:absolute;top:64px;left:0;right:0;flex-direction:column;background:var(--bg);border-bottom:1px solid var(--line);padding:8px max(4vw,16px) 14px}.links.open{display:flex}.menu{display:inline-grid;place-items:center}header.nav .btn{display:none}.row{grid-template-columns:36px minmax(0,1fr) auto;row-gap:2px}.row .d{grid-column:2/4;grid-row:2}.row .go{display:none}}
@media(max-width:600px){.bento,.cards3{grid-template-columns:minmax(0,1fr)}.logos .wrap{justify-content:flex-start}}
@media(prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}html{scroll-behavior:auto}.js .rv{opacity:1;transform:none}}
"""

BASE_JS = r"""
document.documentElement.classList.add('js');
const $=s=>document.querySelector(s);
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
{const menu=$('#menu'),links=$('#links');
 menu.addEventListener('click',()=>{const o=links.classList.toggle('open');menu.setAttribute('aria-expanded',o);menu.setAttribute('aria-label',o?'Close menu':'Open menu');});
 links.addEventListener('click',e=>{if(e.target.closest('a')){links.classList.remove('open');menu.setAttribute('aria-expanded','false');}});}
{const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);}}),{threshold:.1});
 document.querySelectorAll('.rv').forEach(el=>io.observe(el));
 setTimeout(()=>document.querySelectorAll('.rv').forEach(el=>el.classList.add('in')),2500);}
function catalogue(items,cats,icons,target,colors){target=target||"#grid";colors=colors||{};
  let cur=cats[0];const grid=$('#grid'),q=$('#q'),empty=$('#empty');
  $('#chips').innerHTML=cats.map(c=>`<button type="button" aria-pressed="${c===cur}" data-c="${esc(c)}">${esc(c)}</button>`).join('');
  const render=()=>{const t=(q?q.value:'').trim().toLowerCase();
    const list=items.filter(i=>(cur===cats[0]||i[1]===cur)&&(!t||(i[0]+' '+i[1]+' '+i[2]).toLowerCase().includes(t)));
    grid.innerHTML=list.map(i=>`<a class="row" href="${target}" style="--c:${colors[i[1]]||'var(--accent)'}"><span class="ic">${icons[i[3]]||''}</span><b>${esc(i[0])}</b><span class="d">${esc(i[2])}</span><span class="tag">${esc(i[1])}</span><span class="go" aria-hidden="true">&rarr;</span></a>`).join('');
    empty.style.display=list.length?'none':'block';};
  $('#chips').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;cur=b.dataset.c;$('#chips').querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',x===b));render();});
  if(q)q.addEventListener('input',render);
  render();
}
function toggle(group,fn){const bs=[...document.querySelectorAll(group+' button')];
  bs.forEach((b,i)=>b.addEventListener('click',()=>{bs.forEach(x=>x.setAttribute('aria-pressed',x===b));fn(i,b);}));fn(0,bs[0]);}
"""

MENU_ICON = '<svg viewBox="0 0 18 18" aria-hidden="true"><path d="M2 5h14M2 9h14M2 13h14" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg>'
SEARCH_ICON = '<svg viewBox="0 0 16 16" aria-hidden="true"><circle cx="7" cy="7" r="5" fill="none" stroke="currentColor" stroke-width="1.5"/><path d="M11 11l3.5 3.5" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></svg>'

def page(*, title, theme_css, extra_css, proto_html, logo_svg, name, sub_name, links, cta, body, script):
    nav = "".join(f'<li><a href="#{h}">{esc(t)}</a></li>' for t, h in links)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{esc(title)}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>
{theme_css}
{BASE_CSS}
{extra_css}
</style>
</head>
<body>
<div class="proto">{proto_html}</div>
<div class="badge" aria-hidden="true">Prototype</div>
<header class="nav"><div class="wrap">
  <a class="logo" href="#top">{logo_svg}<span>{esc(name)}</span></a>
  <button class="menu" id="menu" aria-expanded="false" aria-controls="links" aria-label="Open menu">{MENU_ICON}</button>
  <ul class="links" id="links">{nav}</ul>
  <a class="btn" href="#{cta[1]}">{esc(cta[0])} <span class="ar" aria-hidden="true">&rarr;</span></a>
</div></header>
{body}
<script>
{{
{BASE_JS}
{script}
}}
</script>
</body>
</html>
"""

import json
from base import page, box, line3, fig, stack, P, esc, SEARCH_ICON

THEME = """
:root{color-scheme:light dark;
--bg:light-dark(#ffffff,#0a110c);--ink:light-dark(#0c1d12,#eef4ef);--mute:light-dark(#46564b,#a5b3a9);--mute2:light-dark(#8b998f,#6f7f74);
--line:light-dark(rgba(12,29,18,.09),rgba(255,255,255,.08));--line2:light-dark(rgba(12,29,18,.17),rgba(255,255,255,.16));
--card:light-dark(#ffffff,#0f1812);--hover:light-dark(rgba(12,29,18,.045),rgba(255,255,255,.05));
--btn:light-dark(#17603a,#e9f5ec);--btnInk:light-dark(#ffffff,#0c1d12);--glow:rgba(23,96,58,.28);--accent:light-dark(#17803f,#6fd39a);
--win:light-dark(#ffffff,#0f1812);--winBar:light-dark(#f6f8f6,#121c15);--protoBg:#0c1d12;--protoInk:#dfe9e2;
--figInk:light-dark(#21412c,#9fd1b2);--c1:light-dark(#a2366f,#f08cc4);--c2:light-dark(#9a5b17,#f2b66a);--c3:light-dark(#1e8a4c,#6fd39a);--c4:light-dark(#0e7c86,#5fd0da);--c5:light-dark(#b37a00,#f5c451);--figFace:light-dark(rgba(23,128,63,.04),rgba(111,211,154,.05))}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
"""

CSS = r"""
.mesh{position:absolute;z-index:0;top:-28%;right:-18%;width:72%;height:150%;transform:skewY(-12deg);transform-origin:100% 0;border-radius:0 0 0 80px;
 background:radial-gradient(40% 50% at 20% 30%,#c9ef7a 0,transparent 70%),radial-gradient(45% 55% at 75% 25%,#f6c04a 0,transparent 70%),radial-gradient(50% 60% at 55% 75%,#1f9a55 0,transparent 70%),radial-gradient(40% 50% at 90% 80%,#b0417c 0,transparent 70%),radial-gradient(50% 50% at 30% 90%,#7fd0c6 0,transparent 70%),#e9f6d8;
 background-size:160% 160%;animation:mesh 16s ease-in-out infinite alternate;opacity:.95;-webkit-mask-image:linear-gradient(90deg,transparent,#000 35%),linear-gradient(0deg,transparent,#000 30%);-webkit-mask-composite:source-in;mask-image:linear-gradient(90deg,transparent,#000 35%),linear-gradient(0deg,transparent,#000 30%);mask-composite:intersect}
:root[data-theme=dark] .mesh{opacity:.55}
@media(prefers-color-scheme:dark){:root:not([data-theme=light]) .mesh{opacity:.55}}
@keyframes mesh{0%{background-position:0% 0%}50%{background-position:100% 30%}100%{background-position:40% 100%}}
.hgrid{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.05fr);gap:clamp(28px,4vw,56px);align-items:center}
.pdp{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);min-height:360px}
.pdp .img{position:relative;background:linear-gradient(160deg,#eef7e6,#dcefd2);border-right:1px solid var(--line)}
:root[data-theme=dark] .pdp .img{background:linear-gradient(160deg,#13241a,#0f1c14)}
@media(prefers-color-scheme:dark){:root:not([data-theme=light]) .pdp .img{background:linear-gradient(160deg,#13241a,#0f1c14)}}
.pdp .img svg{position:absolute;inset:0;width:100%;height:100%}
.pdp .info{padding:22px;display:flex;flex-direction:column;gap:12px}
.crumb{font-size:13px;color:var(--mute2)}
.pdp h4{margin:0;font-size:24px;font-weight:600;letter-spacing:-.03em}
.pdp .desc{font-size:14px;color:var(--mute);margin:0}
.opt{display:flex;gap:6px}.opt span{flex:1;text-align:center;font-size:13px;font-weight:500;padding:8px;border:1px solid var(--line2);border-radius:8px}
.opt span.on{border-color:var(--accent);color:var(--accent);box-shadow:0 0 0 1px var(--accent) inset}
.meta{display:grid;gap:6px;font-size:13px;color:var(--mute)}
.meta div{display:flex;justify-content:space-between;gap:10px;border-top:1px solid var(--line);padding-top:6px}
.meta b{color:var(--ink);font-weight:500;text-align:right}
.fake{margin-top:auto;height:40px;border-radius:999px;background:var(--btn);color:var(--btnInk);display:grid;place-items:center;font-size:14px;font-weight:500}
.float{position:absolute;left:-18px;bottom:-22px;background:var(--card);border:1px solid var(--line2);border-radius:12px;padding:10px 14px;font-size:13px;box-shadow:0 18px 40px -12px rgba(0,0,0,.25);display:flex;gap:10px;align-items:center}
.float i{width:8px;height:8px;border-radius:50%;background:#22c55e;box-shadow:0 0 0 4px rgba(34,197,94,.18)}
.sview{position:relative}
.flow{list-style:none;margin:20px 0 0;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px;counter-reset:f}
.flow li{position:relative;border:1px solid var(--line);border-radius:12px;padding:12px;font-size:14px;font-weight:500}
.flow li i{display:grid;place-items:center;width:24px;height:24px;border-radius:50%;background:var(--accent);color:#fff;font-style:normal;font-size:13px;margin-bottom:8px}
@media(max-width:480px){.flow{grid-template-columns:minmax(0,1fr)}}
.sview h3{font-size:22px}
.sview .lbl{font-size:13px;color:var(--mute2);margin-top:14px}
.final .mesh{top:-60%;right:-10%;width:60%;height:220%}
.stats div:nth-child(1) strong{color:var(--c3)}.stats div:nth-child(2) strong{color:var(--c5)}.stats div:nth-child(3) strong{color:var(--c1)}.stats div:nth-child(4) strong{color:var(--c4)}
.stats{background:linear-gradient(90deg,color-mix(in srgb,var(--c3) 6%,var(--card)),color-mix(in srgb,var(--c5) 6%,var(--card)),color-mix(in srgb,var(--c1) 6%,var(--card)))}
.logos span:nth-child(5n+1){color:var(--c3)}.logos span:nth-child(5n+2){color:var(--c2)}.logos span:nth-child(5n+3){color:var(--c1)}.logos span:nth-child(5n+4){color:var(--c4)}.logos span:nth-child(5n){color:var(--c5)}
.logos span{opacity:.85}
.seasons{background:linear-gradient(135deg,light-dark(#eaf7e1,#0f1f15) 0%,light-dark(#fdf3d7,#1f1a0d) 100%)}
.seasons .panel{box-shadow:0 20px 50px -24px rgba(23,96,58,.35)}
.seg button[aria-pressed=true]{background:var(--btn);color:var(--btnInk)}
.chips button[aria-pressed=true]{background:#17603a;border-color:#17603a;color:#fff}
.story{position:relative;overflow:hidden;background:#0f3d24;color:#eef6ef}
.story .kicker{color:#c9ef7a}.story h2 .m{color:#9cc8aa}.story .rv[style]{color:#cfe3d5!important}
.story .m2{top:-40%;right:-25%;width:70%;height:200%;opacity:.45;mix-blend-mode:screen}
.final{background:linear-gradient(180deg,var(--bg),light-dark(#f3fbe9,#0d1a12))}
.final .m3{top:-80%;right:-5%;width:75%;height:260%}
.flow li i{background:var(--c3)}
.flow li:nth-child(2) i{background:var(--c5)}.flow li:nth-child(3) i{background:var(--c1)}

@media(max-width:960px){.hgrid{grid-template-columns:minmax(0,1fr)}.mesh{width:120%;right:-40%;top:20%;height:110%}}
@media(max-width:600px){.pdp{grid-template-columns:minmax(0,1fr)}.pdp .img{height:190px;border-right:0;border-bottom:1px solid var(--line)}.float{left:8px;bottom:-18px}}
"""

LOGO = '<svg viewBox="0 0 26 26" aria-hidden="true"><rect width="26" height="26" rx="7" fill="#17603a"/><path d="M5 18 L11 10 L15 15 L18 11 L22 18Z" fill="#c9ef7a"/><circle cx="18" cy="7" r="2.4" fill="#f6c04a"/></svg>'

def tree_art():
    # fine line-art nut tree on a grid floor
    g = []
    for i in range(-4, 5):
        g.append(f'<path d="M{160+i*40} 300 L{160+i*12} 210" stroke="currentColor" stroke-opacity=".12"/>')
    g.append('<path d="M0 210 H320" stroke="currentColor" stroke-opacity=".15"/>')
    g.append('<path d="M160 210 C158 180 162 150 160 120" stroke="currentColor" stroke-width="2" fill="none"/>')
    for (x, y, r) in [(160,95,46),(126,118,30),(196,116,32),(150,70,26),(178,76,24)]:
        g.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="currentColor" stroke-opacity=".55"/>')
    for (x, y) in [(140,100),(176,92),(160,120),(196,122),(124,124),(166,66)]:
        g.append(f'<path d="M{x} {y} q6 -9 12 0 q-6 9 -12 0Z" fill="#17803f" fill-opacity=".85"/>')
    return f'<svg viewBox="0 0 320 300" preserveAspectRatio="xMidYMid meet" style="color:var(--figInk)" aria-hidden="true">{"".join(g)}</svg>'

def figs():
    f1 = stack(5, 120, 120, 8, 10, 160, 150) + line3((60,60,48),(60,60,110), 160, 150, cls="acc") + \
        '<circle cx="160" cy="{:.0f}" r="10" class="acc"/>'.format(P(60,60,118,160,150)[1])
    f2 = box(0,0,0,110,80,60,150,140, hidden=True) + box(10,10,60,90,60,4,150,140) + \
        line3((55,40,64),(55,40,130),150,140,cls="acc") + line3((55,40,110),(80,40,125),150,140,cls="acc") + line3((55,40,100),(30,40,118),150,140,cls="acc")
    p1 = P(30,30,0,110,120); p2 = P(30,30,0,210,150)
    f3 = box(0,0,0,60,60,6,110,120) + box(0,0,0,60,60,6,210,150) + \
        f'<path d="M{p1[0]:.0f} {p1[1]-60:.0f} q0 -18 14 -18 q14 0 14 18 q0 12 -14 30 q-14 -18 -14 -30Z" class="acc" transform="translate(-14 0)"/>' + \
        f'<path d="M{p2[0]:.0f} {p2[1]-60:.0f} q0 -18 14 -18 q14 0 14 18 q0 12 -14 30 q-14 -18 -14 -30Z" class="acc" transform="translate(-14 0)"/>' + \
        f'<path d="M{p1[0]:.0f} {p1[1]-20:.0f} Q 200 60 {p2[0]:.0f} {p2[1]-20:.0f}" class="hid"/>'
    return [fig(f1, "FIG 0.1"), fig(f2, "FIG 0.2"), fig(f3, "FIG 0.3")]

ICONS = {
 "fruit":'<circle cx="9" cy="10" r="5.5"/><path d="M9 4.5c.5-2 2-3 3.5-3"/>',
 "bush":'<circle cx="6" cy="11" r="3.5"/><circle cx="11.5" cy="9.5" r="4"/><path d="M3 16h12"/>',
 "vine":'<path d="M2 14C6 4 12 14 16 4"/><circle cx="8" cy="10.5" r="1.6"/><circle cx="10" cy="12.5" r="1.6"/>',
 "cane":'<path d="M5 16 7 2M9 16V2M13 16 11 2"/>',
 "leaf":'<path d="M9 16C3 12 3 5 9 2c6 3 6 10 0 14Z"/><path d="M9 15V4"/>',
 "nut":'<ellipse cx="9" cy="10" rx="5" ry="6"/><path d="M4 8c3-3 7-3 10 0"/>',
 "conifer":'<path d="M9 2 14 10h-3l4 5H3l4-5H4Z"/>',
 "tree":'<circle cx="9" cy="7" r="5"/><path d="M9 12v4"/>',
 "bamboo":'<path d="M5 16V2M9 16V2M13 16V2M5 7h0M4 8h2M8 6h2M12 10h2"/>',
 "graft":'<path d="M8 16V8l6-6"/><path d="M6 9h6"/>',
 "seed":'<ellipse cx="7" cy="10" rx="2.5" ry="4" transform="rotate(-20 7 10)"/><ellipse cx="12" cy="8" rx="2.5" ry="4" transform="rotate(15 12 8)"/>',
 "book":'<rect x="3" y="3" width="12" height="12" rx="1.5"/><path d="M6 3v12"/>',
 "jar":'<rect x="4" y="5" width="10" height="11" rx="2"/><path d="M5 2h8v3H5Z"/>',
}
ICONS = {k: f'<svg viewBox="0 0 18 18" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round" >{v}</svg>' for k, v in ICONS.items()}

ITEMS = [
 ["Fruit trees","Fruiting plants","Disease-resistant fruit trees for home orchards.","fruit"],
 ["Fruiting bushes","Fruiting plants","Berry bushes for hedges, borders and snacking.","bush"],
 ["Vines","Fruiting plants","Climbing fruit for fences, arbors and trellises.","vine"],
 ["Cane fruits","Fruiting plants","Fruiting canes for summer picking.","cane"],
 ["Ground covers","Fruiting plants","Low, spreading fruiting plants.","leaf"],
 ["Nitrogen-fixing plants","Fruiting plants","Companion plants that feed the soil.","leaf"],
 ["Chestnut","Nut trees","Hardy nut trees for the Northwest.","nut"],
 ["Hazelnut","Nut trees","A Northwest classic, from hedgerow to orchard.","nut"],
 ["Heartnut","Nut trees","Walnut relative with heart-shaped nuts.","nut"],
 ["Northern pecan","Nut trees","Pecans for cooler climates.","nut"],
 ["English and black walnut","Nut trees","Long-lived walnuts for nuts and shade.","nut"],
 ["Almond and oak","Nut trees","Almond trees, plus oaks.","nut"],
 ["Dawn redwood","Ornamentals","Deciduous conifer for big spaces.","conifer"],
 ["Bald cypress","Ornamentals","Feathery foliage, rusty fall colour.","conifer"],
 ["Dogwood and maple","Ornamentals","Flowering and fall-colour favourites.","tree"],
 ["Bamboo and tea plants","Ornamentals","Screens, and tea for your own cup.","bamboo"],
 ["Native shrubs","Northwest natives","Regional shrubs for wildlife and hedges.","bush"],
 ["Native groundcovers","Northwest natives","Low cover suited to the region.","leaf"],
 ["Native trees","Northwest natives","Deciduous and conifer trees.","conifer"],
 ["Scionwood and rootstock","Grow your own","Supplies for grafting your own trees.","graft"],
 ["Tree seeds","Grow your own","Start trees from seed.","seed"],
 ["Books and videos","Grow your own","Growing guides from the farm.","book"],
 ["Fruit wines, jams, nutcrackers","Grow your own","From the farm's own harvest.","jar"],
]
CATS = ["All","Fruiting plants","Nut trees","Ornamentals","Northwest natives","Grow your own"]

f1, f2, f3 = figs()
BODY = f"""
<section class="hero" id="top">
  <div class="mesh" aria-hidden="true"></div>
  <div class="wrap hgrid">
    <div class="rv">
      <a class="pill" href="#story"><b>Since 1980</b> Family-run in Onalaska, Washington <span aria-hidden="true">&rarr;</span></a>
      <h1 style="margin-top:22px">Unusual fruit and nut trees. <span class="m">Grown in the Cascade foothills.</span></h1>
      <p class="sub">Disease-resistant fruit, nut trees, vines and Northwest natives from a working family orchard. Bare-root in the dormant season, potted in summer, or pick up at the farm.</p>
      <div class="cta"><a class="btn" href="#shop">Browse the catalogue <span class="ar" aria-hidden="true">&rarr;</span></a><a class="btn sec" href="#seasons">When we ship</a></div>
    </div>
    <div class="shot rv" style="margin-top:0">
      <div class="window">
        <div class="bar"><span class="dots"><i></i><i></i><i></i></span><span class="url">burntridgenursery.com/nut-trees/heartnut</span></div>
        <div class="pdp">
          <div class="img">{tree_art()}</div>
          <div class="info">
            <span class="crumb">Shop / Nut trees</span>
            <h4>Heartnut</h4>
            <p class="desc">Walnut relative with heart-shaped nuts.</p>
            <div class="opt"><span class="on">Bare-root</span><span>Potted</span></div>
            <div class="meta"><div><span>Ships</span><b>Dormant season</b></div><div><span>Pickup</span><b>Farm or Olympia market</b></div></div>
            <div class="fake">Add to cart</div>
          </div>
        </div>
      </div>
      <div class="float"><i></i>Bare-root orders ship in the dormant season</div>
    </div>
  </div>
</section>
<p class="wrap samp" style="text-align:right">Sample store screen.</p>

<section class="logos" aria-label="Plants we grow"><div class="wrap">
  <span>Chestnut</span><span>Hazelnut</span><span>Heartnut</span><span>Northern pecan</span><span>Black walnut</span><span>Dawn redwood</span><span>Scionwood</span>
</div></section>

<section class="band"><div class="wrap">
  <div class="rv"><h2>A working orchard, <span class="m">not just a shop.</span></h2></div>
  <div class="bento">
    <div class="cell tint rv" style="--c:var(--c3)">{f1}<h3>Grown on our farm</h3><p>About 20 acres in the Cascade foothills, with a view of Mount St. Helens.</p></div>
    <div class="cell tint rv" style="--c:var(--c5)">{f2}<h3>Shipped when it's ready</h3><p>Bare-root plants in the dormant season. Potted plants in summer.</p></div>
    <div class="cell tint rv" style="--c:var(--c1)">{f3}<h3>Or pick it up</h3><p>Collect pre-ordered plants at the farm or the Olympia Farmers Market.</p></div>
  </div>
  <div class="stats rv"><div><strong>1980</strong><span>Family-run since</span></div><div><strong>20 acres</strong><span>Orchard and nursery</span></div><div><strong>5</strong><span>Plant departments</span></div><div><strong>2</strong><span>Shipping seasons</span></div></div>
</div></section>

<section class="band" id="shop" style="padding-top:0"><div class="wrap">
  <div class="head rv"><div><h2>Find your next tree.</h2><p>Every department in one place. Each plant page would show ripening time, pollination partners, hardiness and mature size.</p></div></div>
  <div class="tools rv"><div class="chips" id="chips" role="group" aria-label="Filter by department"></div>
    <label class="search">{SEARCH_ICON}<input id="q" type="search" placeholder="Search walnut, maple, scionwood" aria-label="Search plants" autocomplete="off"></label></div>
  <div class="list" id="grid" data-grid></div>
  <p class="empty" id="empty">Nothing matches that. Try "nut" or "native".</p>
</div></section>

<section class="band seasons" id="seasons"><div class="wrap split">
  <div class="rv">
    <span class="kicker">SHIPPING</span>
    <h2>Plant at the right time. <span class="m">We ship when trees are ready.</span></h2>
    <div class="seg" data-toggle role="group" aria-label="Shipping option"><button type="button" aria-pressed="true">Bare-root</button><button type="button" aria-pressed="false">Potted</button><button type="button" aria-pressed="false">Pick up</button></div>
  </div>
  <div class="panel sview rv" id="sview" data-toggle-target aria-live="polite"></div>
</div></section>

<section class="band story" id="story"><div class="mesh m2" aria-hidden="true"></div><div class="wrap split" style="position:relative;z-index:2">
  <div class="rv"><span class="kicker">OUR FARM</span><h2>Advice that comes <span class="m">from real harvests.</span></h2></div>
  <div class="rv" style="color:var(--mute);font-size:17px">
    <p>Burnt Ridge sits on about 20 acres in the foothills of the Cascades, with a view of Mount St. Helens. The family grows the same fruit and nut crops it sells.</p>
    <p>Crops in summer and fall, mail-order trees in winter and spring: the two seasons feed each other.</p>
  </div>
</div></section>

<section class="band" id="visit"><div class="wrap">
  <h2 class="rv">Talk to the farm.</h2>
  <div class="cards3">
    <div class="panel rv"><span class="kicker">CALL OR EMAIL</span><p><strong class="nowrap">360.985.2873</strong></p><p>mail@burntridgenursery.com</p><p>Fax <span class="nowrap">360.985.0882</span></p></div>
    <div class="panel rv"><span class="kicker">FARM</span><p><strong>432 Burnt Ridge Road</strong></p><p>Onalaska, WA 98570</p></div>
    <div class="panel rv"><span class="kicker">MARKET PICKUP</span><p><strong>Olympia Farmers Market</strong></p><p>Collect pre-ordered plants and skip shipping.</p></div>
  </div>
  <div class="note rv">
    <h3>What this concept changes</h3>
    <ul>
      <li>Built for phones first. The current site uses an early-2000s table layout with no mobile setting, so it does not resize on small screens.</li>
      <li>Instant search and department filters, in place of a long side menu of links.</li>
      <li>Shipping seasons explained up front, so buyers know when plants arrive.</li>
      <li>Same products, cart and accounts on a fast, modern store, with proper image descriptions for accessibility and search.</li>
    </ul>
  </div>
</div></section>

<section class="band final"><div class="mesh m3" aria-hidden="true"></div><div class="wrap">
  <h2 class="rv" style="max-width:16ch">Ready for planting season? <span class="m">Start with the catalogue.</span></h2>
  <div class="cta rv" style="display:flex;gap:10px;flex-wrap:wrap"><a class="btn" href="#shop">Browse plants <span class="ar" aria-hidden="true">&rarr;</span></a><a class="btn sec" href="#visit">Contact the farm</a></div>
</div></section>

<footer><div class="wrap">
  <div><a class="logo" href="#top" style="margin-bottom:10px">{LOGO}<span>Burnt Ridge</span></a><p style="max-width:30ch">Nursery &amp; Orchards. Family-run in Onalaska, Washington since 1980.</p></div>
  <div><h4>Shop</h4><a href="#shop">Fruiting plants</a><a href="#shop">Nut trees</a><a href="#shop">Ornamentals</a><a href="#shop">Northwest natives</a></div>
  <div><h4>Farm</h4><a href="#story">Our farm</a><a href="#seasons">Shipping seasons</a><a href="#visit">Visit</a></div>
  <div><h4>Contact</h4><a href="#visit">360.985.2873</a><a href="#visit">mail@burntridgenursery.com</a></div>
  <div class="legal"><span>Prototype by Sandeep Ravindran. Not affiliated with Burnt Ridge Orchards, Inc.</span><span>Concept, not live</span></div>
</div></footer>
"""

SCRIPT = f"""
catalogue({json.dumps(ITEMS)},{json.dumps(CATS)},{json.dumps(ICONS)},"#shop");
const S=[
 {{t:'Bare-root plants',d:'Shipped in the dormant season. Light to ship, quick to plant.',st:['Order online','Ships in the dormant season','Plant on arrival'],l:'Dormant season'}},
 {{t:'Potted plants',d:'Shipped in summer, in their pots and soil, at a higher shipping cost.',st:['Order online','Ships in summer','Plant on arrival'],l:'Summer'}},
 {{t:'Pick up instead',d:'Collect your order at the farm in Onalaska, or at the Olympia Farmers Market.',st:['Order online','Ready at the farm or market','Collect and plant'],l:'No shipping'}}
];
toggle('[data-toggle]',i=>{{const s=S[i];$('#sview').innerHTML=`<span class="kicker">${{esc(s.l.toUpperCase())}}</span><h3>${{esc(s.t)}}</h3><p style="color:var(--mute);margin:6px 0 0">${{esc(s.d)}}</p><ol class="flow">${{s.st.map((x,j)=>`<li><i>${{j+1}}</i>${{esc(x)}}</li>`).join('')}}</ol>`;}});
"""

PROTO = '<b>Prototype concept.</b> Not the official Burnt Ridge Nursery website. Unofficial redesign by Sandeep Ravindran, independent IT consultant, built from public information on burntridgenursery.com. Demo only.'

def build():
    return page(title="Burnt Ridge Concept", theme_css=THEME, extra_css=CSS, proto_html=PROTO, logo_svg=LOGO,
                name="Burnt Ridge", sub_name="", links=[("Shop","shop"),("Shipping","seasons"),("Our farm","story"),("Visit","visit")],
                cta=("Shop plants","shop"), body=BODY, script=SCRIPT)

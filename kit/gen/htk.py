import json
from base import page, SEARCH_ICON

U = "https://images.unsplash.com/"
PH = {
    "mov": U + "photo-1646724810360-abfa1bb76d6d?w=1400&q=72&auto=format&fit=crop",
    "parts": U + "photo-1455651512878-0ddbb4c4d0a5?w=1200&q=70&auto=format&fit=crop",
    "skel": U + "photo-1434704504321-71a8bc15a685?w=1400&q=72&auto=format&fit=crop",
    "dark": U + "photo-1540967247317-16b0c1d1de63?w=1200&q=72&auto=format&fit=crop",
    "pocket": "https://images.pexels.com/photos/859895/pexels-photo-859895.jpeg?auto=compress&w=1200",
}

THEME = """
:root{color-scheme:dark;--bg:#0b0a08;--ink:#f5f1e6;--mute:#a19a8b;--mute2:#8f887a;--line:rgba(245,241,230,.08);--line2:rgba(245,241,230,.16);
--card:#12100d;--hover:rgba(245,241,230,.05);--btn:#f5f1e6;--btnInk:#0b0a08;--accent:#d9a74a;
--win:#12100d;--winBar:#16130f;--protoBg:#000;--protoInk:#bdb6a6;--figInk:#8a8273;--figFace:rgba(255,255,255,.015);
--c1:#d9a74a;--c2:#e0455f;--c3:#6b93ff;--c4:#eadea6;--c5:#5fc9a8}
"""

CSS = r"""
body{background:var(--bg)}
.gt{background:linear-gradient(90deg,#f5f1e6 10%,#eadea6 45%,#d9a74a 90%);-webkit-background-clip:text;background-clip:text;color:transparent}
.btn:not(.sec){background:linear-gradient(135deg,#f7e7b8,#d9a74a);border-color:#e9c77d;color:#1a1206}
.pill{display:inline-flex;align-items:center;gap:8px;border:1px solid rgba(217,167,74,.35);background:rgba(217,167,74,.08);color:#eadea6;border-radius:999px;padding:6px 12px;font-size:13px;margin-bottom:22px}
.pill i{width:6px;height:6px;border-radius:50%;background:var(--c2);box-shadow:0 0 10px var(--c2)}
/* hero: pinned exploded movement */
.hero3d{position:relative;height:250vh}
.pin{position:sticky;top:64px;height:calc(100vh - 64px);min-height:560px;overflow:hidden}
.pin .glow{position:absolute;inset:0;pointer-events:none;background:radial-gradient(40% 50% at 72% 50%,rgba(217,167,74,.20),transparent 70%),radial-gradient(25% 30% at 85% 75%,rgba(224,69,95,.12),transparent 70%),radial-gradient(30% 35% at 60% 20%,rgba(107,147,255,.12),transparent 70%)}
.pin .wrap{position:relative;z-index:2;height:100%;display:grid;grid-template-columns:minmax(0,.95fr) minmax(0,1.15fr);gap:24px;align-items:center}
.htxt h1{font-size:clamp(38px,3.9vw,56px);max-width:16ch}
.htxt .sub{color:var(--mute);font-size:17px;max-width:44ch;margin-top:18px}
.htxt .cta{display:flex;flex-wrap:wrap;gap:10px;margin-top:26px}
.mv{position:relative;height:100%;min-height:360px}
.mv canvas{position:absolute;inset:0;width:100%!important;height:100%!important;display:block}
.mv.nogl{background:url(__MOV__) center/cover;border-radius:20px;margin:40px 0;height:auto;aspect-ratio:1/1}
.lbl{position:absolute;left:0;top:0;display:flex;align-items:center;gap:8px;font-size:13px;color:var(--ink);white-space:nowrap;pointer-events:none;opacity:0;will-change:transform,opacity;background:rgba(11,10,8,.72);border:1px solid var(--line2);border-radius:999px;padding:4px 10px 4px 8px;backdrop-filter:blur(6px)}
.lbl i{width:7px;height:7px;border-radius:50%;background:var(--lc,var(--c1));box-shadow:0 0 8px var(--lc,var(--c1))}
.parts{list-style:none;margin:28px 0 0;padding:0;display:grid;max-width:340px}
.parts li{display:flex;gap:14px;align-items:center;font-size:14px;color:var(--mute2);padding:7px 0;border-top:1px solid var(--line);transition:color .35s cubic-bezier(.2,.8,.2,1)}
.parts li span{font:500 13px ui-monospace,Menlo,monospace;color:var(--mute2);transition:color .35s}
.parts li.on{color:var(--ink)}.parts li.on span{color:var(--lc)}
.hint{position:absolute;right:max(4vw,16px);bottom:22px;z-index:3;font:500 13px ui-monospace,Menlo,monospace;color:var(--mute);display:flex;align-items:center;gap:10px}
.hint b{display:block;width:90px;height:2px;background:var(--line2);border-radius:2px;overflow:hidden;position:relative}
.hint b::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,var(--c1),var(--c2));transform-origin:left;transform:scaleX(var(--p,0))}
/* mockup */
.app{display:grid;grid-template-columns:200px minmax(0,1fr) minmax(0,.95fr);min-height:300px;font-size:13px}
.side{border-right:1px solid var(--line);padding:12px 8px;display:flex;flex-direction:column;gap:2px}
.side .ws{display:flex;align-items:center;gap:8px;padding:6px 8px 12px;font-weight:600;font-size:13px}
.side .ws i{width:18px;height:18px;border-radius:50%;border:2px solid var(--c1);box-shadow:inset 0 0 0 3px var(--card),inset 0 0 0 5px var(--c2)}
.side span{display:flex;justify-content:space-between;padding:6px 10px;border-radius:6px;color:var(--mute)}
.side span.on{background:var(--hover);color:var(--ink)}
.side small{font-size:13px;color:var(--mute2)}
.mid{border-right:1px solid var(--line)}
.mid .h{display:flex;justify-content:space-between;align-items:center;padding:10px 14px;border-bottom:1px solid var(--line);color:var(--mute)}
.mid .r{display:grid;grid-template-columns:16px minmax(0,1fr) auto;gap:10px;align-items:center;padding:9px 14px;border-bottom:1px solid var(--line)}
.mid .r.on{background:rgba(217,167,74,.10)}
.mid .r i{width:12px;height:12px;border-radius:50%;border:1.5px solid var(--mute)}
.mid .r i.f{border-color:var(--c1);background:radial-gradient(circle,var(--c1) 35%,transparent 40%)}
.mid .r em{font-style:normal;color:var(--mute2)}
.det{padding:18px 20px;display:flex;flex-direction:column;gap:14px}
.det h3{margin:0;font-size:18px;font-weight:600;letter-spacing:-.02em}
.props{display:grid;grid-template-columns:90px minmax(0,1fr);gap:8px 12px;color:var(--mute)}
.props b{color:var(--ink);font-weight:500}
.tl{display:grid;gap:8px;border-top:1px solid var(--line);padding-top:12px}
.tl span{display:flex;gap:10px;align-items:center;color:var(--mute)}
.tl span i{width:8px;height:8px;border-radius:50%;border:1.5px solid var(--mute2)}
.tl span.d{color:var(--ink)}.tl span.d i{background:var(--c5);border-color:var(--c5)}
.tl span.n i{border-color:var(--c1);box-shadow:0 0 8px var(--c1)}
.shotwrap{position:relative;-webkit-mask-image:linear-gradient(#000 72%,transparent);mask-image:linear-gradient(#000 72%,transparent)}
/* photo bento */
.ph{position:relative;aspect-ratio:16/11;border-radius:10px;overflow:hidden;margin:-8px -8px 14px;background:#1a1712}
.ph img{width:100%;height:100%;object-fit:cover;display:block;transition:transform 1.2s cubic-bezier(.2,.8,.2,1)}
.cell:hover .ph img{transform:scale(1.04)}
.ph .fignum{position:absolute;left:10px;top:10px;background:rgba(11,10,8,.94);border-radius:6px;padding:2px 8px;font:500 13px ui-monospace,Menlo,monospace;color:var(--c)}
.stats{background:linear-gradient(90deg,rgba(217,167,74,.08),rgba(224,69,95,.05),rgba(107,147,255,.06),rgba(234,222,166,.06))}
.stats strong{background:linear-gradient(180deg,#fff,var(--sc));-webkit-background-clip:text;background-clip:text;color:transparent}
.stats div:nth-child(1){--sc:var(--c1)}.stats div:nth-child(2){--sc:var(--c2)}.stats div:nth-child(3){--sc:var(--c3)}.stats div:nth-child(4){--sc:var(--c4)}
/* brass band */
.brass{position:relative;overflow:hidden;background:radial-gradient(50% 70% at 85% 30%,rgba(224,69,95,.18),transparent 70%),radial-gradient(60% 80% at 10% 90%,rgba(107,147,255,.12),transparent 70%),linear-gradient(135deg,#231807,#5b3e12 55%,#2a1c08)}
.brass h2,.brass p{color:#fbf3dc}.brass .m{color:#e7cf96}
.brass .kicker{color:#e7cf96}
.pic{border-radius:18px;overflow:hidden;border:1px solid rgba(234,222,166,.25);aspect-ratio:4/3;box-shadow:0 30px 80px -30px rgba(0,0,0,.7)}
.pic img{width:100%;height:100%;object-fit:cover;display:block}
.made{display:flex;flex-wrap:wrap;gap:6px;margin:22px 0 26px}
.made span{border:1px solid rgba(234,222,166,.35);border-radius:999px;padding:5px 12px;font-size:14px;color:#fbf3dc;background:rgba(0,0,0,.15)}
.brass .btn.sec{color:#fbf3dc;border-color:rgba(234,222,166,.4)}
/* approach toggle */
.seg{flex-wrap:wrap;border-radius:14px}
.seg button{border-radius:10px;min-height:44px}
.seg button[aria-pressed=true]{background:linear-gradient(135deg,#f7e7b8,#d9a74a);color:#1a1206}
.appr{background:radial-gradient(60% 70% at 90% 10%,color-mix(in srgb,var(--ac) 22%,transparent),transparent 70%),var(--card);border:1px solid color-mix(in srgb,var(--ac) 35%,var(--line));border-radius:20px;padding:clamp(22px,3vw,36px);min-height:260px;display:flex;flex-direction:column;justify-content:space-between;gap:18px;transition:background .5s,border-color .5s}
.appr h3{font-size:clamp(22px,2.2vw,28px);margin:0;letter-spacing:-.02em}
.appr p{color:var(--mute);margin:0;font-size:16px;max-width:52ch}
.appr .k{font:500 13px ui-monospace,Menlo,monospace;color:var(--ac)}
.chips button[aria-pressed=true]{background:var(--c1);border-color:var(--c1);color:#1a1206}
.cards3 .panel{position:relative;overflow:hidden}
.cards3 .panel::before{content:"";position:absolute;left:0;right:0;top:0;height:2px;background:linear-gradient(90deg,var(--c1),var(--c2))}
.cards3 .panel:nth-child(2)::before{background:linear-gradient(90deg,var(--c2),var(--c3))}.cards3 .panel:nth-child(3)::before{background:linear-gradient(90deg,var(--c3),var(--c4))}
.final{background:radial-gradient(40% 60% at 80% 40%,rgba(217,167,74,.18),transparent 70%)}
.final .wrap{border:1px solid rgba(217,167,74,.3);border-radius:24px;padding-top:48px;padding-bottom:48px;background:linear-gradient(135deg,rgba(217,167,74,.12),rgba(224,69,95,.06) 50%,rgba(107,147,255,.08))}
.credit{font-size:13px;color:var(--mute2)}
:focus-visible{outline:2px solid var(--c1)!important;outline-offset:2px}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
.split{grid-template-columns:repeat(12,minmax(0,1fr));column-gap:24px;align-items:start}
.split>:first-child{grid-column:1/7}.split>:last-child{grid-column:7/13}
.stats span{color:#cfc8b8}
.chipx{display:inline-flex;align-items:center;border:1px solid var(--line2);border-radius:999px;padding:5px 12px;font-size:14px;color:var(--mute)}
@media(max-width:960px){.split>:first-child,.split>:last-child{grid-column:auto}.app{grid-template-columns:minmax(0,1fr) minmax(0,1fr)}.side{display:none}}
@media(max-width:900px){
 .hero3d{height:220vh}
 .pin .wrap{grid-template-columns:minmax(0,1fr);grid-template-rows:auto minmax(0,1fr);align-content:stretch;gap:0;padding-top:24px}
 .htxt h1{font-size:clamp(34px,8.6vw,48px)}
 .htxt .sub{font-size:16px;margin-top:12px}
 .htxt .cta{margin-top:18px}
 .parts,.lbl{display:none}
 .mv{min-height:0}
 .hint{display:none}
}
@media(max-width:600px){footer .wrap>div:first-child{grid-column:1/-1}footer .wrap>div>a{display:flex;align-items:center;min-height:44px}.app{grid-template-columns:minmax(0,1fr)}.det{display:none}.pill{font-size:13px}}
@media(max-height:700px) and (max-width:900px){.htxt .sub{display:none}}
@media(prefers-reduced-motion:reduce){.hero3d{height:auto}.pin{position:relative;top:0;height:auto;min-height:0}.pin .wrap{padding-top:48px;padding-bottom:48px}.mv{aspect-ratio:1/1;height:auto}.hint{display:none}.ph img{transition:none}}
"""

LOGO = ('<svg viewBox="0 0 26 26" aria-hidden="true"><defs><linearGradient id="lg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f7e7b8"/><stop offset="1" stop-color="#b9842f"/></linearGradient></defs>'
        '<circle cx="13" cy="13" r="10.5" fill="none" stroke="url(#lg)" stroke-width="2.6"/><path d="M13 3.5v19M4.8 17.7 21.2 8.3" stroke="url(#lg)" stroke-width="1.6"/><circle cx="13" cy="13" r="2.6" fill="#e0455f"/></svg>')

ICONS = {
 "chrono": '<circle cx="9" cy="10" r="6"/><path d="M9 10V6.5M9 2.5v1.5M7.5 2.5h3"/>',
 "deck": '<rect x="3" y="3" width="12" height="12" rx="3"/><circle cx="9" cy="9" r="3.5"/><path d="M9 9l1.6-1.6"/>',
 "plane": '<path d="M2 10.5 16 6l-3 9-3.2-3.4L6 15l.6-4z"/>',
 "rail": '<circle cx="9" cy="10" r="5.5"/><path d="M9 4.5V2.5M7.5 2.5h3M9 10l2-2"/>',
 "carriage": '<rect x="4" y="4" width="10" height="11" rx="1.5"/><path d="M6 4V2.5h6V4"/><circle cx="9" cy="10" r="2.5"/>',
 "wrist": '<rect x="6" y="1.5" width="6" height="4" rx="1"/><rect x="6" y="12.5" width="6" height="4" rx="1"/><circle cx="9" cy="9" r="4"/>',
 "case": '<circle cx="9" cy="9" r="6"/><circle cx="9" cy="9" r="4"/><path d="M15 9h1.5"/>',
 "gear": '<circle cx="9" cy="9" r="3"/><path d="M9 1.5v2.5M9 14v2.5M1.5 9H4M14 9h2.5M3.7 3.7l1.8 1.8M12.5 12.5l1.8 1.8M3.7 14.3l1.8-1.8M12.5 5.5l1.8-1.8"/>',
 "staff": '<path d="M9 1.5v15M6 5h6M6.5 9h5M7 13h4"/>',
 "pallet": '<path d="M3 6h12M5 6l-1 6M13 6l1 6"/><circle cx="9" cy="6" r="1.5"/>',
 "barrel": '<rect x="3" y="5" width="12" height="8" rx="4"/><path d="M9 5v8"/>',
 "tools": '<path d="M4 14 11 7M11 7l2-4 2 2-4 2M3 3l5 5"/>',
 "plat": '<circle cx="9" cy="9" r="6.5"/><circle cx="9" cy="9" r="2"/><path d="M9 2.5v4.5M9 11v4.5"/>',
}
ICONS = {k: f'<svg viewBox="0 0 18 18" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round">{v}</svg>' for k, v in ICONS.items()}

ITEMS = [
 ["Marine chronometers", "Marine", "Servicing and full restoration, including 19th-century pieces.", "chrono"],
 ["Hamilton M21 and M22", "Marine", "M21 chronometer and M22 deck watch restoration.", "chrono"],
 ["Deck watches", "Marine", "Precision servicing for deck watches.", "deck"],
 ["Aircraft clocks", "Aviation", "All mechanical aircraft clocks, from Jaeger LeCoultre to Waltham.", "plane"],
 ["Warbird clocks for sale", "Aviation", "Refurbished WWII clocks from US, British and German aircraft.", "plane"],
 ["American railroad watches", "Pocket", "Precision servicing for railroad grade watches.", "rail"],
 ["Pocket chronometers", "Pocket", "Service and restoration of pocket chronometers.", "rail"],
 ["Chronographs", "Pocket", "Vintage chronographs, pocket and wrist.", "rail"],
 ["French carriage clocks", "Clocks", "Portable clock servicing.", "carriage"],
 ["Chelsea clocks", "Clocks", "Ship's and Chelsea clock service.", "carriage"],
 ["Vintage wrist watches", "Wrist", "Manual and automatic, serviced to original standard.", "wrist"],
 ["Current production watches", "Wrist", "Time-only automatics and chronographs with day/date.", "wrist"],
 ["Cases, crystals, leak tests", "Wrist", "Opening modern cases, new crystals, leak testing.", "case"],
 ["Cut gears and pinions", "Parts", "Made in-house when no longer produced.", "gear"],
 ["Balance staffs", "Parts", "Turned to original dimensions and finish.", "staff"],
 ["Detents and dead-beat pallets", "Parts", "Chronometer and clock escapement parts.", "pallet"],
 ["Barrels, arbors, winding wheels", "Parts", "Going barrels, barrel arbors and winding wheels.", "barrel"],
 ["Rebuilt platforms", "Parts", "Platform escapements rebuilt.", "plat"],
 ["Professional products", "Supplies", "Products for watchmakers doing restoration work.", "tools"],
 ["Equipment for sale", "Supplies", "Shop equipment offered for sale.", "tools"],
]
CATS = ["All", "Marine", "Aviation", "Pocket", "Clocks", "Wrist", "Parts", "Supplies"]
COLORS = {"Marine": "#6b93ff", "Aviation": "#5fc9a8", "Pocket": "#eadea6", "Clocks": "#c79bff", "Wrist": "#e0455f", "Parts": "#d9a74a", "Supplies": "#a19a8b"}

LAYERS = [  # top to bottom, as listed beside the movement
 ("Bridges &amp; jewels", "#e0455f"),
 ("Balance &amp; hairspring", "#6b93ff"),
 ("Escapement", "#5fc9a8"),
 ("Wheel train", "#d9a74a"),
 ("Going barrel", "#eadea6"),
 ("Mainplate", "#a19a8b"),
]

def img(key, alt, w=1200, h=825, extra=""):
    return f'<img src="{PH[key]}" alt="{alt}" width="{w}" height="{h}" loading="lazy" decoding="async"{extra}>'

parts_li = "".join(f'<li style="--lc:{c}"><span>0{i+1}</span>{n}</li>' for i, (n, c) in enumerate(LAYERS))
labels = "".join(f'<div class="lbl" style="--lc:{c}" aria-hidden="true"><i></i>{n}</div>' for n, c in LAYERS)

BODY = """
<section class="hero3d" id="top" aria-label="Introduction">
 <div class="pin">
  <div class="glow" aria-hidden="true"></div>
  <div class="wrap">
   <div class="htxt rv">
    <span class="pill"><i></i>Omega Recognized Service Provider &middot; WOSTEP certified</span>
    <h1><span class="gt">Fine timepieces, restored by hand.</span> <span class="m">Missing parts, made here.</span></h1>
    <p class="sub">Marine chronometers, deck watches, aircraft clocks, railroad watches and modern wrist watches. Serving collectors and professionals since 1981.</p>
    <div class="cta"><a class="btn" href="#contact">Ask about a restoration <span class="ar" aria-hidden="true">&rarr;</span></a><a class="btn sec" href="#services">What we service</a></div>
    <ul class="parts" id="parts">__PARTS__</ul>
   </div>
   <div class="mv" id="mv" role="img" aria-label="A watch movement that separates into its parts as you scroll: bridges, balance, escapement, wheel train, barrel and mainplate.">__LABELS__</div>
  </div>
  <div class="hint" aria-hidden="true">Scroll to take it apart <b id="hb"></b></div>
 </div>
</section>

<section class="logos" aria-label="Makers serviced"><div class="wrap">
 <span>Omega</span><span>Hamilton</span><span>Breguet</span><span>Jaeger LeCoultre</span><span>Longines</span><span>Elgin</span><span>Waltham</span><span>Junghans</span><span>Kienzle</span>
</div></section>

<section class="band"><div class="wrap">
 <h2 class="rv">Restoration, parts and modern service <span class="m">on one bench.</span></h2>
 <div class="bento">
  <div class="cell tint rv" style="--c:var(--c3)"><div class="ph">__IMG1__<span class="fignum">FIG 0.1</span></div><h3>Restoration</h3><p>Marine chronometers, deck watches, aircraft clocks and railroad watches, taken down to the last screw.</p></div>
  <div class="cell tint rv" style="--c:var(--c1)"><div class="ph">__IMG2__<span class="fignum">FIG 0.2</span></div><h3>Parts that no longer exist</h3><p>Staffs, detents, pallets, pinions and wheels, cut and turned here when no one else makes them.</p></div>
  <div class="cell tint rv" style="--c:var(--c2)"><div class="ph">__IMG3__<span class="fignum">FIG 0.3</span></div><h3>Modern service</h3><p>Current production watches, Co-Axial included. Cases opened, crystals replaced, leak tested.</p></div>
 </div>
 <div class="stats rv"><div><strong>1981</strong><span>Serving collectors since</span></div><div><strong>WOSTEP</strong><span>Trained in Neuch&acirc;tel, 2010</span></div><div><strong>Omega</strong><span>Recognized Service Provider</span></div><div><strong>AWI</strong><span>National chronometer instructor</span></div></div>
</div></section>

<section class="band" id="request" style="padding-top:0"><div class="wrap">
 <div class="head rv"><div><h2>Track every job <span class="m">from bench to box.</span></h2><p>A request page that shows what was found, what is being made and what happens next.</p></div></div>
 <div class="shotwrap rv">
  <div class="window">
   <div class="bar"><span class="dots"><i></i><i></i><i></i></span><span class="url">historictimekeepers.com/request</span></div>
   <div class="app">
    <div class="side"><div class="ws"><i></i>Historic Timekeepers</div>
     <span class="on">Restoration <small>3</small></span><span>Parts made <small>2</small></span><span>Warbird clocks</span><span>Supplies</span><span>Photo series</span><span>Notes</span></div>
    <div class="mid"><div class="h"><span>Your timepieces</span><span>3 items</span></div>
     <div class="r on"><i class="f"></i><span>Marine chronometer</span><em>Restoration</em></div>
     <div class="r"><i></i><span>Aircraft clock</span><em>Service</em></div>
     <div class="r"><i></i><span>Railroad pocket watch</span><em>Service</em></div>
    </div>
    <div class="det"><h3>Marine chronometer</h3>
     <div class="props"><span>Type</span><b>Restoration</b><span>Part</span><b>Detent, made in-house</b><span>Photos</span><b>Shared after each stage</b></div>
     <div class="tl"><span class="d"><i></i>Received and assessed</span><span class="d"><i></i>Parts drawn and cut</span><span class="n"><i></i>Service and timing</span><span><i></i>Returned to you</span></div>
    </div>
   </div>
  </div>
 </div>
 <p class="samp">Sample request screen. Not live.</p>
</div></section>

<section class="band brass" id="parts-made"><div class="wrap split">
 <div class="rv"><span class="kicker">MADE IN-HOUSE</span>
  <h2>Out of production? <span class="m">It gets made.</span></h2>
  <p style="margin-top:16px;max-width:46ch">When a part is no longer made, it is drawn, cut and finished on the bench to original dimensions. A photo series documents the work, so you can judge it yourself.</p>
  <div class="made"><span>Balance staffs</span><span>Detents</span><span>Dead-beat pallets</span><span>Cut gears</span><span>Pinions</span><span>Barrel arbors</span><span>Winding wheels</span><span>Going barrels</span><span>Platforms</span></div>
  <div style="display:flex;gap:10px;flex-wrap:wrap"><a class="btn" href="#contact">Ask about a part <span class="ar" aria-hidden="true">&rarr;</span></a><a class="btn sec" href="#services">All services</a></div></div>
 <div class="pic rv">__IMG4__</div>
</div></section>

<section class="band" id="approach"><div class="wrap split">
 <div class="rv"><span class="kicker">HOW THE WORK IS DONE</span>
  <h2>Done properly, <span class="m">or not at all.</span></h2>
  <p style="color:var(--mute);margin-top:16px;max-width:44ch">Pick a kind of job to see how it is handled.</p>
  <div class="seg" data-toggle role="group" aria-label="Kind of job"><button type="button" aria-pressed="true">Modern</button><button type="button" aria-pressed="false">Vintage</button><button type="button" aria-pressed="false">Parts</button><button type="button" aria-pressed="false">Limits</button></div></div>
 <div class="appr rv" id="appr" data-toggle-target aria-live="polite"></div>
</div></section>

<section class="band" id="services" style="padding-top:0"><div class="wrap">
 <div class="head rv"><div><h2>What comes across the bench.</h2><p>Filter by type or search by name. Each line would open photos, notes and a request form.</p></div></div>
 <label for="q" class="sr">Search services</label><div class="tools rv"><div class="chips" id="chips" role="group" aria-label="Filter by type"></div>
  <label class="search">__SEARCH__<input id="q" type="search" placeholder="Search chronometer, staff, Hamilton" aria-label="Search services" autocomplete="off"></label></div>
 <div class="list" id="grid" data-grid></div>
 <p class="empty" id="empty">No match. Try "marine" or "pinion".</p>
</div></section>

<section class="band" id="learn"><div class="wrap split">
 <div class="pic rv">__IMG5__</div>
 <div class="rv"><span class="kicker">FOR YOUNG WATCHMAKERS</span>
  <h2>Pages worth <span class="m">passing on.</span></h2>
  <p style="color:var(--mute);margin-top:16px;max-width:46ch">Notes on measurement, microscopes and little-known tools, written to repay the people who taught the trade. Articles published by AWI and the NAWCC, and consulting for the B&amp;O Railroad Museum.</p>
  <div class="sectors" style="display:flex;flex-wrap:wrap;gap:6px;margin-top:22px"><span class="chipx">Measurement in watchmaking</span><span class="chipx">Microscopes</span><span class="chipx">Shop tour</span><span class="chipx">Photo series</span></div></div>
</div></section>

<section class="band" id="contact" style="padding-top:0"><div class="wrap">
 <h2 class="rv">Talk to the watchmaker <span class="m">directly.</span></h2>
 <div class="cards3">
  <div class="panel rv"><span class="kicker">WATCHMAKER</span><p><strong>Dewey Clark</strong></p><p>Historic Timekeepers</p></div>
  <div class="panel rv"><span class="kicker">PHONE AND EMAIL</span><p class="nowrap">410.592.9998</p><p>Historictimekeepers@gmail.com</p></div>
  <div class="panel rv"><span class="kicker">BEFORE YOU SHIP</span><p>Ask for shipping and ordering details before sending a timepiece.</p></div>
 </div>
 <div class="note rv"><h3>What this concept changes</h3><ul>
  <li>The current site was built in FrontPage and has no mobile layout, so phones show a shrunken 1,000px page.</li>
  <li>Visitors are told to right-click images to see them full size. Here photos are large on every screen.</li>
  <li>Search results describe the shop as "Historic Aviation Supply". Titles and descriptions now match the business.</li>
  <li>Services, parts and sales sit on separate pages. Here they share one searchable list and one way to ask.</li></ul></div>
</div></section>

<section class="band final"><div class="wrap">
 <h2 class="rv" style="max-width:18ch">Have a piece that stopped? <span class="m">Start with an email.</span></h2>
 <div class="rv" style="display:flex;gap:10px;flex-wrap:wrap"><a class="btn" href="#contact">Contact Dewey <span class="ar" aria-hidden="true">&rarr;</span></a><a class="btn sec" href="#services">Services</a></div>
</div></section>

<footer><div class="wrap">
 <div><a class="logo" href="#top" style="margin-bottom:10px">__LOGO__<span>Historic Timekeepers</span></a><p style="max-width:32ch">Restoration services and supplies for fine timepieces since 1981.</p></div>
 <div><h4>Services</h4><a href="#services">Marine</a><a href="#services">Aviation</a><a href="#services">Wrist watches</a><a href="#parts-made">Parts made</a></div>
 <div><h4>Learn</h4><a href="#learn">Young watchmakers</a><a href="#approach">Approach</a><a href="#request">Request tracking</a></div>
 <div><h4>Contact</h4><a href="#contact">410.592.9998</a><a href="#contact">Historictimekeepers@gmail.com</a></div>
 <div class="legal"><span>Prototype by Sandeep Ravindran. Not affiliated with Historic Timekeepers. Maker names belong to their owners.</span><span class="credit">Photos: Oleksandr K, Heather Zabriskie, Ken Lawrence, Duncan Sanchez (Unsplash); Pexels.</span></div>
</div></footer>
"""

APPROACH = [
 ["#6b93ff", "CURRENT PRODUCTION", "Trained on the factory's own methods.", "Omega service centre training on Co-Axial escapement products, plus WOSTEP after-sales certification. Modern cases are opened, crystals replaced and cases leak tested."],
 ["#eadea6", "VINTAGE", "Serviced to the standard it left the factory.", "Manual and automatic wrist watches, pocket chronometers, chronographs and railroad watches, taken apart, cleaned, repaired and timed."],
 ["#d9a74a", "PARTS", "If it is out of production, it gets made.", "Gears and pinions are cut, staffs turned, detents and pallets made, and platforms rebuilt, to original dimensions and finish."],
 ["#e0455f", "LIMITS", "No make-do repairs.", "If parts restrictions stop a proper repair, you are told, and the watch comes back with directions to factory service."],
]

MOVEMENT_JS = r"""
(function(){
const host=$('#mv');if(!host)return;
const labels=[...host.querySelectorAll('.lbl')],lis=[...document.querySelectorAll('#parts li')],hb=$('#hb'),sec=$('#top');
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
let ok=false;try{const c=document.createElement('canvas');ok=!!(window.T&&(c.getContext('webgl2')||c.getContext('webgl')));}catch(e){}
if(!ok){host.classList.add('nogl');labels.forEach(l=>l.remove());return;}
const R=new T.WebGLRenderer({antialias:true,alpha:true,powerPreference:'low-power'});
R.setPixelRatio(Math.min(devicePixelRatio||1,innerWidth<700?1.5:2));R.outputColorSpace=T.SRGBColorSpace;R.toneMapping=T.ACESFilmicToneMapping;R.toneMappingExposure=.92;
host.prepend(R.domElement);
const S=new T.Scene(),pm=new T.PMREMGenerator(R);S.environment=pm.fromScene(new T.RoomEnvironment(),.04).texture;
const cam=new T.PerspectiveCamera(30,1,.1,100);
const M=(c,m,r)=>new T.MeshStandardMaterial({color:c,metalness:m,roughness:r});
const brass=M(0xd9a74a,1,.3),steel=M(0xaeb4bd,1,.26),plateM=M(0x7f858e,1,.5),blue=M(0x3555d6,.85,.25),gilt=M(0xe8c071,1,.38);
const ruby=new T.MeshPhysicalMaterial({color:0xd0103a,roughness:.08,clearcoat:1,emissive:0x3a0010});
const TAU=Math.PI*2;
function gearShape(r,n,d,hole,sp){const s=new T.Shape(),ri=r-d;for(let i=0;i<n;i++){const a=TAU/n,b=i*a;[[ri,b],[r,b+a*.18],[r,b+a*.42],[ri,b+a*.6]].forEach(([q,t],k)=>{const x=q*Math.cos(t),y=q*Math.sin(t);(i||k)?s.lineTo(x,y):s.moveTo(x,y);});}
 const h=new T.Path();h.absarc(0,0,hole,0,TAU,true);s.holes.push(h);
 if(sp){const r1=hole+r*.2,r2=ri-r*.13,g=.16*TAU/sp;for(let k=0;k<sp;k++){const a1=k*TAU/sp+g,a2=(k+1)*TAU/sp-g,p=new T.Path();p.absarc(0,0,r2,a1,a2,false);p.absarc(0,0,r1,a2,a1,true);p.closePath();s.holes.push(p);}}
 return s;}
const ex=(s,d,m)=>new T.Mesh(new T.ExtrudeGeometry(s,{depth:d,bevelEnabled:false,curveSegments:28}),m);
const cyl=(r,h,m,seg)=>{const g=new T.Mesh(new T.CylinderGeometry(r,r,h,seg||32),m);g.rotation.x=Math.PI/2;return g;};
function gear(r,n,m,sp,th){const g=new T.Group(),w=ex(gearShape(r,n,Math.min(.09,r*.12),.05,sp),th||.07,m);g.add(w);const a=cyl(.045,.9,steel,12);a.position.z=.1;g.add(a);const pn=cyl(r*.16+.04,.16,steel,12);pn.position.z=-.08;g.add(pn);return g;}
const root=new T.Group();S.add(root);
const L=[];function layer(z,dz,anchor){const g=new T.Group();g.position.z=z;g.userData={z,dz,anchor};root.add(g);L.push(g);return g;}
// 5 mainplate (bottom)
const lp=layer(0,0,[2.2,-2.2,.2]);
{const s=new T.Shape();s.absarc(0,0,3.3,0,TAU,false);[[-1.25,1,.18],[0,.15,.12],[1.05,-.6,.1],[1.6,.6,.1],[1.25,-1.6,.09],[-.45,-1.65,.12],[.55,-1.75,.08]].forEach(([x,y,r])=>{const h=new T.Path();h.absarc(x,y,r,0,TAU,true);s.holes.push(h);});
 const p=ex(s,.24,plateM);p.position.z=-.24;lp.add(p);const rim=new T.Mesh(new T.TorusGeometry(3.3,.05,10,96),gilt);lp.add(rim);}
// 4 barrel
const lb=layer(.06,1.2,[-1.25,1.9,.4]);
{const g=gear(1.15,84,brass,0,.08);g.position.set(-1.25,1,0);lb.add(g);const drum=cyl(1.0,.42,brass,48);drum.position.set(-1.25,1,.29);lb.add(drum);const cap=cyl(.55,.03,gilt,40);cap.position.set(-1.25,1,.51);lb.add(cap);lb.userData.spin=[[g,.02]];}
// 3 wheel train
const lt=layer(.1,2.2,[1.9,.9,.2]);
{const c=gear(.95,80,brass,4);c.position.set(0,.15,0);const t3=gear(.7,70,brass,4);t3.position.set(1.05,-.6,.02);const t4=gear(.62,64,brass,5);t4.position.set(1.6,.6,.04);lt.add(c,t3,t4);lt.userData.spin=[[c,.05],[t3,-.3],[t4,1.1]];}
// 2 escapement
const le=layer(.14,3.1,[1.55,-2.1,.2]);
{const s=new T.Shape(),n=15,r=.42;for(let i=0;i<n;i++){const a=i*TAU/n;const pts=[[.3,a],[r,a+.12],[.36,a+.3],[.3,a+.36]];pts.forEach(([q,t],k)=>{const x=q*Math.cos(t),y=q*Math.sin(t);(i||k)?s.lineTo(x,y):s.moveTo(x,y);});}
 const h=new T.Path();h.absarc(0,0,.05,0,TAU,true);s.holes.push(h);const e=ex(s,.06,steel);e.position.set(1.25,-1.6,0);le.add(e);
 const f=new T.Shape();f.moveTo(-.55,.12);f.lineTo(.0,.06);f.lineTo(.42,.18);f.lineTo(.46,.06);f.lineTo(.02,-.06);f.lineTo(-.55,-.04);f.closePath();
 const fork=new T.Group();fork.position.set(.55,-1.75,.02);const fm=ex(f,.05,steel);fork.add(fm);[[.38,.14],[.4,.02]].forEach(([x,y])=>{const j=new T.Mesh(new T.CylinderGeometry(.035,.035,.12,10),ruby);j.position.set(x,y,.03);fork.add(j);});le.add(fork);le.userData.spin=[[e,-2]];le.userData.fork=fork;}
// 1 balance
const lbal=layer(.3,4.1,[-1.6,-2.6,.2]);
{const g=new T.Group();g.position.set(-.45,-1.65,0);g.add(new T.Mesh(new T.TorusGeometry(.95,.075,14,96),gilt));
 for(let k=0;k<3;k++){const a=new T.Mesh(new T.CylinderGeometry(.03,.03,.95,8),gilt);a.rotation.z=k*TAU/3;a.position.set(-Math.sin(k*TAU/3)*.47,Math.cos(k*TAU/3)*.47,0);g.add(a);}
 for(let k=0;k<12;k++){const sc=cyl(.045,.08,gilt,10);const a=k*TAU/12;sc.position.set(Math.cos(a)*1.03,Math.sin(a)*1.03,0);sc.rotation.set(0,Math.PI/2,a);g.add(sc);}
 const pts=[];for(let i=0;i<=360;i++){const t=i/360,a=t*TAU*6,r=.08+t*.5;pts.push(new T.Vector3(Math.cos(a)*r,Math.sin(a)*r,.12));}
 g.add(new T.Mesh(new T.TubeGeometry(new T.CatmullRomCurve3(pts),500,.011,6),blue));const st=cyl(.035,.8,steel,10);g.add(st);lbal.add(g);lbal.userData.bal=g;}
// 0 bridges and jewels (top)
const lbr=layer(.62,5.1,[-2.4,.6,.3]);
{const br=(pts,z)=>{const s=new T.Shape();pts.forEach(([x,y],i)=>i?s.lineTo(x,y):s.moveTo(x,y));s.closePath();const m=ex(s,.14,steel);m.position.z=z;lbr.add(m);};
 br([[-2.6,1.5],[-1.9,2.35],[-.6,2.0],[.35,.8],[.2,-.2],[-.5,-.1],[-1.4,.2],[-2.5,.6]],0);
 br([[.55,.75],[1.95,1.25],[2.25,.35],[1.6,-1.25],[1.1,-1.3],[.6,-.3]],0);
 br([[-.45,-1.65],[-1.4,-2.5],[-1.7,-2.05],[-.75,-1.2]],.12);
 [[-1.25,1,.1],[0,.15,.07],[1.05,-.6,.06],[1.6,.6,.06],[1.25,-1.6,.055],[-.45,-1.65,.07]].forEach(([x,y,r])=>{const j=cyl(r,.05,ruby,20);j.position.set(x,y,.16);lbr.add(j);const c=cyl(r+.05,.03,gilt,24);c.position.set(x,y,.145);lbr.add(c);});
 [[-2.2,1.45],[-.9,1.7],[-.2,.2],[1.85,.95],[1.55,-.95],[-1.45,-2.25]].forEach(([x,y])=>{const sc=cyl(.11,.06,blue,24);sc.position.set(x,y,.17);lbr.add(sc);const sl=new T.Mesh(new T.CylinderGeometry(.012,.012,.2,6),M(0x111111,.5,.6));sl.position.set(x,y,.205);sl.rotation.z=Math.random()*3;lbr.add(sl);});}
S.add(new T.AmbientLight(0xffffff,.25));const dl=new T.DirectionalLight(0xfff1d6,1.6);dl.position.set(-4,-3,8);S.add(dl);const dl2=new T.DirectionalLight(0x8fb0ff,.6);dl2.position.set(5,4,3);S.add(dl2);
const order=[lbr,lbal,le,lt,lb,lp];// matches the list, top first
root.rotation.x=-1.02;root.position.y=.2;
let tw=0,tc=reduce?.72:0,vis=true,run=false,w=0,h=0;const v=new T.Vector3();
function size(){const r=host.getBoundingClientRect();w=Math.max(1,r.width);h=Math.max(1,r.height);R.setSize(w,h,false);cam.aspect=w/h;cam.updateProjectionMatrix();}
function prog(){const r=sec.getBoundingClientRect(),span=r.height-innerHeight;return span>0?Math.min(1,Math.max(0,-r.top/span)):0;}
const ease=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
function frame(now){const t=now/1000;if(!reduce)tw=ease(prog());tc+=(tw-tc)*.09;const p=tc;
 const narrow=w<520;const dist=(narrow?15.5:13)+p*(narrow?8:6.5);cam.position.set(0,-dist*.12+p*2.3,dist);cam.lookAt(0,p*2.3,0);
 root.rotation.z=reduce?.5:(.35+t*.05+p*.9);
 order.forEach((g,i)=>{const k=Math.min(1,Math.max(0,(p-i*.07)/.6)),e=k*k*(3-2*k),d=g.userData;g.position.z=d.z+d.dz*e;g.position.x=-e*.15*(i-2.5);});
 if(!reduce){[lb,lt,le].forEach(g=>(g.userData.spin||[]).forEach(([m,s])=>m.rotation.z=t*s));const a=Math.sin(t*5.5);lbal.userData.bal.rotation.z=a*1.6;le.userData.fork.rotation.z=a*.12;}
 const show=Math.min(1,Math.max(0,(p-.5)*3.5));
 order.forEach((g,i)=>{const lab=labels[i];if(!lab)return;if(!show||narrow){lab.style.opacity=0;return;}
  const an=g.userData.anchor;v.set(an[0],an[1],an[2]);g.localToWorld(v);v.project(cam);
  const x=(v.x*.5+.5)*w,y=(-v.y*.5+.5)*h;lab.style.transform=`translate(${Math.min(w-170,Math.max(4,x)).toFixed(1)}px,${Math.min(h-30,Math.max(4,y)).toFixed(1)}px)`;lab.style.opacity=show;});
 const act=p<.04?-1:Math.min(5,Math.floor(p*6.2));lis.forEach((li,i)=>li.classList.toggle('on',i<=act));if(hb)hb.style.setProperty('--p',p.toFixed(3));
 R.render(S,cam);}
function loop(now){if(!vis){run=false;return;}frame(now);requestAnimationFrame(loop);}
function start(){if(!run){run=true;requestAnimationFrame(loop);}}
size();new ResizeObserver(()=>{size();if(reduce)frame(0);}).observe(host);
if(reduce){frame(0);return;}
new IntersectionObserver(es=>{vis=es[0].isIntersecting;if(vis)start();}).observe(host);start();
document.addEventListener('visibilitychange',()=>{vis=!document.hidden;if(vis)start();});
})();
"""

SCRIPT = f"""
catalogue({json.dumps(ITEMS)},{json.dumps(CATS)},{json.dumps(ICONS)},"#contact",{json.dumps(COLORS)});
{{const A={json.dumps(APPROACH)},box=$('#appr');
toggle('[data-toggle]',(i)=>{{const a=A[i];box.style.setProperty('--ac',a[0]);box.innerHTML='<span class="k">'+a[1]+'</span><div><h3>'+a[2]+'</h3><p style="margin-top:12px">'+a[3]+'</p></div>';}});}}
""" + MOVEMENT_JS

PROTO = '<b>Prototype concept.</b> Not the official Historic Timekeepers website. Unofficial redesign by Sandeep Ravindran, independent IT consultant, built from public information on historictimekeepers.com. Demo only.'

def build():
    body = (BODY.replace("__PARTS__", parts_li).replace("__LABELS__", labels).replace("__SEARCH__", SEARCH_ICON).replace("__LOGO__", LOGO.replace('id="lg"', 'id="lg2"').replace("url(#lg)", "url(#lg2)"))
            .replace("__IMG1__", img("pocket", "Antique pocket watches hanging on chains"))
            .replace("__IMG2__", img("mov", "Close-up of a mechanical watch movement with gears and jewels"))
            .replace("__IMG3__", img("skel", "Skeleton pocket watch on brown leather"))
            .replace("__IMG4__", img("parts", "Watch movements and dials piled up, waiting for parts", extra=' style="object-position:50% 30%"'))
            .replace("__IMG5__", img("dark", "Skeleton watch movement seen through the dial in low light")))
    html = page(title="Historic Timekeepers Concept", theme_css=THEME, extra_css=CSS.replace("__MOV__", PH["mov"]), proto_html=PROTO, logo_svg=LOGO,
                name="Historic Timekeepers", sub_name="", links=[("Services", "services"), ("Parts", "parts-made"), ("Approach", "approach"), ("Contact", "contact")],
                cta=("Ask about a restoration", "contact"), body=body, script=SCRIPT)
    three = open("/home/claude/fx/three-lite.js").read()
    i = html.rfind("<script>")
    return html[:i] + "<script>" + three + "</script>\n" + html[i:]

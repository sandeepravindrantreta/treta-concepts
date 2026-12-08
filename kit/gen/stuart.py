import json
from base import page, SEARCH_ICON
from b2common import img, finish

FONT = "https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;700;800&display=swap"

THEME = """
:root{color-scheme:light;--bg:#ffffff;--ink:#0b1b2c;--mute:#4f5b66;--mute2:#56616d;--line:rgba(11,27,44,.10);--line2:rgba(11,27,44,.2);
--card:#ffffff;--hover:rgba(14,42,71,.05);--btn:#0e2a47;--btnInk:#fff;--glow:rgba(47,111,159,.3);--accent:#2f6f9f;
--win:#fff;--winBar:#eef3f7;--protoBg:#0b1b2c;--protoInk:#dde7f0;--figInk:#0e2a47;--figFace:rgba(47,111,159,.05);
--c1:#0e2a47;--c2:#2f6f9f;--c3:#c8372d;--c4:#3b8a7a;--c5:#d39b2a}
"""

CSS = r"""
body{font-family:Montserrat,system-ui,sans-serif;font-size:15.5px}
h1,h2,h3{font-family:Montserrat,system-ui,sans-serif;letter-spacing:-.02em}
h1{font-weight:800}h2{font-weight:700}
h1 .m,h2 .m{color:var(--c2)}
.logo span{text-transform:uppercase;letter-spacing:.14em;font-weight:600;font-size:15px}
.btn{font-family:Montserrat,system-ui,sans-serif;font-weight:600;letter-spacing:.02em}
.kicker{letter-spacing:.16em}
.nav{background:rgba(238,243,247,.86)}
.eyebrow{display:inline-flex;align-items:center;gap:10px;font-size:13px;font-weight:600;letter-spacing:.16em;text-transform:uppercase;color:var(--c2);margin-bottom:18px}
.eyebrow i{width:26px;height:3px;background:var(--c3);border-radius:2px}
/* blueprint hero */
.bp{position:relative;height:250vh;background:linear-gradient(#eef3f7,#fff 60%)}
.pin{position:sticky;top:64px;height:calc(100vh - 64px);min-height:600px;overflow:hidden}
.pin .wrap{height:100%;display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr);gap:28px;align-items:center}
.htxt h1{font-size:clamp(36px,4.2vw,60px);line-height:1.04}
.htxt .sub{color:var(--mute);font-size:16.5px;max-width:46ch;margin-top:18px}
.htxt .cta{display:flex;gap:10px;flex-wrap:wrap;margin-top:26px}
.plan{position:relative;border-radius:22px;overflow:hidden;box-shadow:0 30px 70px -30px rgba(14,42,71,.45);border:1px solid var(--line)}
.plan svg{display:block;width:100%;height:auto}
.plan .tag{position:absolute;left:14px;top:12px;font:600 13px ui-monospace,Menlo,monospace;letter-spacing:.08em;padding:4px 10px;border-radius:6px;background:rgba(255,255,255,.14);color:#d6e8f7;transition:background .4s,color .4s}
.plan.day .tag{background:rgba(255,255,255,.9);color:var(--c1)}
.steps{display:flex;gap:18px;margin-top:22px;font-size:13px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:var(--mute2)}
.steps span{display:flex;align-items:center;gap:8px;transition:color .3s}.steps span i{width:8px;height:8px;border-radius:50%;border:2px solid currentColor}
.steps span.on{color:var(--c1)}.steps span.on i{background:var(--c3);border-color:var(--c3)}
/* photos */
.ph{position:relative;aspect-ratio:4/3;border-radius:10px;overflow:hidden;margin:-8px -8px 14px;background:#dfe8ef}
.ph img{width:100%;height:100%;object-fit:cover;display:block}
.ph .fignum{position:absolute;left:10px;top:10px;background:rgba(255,255,255,.94);border-radius:6px;padding:2px 8px;font:600 13px ui-monospace,Menlo,monospace;color:var(--c1)}
.stats strong{color:var(--sc)}.stats div:nth-child(1){--sc:var(--c1)}.stats div:nth-child(2){--sc:var(--c2)}.stats div:nth-child(3){--sc:var(--c4)}.stats div:nth-child(4){--sc:var(--c3)}
/* compare */
.seg{flex-wrap:wrap}.seg button{min-height:44px;font-family:Montserrat,sans-serif;font-weight:600}
.seg button[aria-pressed=true]{background:var(--c1);color:#fff}
.spec{border:1px solid var(--line);border-radius:20px;overflow:hidden;background:#fff;box-shadow:0 20px 50px -30px rgba(14,42,71,.35)}
.spec .top{padding:22px 24px;background:linear-gradient(135deg,#0e2a47,#2f6f9f);color:#fff}
.spec .top h3{font-size:26px;color:#fff}.spec .top p{margin:6px 0 0;color:#d6e8f7;font-size:15px;max-width:56ch}
.spec dl{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));margin:0}
.spec dl div{padding:14px 24px;border-top:1px solid var(--line)}
.spec dl div:nth-child(odd){border-right:1px solid var(--line)}
.spec dt{font-size:13px;font-weight:600;letter-spacing:.1em;text-transform:uppercase;color:var(--mute2)}
.spec dd{margin:2px 0 0;font-size:18px;font-weight:700;color:var(--ink)}
.spec .foot{padding:12px 24px;border-top:1px solid var(--line);font-size:13px;color:var(--mute)}
/* navy band */
.navy{background:radial-gradient(50% 80% at 90% 10%,rgba(47,111,159,.45),transparent 70%),linear-gradient(160deg,#081a2c,#0e2a47 60%,#123557);color:#dde7f0}
.navy h2{color:#fff}.navy h2 .m{color:#8fc0e6}.navy p,.navy li{color:#c5d4e1}.navy .kicker{color:#8fc0e6}
.navy ul.ticks{list-style:none;padding:0;margin:22px 0 0;display:grid;gap:10px}
.navy ul.ticks li{display:flex;gap:12px;align-items:flex-start}
.navy ul.ticks li::before{content:"";flex:none;width:18px;height:3px;margin-top:11px;background:#c8372d;border-radius:2px}
.pic{border-radius:18px;overflow:hidden;aspect-ratio:4/3}.pic img{width:100%;height:100%;object-fit:cover;display:block}
.chips button[aria-pressed=true]{background:var(--c1);border-color:var(--c1);color:#fff}
/* builder mockup */
.app{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);font-size:14px}
.app .vis{background:linear-gradient(#e8f1f8,#fff);display:flex;align-items:center;justify-content:center;padding:20px;border-right:1px solid var(--line)}
.app .opts{padding:18px 20px;display:grid;gap:12px;align-content:start}
.app .h4{margin:0;font-size:16px;font-weight:700}
.opt{display:flex;flex-wrap:wrap;gap:6px}.opt span{border:1px solid var(--line2);border-radius:8px;padding:6px 10px;font-size:13px;color:var(--mute)}
.opt span.on{border-color:var(--c1);background:var(--c1);color:#fff}
.sw{display:flex;gap:8px}.sw i{width:26px;height:26px;border-radius:50%;border:2px solid #fff;box-shadow:0 0 0 1px var(--line2)}
.sw i.on{box-shadow:0 0 0 2px var(--c1)}
.app .pr{display:flex;justify-content:space-between;align-items:center;border-top:1px solid var(--line);padding-top:12px;font-weight:700}
.app .fake{background:var(--c1);color:#fff;border-radius:999px;padding:10px 16px;font-weight:600;font-size:13px}
.cards3 .panel{border-top:3px solid var(--c3)}
.final .wrap{background:linear-gradient(135deg,#0e2a47,#2f6f9f);border-radius:24px;padding-top:48px;padding-bottom:48px}
.final h2{color:#fff}.final h2 .m{color:#9fd0f2}.final .btn{background:#fff;color:var(--c1);border-color:#fff}.final .btn.sec{background:transparent;color:#fff;border-color:rgba(255,255,255,.5)}
.credit{font-size:13px;color:var(--mute2)}
@media(max-width:900px){
 .bp{height:220vh}
 .pin .wrap{grid-template-columns:minmax(0,1fr);align-content:center;gap:18px}
 .htxt h1{font-size:clamp(30px,8vw,42px)}
 .htxt .sub{font-size:15px;margin-top:10px}.htxt .cta{margin-top:14px}.eyebrow{margin-bottom:10px}
 .steps{display:none}
}
@media(max-height:760px) and (max-width:900px){.htxt .sub{display:none}}
@media(max-width:700px){.app{grid-template-columns:minmax(0,1fr)}.app .vis{border-right:0;border-bottom:1px solid var(--line)}.spec dl{grid-template-columns:minmax(0,1fr)}.spec dl div:nth-child(odd){border-right:0}}
@media(max-width:600px){footer .wrap>div:first-child{grid-column:1/-1}footer .wrap>div>a{display:flex;align-items:center;min-height:44px}}
@media(prefers-reduced-motion:reduce){.bp{height:auto}.pin{position:relative;top:0;height:auto;min-height:0}.pin .wrap{padding-top:48px;padding-bottom:48px}}
:focus-visible{outline:2px solid var(--c2)!important;outline-offset:2px}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
"""

LOGO = ('<svg viewBox="0 0 28 28" aria-hidden="true"><rect width="28" height="28" rx="7" fill="#0e2a47"/>'
        '<path d="M14.5 5v14H7.5z" fill="#fff"/><path d="M15.8 7.5l5 11.5h-5z" fill="#9fd0f2"/><path d="M5 20.5h18l-2.2 2.8H7.4z" fill="#c8372d"/></svg>')

# side profile of a 19 ft daysailer, drawn for the prototype
PLAN = """
<svg viewBox="0 0 600 500" role="img" aria-label="Sail plan of a 19 foot daysailer, drawing itself and then filling with colour as you scroll">
 <defs>
  <pattern id="bpgrid" width="20" height="20" patternUnits="userSpaceOnUse"><path d="M20 0H0V20" fill="none" stroke="rgba(214,232,247,.16)" stroke-width="1"/></pattern>
  <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#cfe3f2"/><stop offset=".78" stop-color="#eef5fa"/><stop offset="1" stop-color="#f7fbfd"/></linearGradient>
  <linearGradient id="sea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3f7fae"/><stop offset="1" stop-color="#1d4b75"/></linearGradient>
  <linearGradient id="sailg" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#e4edf4"/></linearGradient>
 </defs>
 <rect width="600" height="500" fill="#0f3557"/><rect width="600" height="500" fill="url(#bpgrid)"/>
 <g id="day" opacity="0"><rect width="600" height="500" fill="url(#sky)"/><path d="M0 392 Q75 384 150 392 T300 392 T450 392 T600 392 V500 H0Z" fill="url(#sea)"/></g>
 <g id="fills" opacity="0">
  <path d="M334 50 L334 326 L146 320 Q236 190 334 50Z" fill="url(#sailg)"/>
  <path d="M326 62 L512 352 L346 348 Q340 210 326 62Z" fill="url(#sailg)"/>
  <path d="M112 372 Q120 398 172 402 L470 402 Q512 392 528 360 L112 372Z" fill="#0e2a47"/>
  <path d="M116 384 Q300 386 520 375 L515 381 Q300 392 120 390Z" fill="#c8372d"/>
  <path d="M300 402 L356 402 L348 468 L314 468Z" fill="#0b1b2c"/>
  <path d="M112 374 L96 446 L124 448 L132 400Z" fill="#7a4a2a"/>
 </g>
 <g id="lines" fill="none" stroke-linecap="round" stroke-linejoin="round" stroke-width="2">
  <path class="ln" pathLength="1" d="M112 372 Q300 352 528 360"/>
  <path class="ln" pathLength="1" d="M112 372 Q120 398 172 402 L470 402 Q512 392 528 360"/>
  <path class="ln" pathLength="1" d="M300 402 L314 468 L348 468 L356 402"/>
  <path class="ln" pathLength="1" d="M112 374 L96 446 L124 448 L132 400"/>
  <path class="ln" pathLength="1" d="M332 40 L332 368"/>
  <path class="ln" pathLength="1" d="M332 328 L136 322"/>
  <path class="ln" pathLength="1" d="M334 50 L334 326 L146 320 Q236 190 334 50Z"/>
  <path class="ln" pathLength="1" d="M326 62 L512 352 L346 348 Q340 210 326 62Z"/>
  <path class="ln" pathLength="1" d="M332 44 L528 360" stroke-width="1"/>
  <path class="ln" pathLength="1" d="M60 392 H572" stroke-dasharray="none" stroke-width="1"/>
 </g>
 <g id="dims" font-family="ui-monospace,Menlo,monospace" font-size="14" font-weight="600" opacity="0">
  <path d="M112 486 H528 M112 478 V494 M528 478 V494" stroke-width="1.2" fill="none"/>
  <text x="440" y="478" text-anchor="middle">LOA 19' 2"</text>
  <path d="M566 40 V392 M558 40 H574 M558 392 H574" stroke-width="1.2" fill="none"/>
  <text x="556" y="222" text-anchor="middle" transform="rotate(-90 556 222)">MAST 27' 10"</text>
  <text x="262" y="268" text-anchor="middle">175 SQ FT</text>
  <text x="70" y="384">DWL</text>
 </g>
</svg>"""

ICONS = {
 "eye": '<path d="M1.5 9S4.5 3.5 9 3.5 16.5 9 16.5 9 13.5 14.5 9 14.5 1.5 9 1.5 9z"/><circle cx="9" cy="9" r="2.2"/>',
 "truck": '<rect x="1.5" y="5" width="9" height="7" rx="1"/><path d="M10.5 7.5h3l2.5 2.5V12h-5.5"/><circle cx="5" cy="13.5" r="1.4"/><circle cx="13" cy="13.5" r="1.4"/>',
 "lift": '<path d="M9 2v8M5.5 6.5 9 10l3.5-3.5M2 13.5c2 1.5 4 1.5 7 0s5-1.5 7 0"/>',
 "cover": '<path d="M2 12l7-7 7 7M4 10v4.5h10V10"/>',
 "wash": '<path d="M9 2.5S4.5 8 4.5 11a4.5 4.5 0 0 0 9 0C13.5 8 9 2.5 9 2.5z"/>',
 "rig": '<path d="M9 2v14M9 4l5 9H9M3 16h12"/>',
 "motor": '<rect x="5" y="2.5" width="8" height="6" rx="1.5"/><path d="M9 8.5V15M6 15h6M9 12h4"/>',
}
ICONS = {k: f'<svg viewBox="0 0 18 18" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round">{v}</svg>' for k, v in ICONS.items()}

ITEMS = [
 ["Boat inspection", "Inspection", "Hull, deck, hardware, rigging, sails, rudder and keel. $250.00", "eye"],
 ["Pack / unpack for delivery", "Transport", "Per man-hour. $95.00", "truck"],
 ["Boat transport", "Transport", "Per loaded mile. $4.50", "truck"],
 ["Transport as backhaul", "Transport", "Per loaded mile. $3.50", "truck"],
 ["Transport via work boat", "Transport", "Per loaded mile. $7.50", "truck"],
 ["Transport via SMC boat trailer", "Transport", "Flat rate. $200.00", "truck"],
 ["Transport via SMC flatbed", "Transport", "Flat rate. $300.00", "truck"],
 ["Mast rack rental", "Transport", "$75.00", "rig"],
 ["Temporary DOT trailer lights", "Transport", "$75.00", "truck"],
 ["Step mast and launch at ramp", "Launch & haul", "Launch, plus commissioning.", "lift"],
 ["Haul at ramp and un-step mast", "Launch & haul", "Haul out, plus decommissioning.", "lift"],
 ["Winter storage space", "Storage", "Plus daily yard storage for big and small boats.", "cover"],
 ["Tarp or shrink wrapping", "Storage", "Winter storage covers, carpet, tape and tie-down line.", "cover"],
 ["Power wash hull or deck", "Care", "Hull and deck cleaning.", "wash"],
 ["Name, hail and registration lettering", "Care", "Boat name, hailing port and state numbers.", "wash"],
 ["Sail and cover service or repair", "Rigging & motor", "Service and repair for sails and covers.", "rig"],
 ["Install mast rigging", "Rigging & motor", "Mast and boom rigging.", "rig"],
 ["Outboard motor service", "Rigging & motor", "Outboard service, plus trailer service.", "motor"],
]
CATS = ["All", "Inspection", "Transport", "Launch & haul", "Storage", "Care", "Rigging & motor"]
COLORS = {"Inspection": "#c8372d", "Transport": "#2f6f9f", "Launch & haul": "#0e2a47", "Storage": "#3b8a7a", "Care": "#8a5f0e", "Rigging & motor": "#6b7785"}

BOATS = [
 ["Rhodes 19", "Sailboat, keel or centerboard", "A classic family daysailer and spirited one-design racer. Fifty years and 3,500 hulls.",
  [["Length overall", "19' 2\""], ["Beam", "7' 0\""], ["Draft", "3' 3\" keel / 10\"-4' 11\" CB"], ["Sail area", "175 sq ft"], ["Seating", "6"], ["Weight", "1,325 lb keel / 1,030 lb CB"], ["Introduced", "1959"], ["List price", "$59,800 keel / $59,600 CB"]]],
 ["Mariner", "Sailboat, centerboard or keel", "Built on the Rhodes 19 hull, with four sleeping berths, a potty locker and a self-bailing cockpit. Over 4,000 hulls.",
  [["Length overall", "19' 2\""], ["Beam", "7' 0\""], ["Draft (C/B)", "10\" - 4' 11\""], ["Sail area", "185 sq ft"], ["Seating", "8"], ["Weight (C/B)", "1,305 lb"], ["Introduced", "1962"], ["List price (C/B)", "$59,700"]]],
 ["Stuart 19", "Downeast powerboat, center or side console", "A semi-displacement Maine work boat hull, built to run comfortably on a fuel-efficient 40 hp outboard.",
  [["Length overall", "18' 5\""], ["Beam", "7' 3\""], ["Draft", "11\""], ["Power", "40 hp cruising / 125 hp max"], ["Capacity", "6 persons / 1,200 lb"], ["Hull weight", "1,325 lb"], ["Introduced", "2002 / 2018"], ["Base price", "$45,900 center / $45,700 side"]]],
 ["JC 9 / Stuart 9", "Sailing or rowing dinghy", "Designed for winter frostbite sailing in cold, choppy New England water. Double hull, unsinkable, self-bailing.",
  [["Length", "9 ft"], ["Hull", "Double hull"], ["Flotation", "Positive foam"], ["Cockpit", "Self-bailing"], ["Rig", "Main and jib, or main alone"], ["Board", "Adjustable daggerboard"], ["Uses", "Teaching, racing, tender"], ["Also built as", "Rowing dinghy or outboard tender"]]],
]

BODY = """
<section class="bp" id="top" aria-label="Introduction">
 <div class="pin"><div class="wrap">
  <div class="htxt rv">
   <span class="eyebrow"><i></i>Maine boatbuilders since 1982</span>
   <h1>Hand-built boats <span class="m">from Rockland, Maine.</span></h1>
   <p class="sub">Rhodes 19 and Mariner sailboats, JC 9 and Stuart 9 dinghies, and the Stuart 19 Downeast powerboat. Built, sold, stored and serviced in one yard.</p>
   <div class="cta"><a class="btn" href="#compare">Compare boats <span class="ar" aria-hidden="true">&rarr;</span></a><a class="btn sec" href="#yard">Yard services</a></div>
   <div class="steps" id="steps"><span><i></i>Drawn</span><span><i></i>Laminated</span><span><i></i>Launched</span></div>
  </div>
  <div class="plan rv" id="plan"><span class="tag" id="ptag">SAIL PLAN / 19 FT DAYSAILER</span>__PLAN__</div>
 </div></div>
</section>

<section class="logos" aria-label="Boats and brands"><div class="wrap">
 <span>Rhodes 19</span><span>Mariner</span><span>JC 9</span><span>Stuart 9</span><span>Stuart 19</span><span>Galvanized trailers</span><span>Torqeedo</span><span>Tohatsu</span>
</div></section>

<section class="band"><div class="wrap">
 <h2 class="rv">New boats, used boats, <span class="m">and the yard that keeps them sailing.</span></h2>
 <div class="bento">
  <div class="cell tint rv" style="--c:var(--c2)"><div class="ph">__IMG1__<span class="fignum">FIG 0.1</span></div><h3>New boats</h3><p>Each hull is handcrafted start to finish in Rockland, with hand-laminated fiberglass and foam flotation.</p></div>
  <div class="cell tint rv" style="--c:var(--c4)"><div class="ph">__IMG2__<span class="fignum">FIG 0.2</span></div><h3>The boat yard</h3><p>Inspection, transport, launching, storage, covers and lettering, all from the same team that built the boat.</p></div>
  <div class="cell tint rv" style="--c:var(--c3)"><div class="ph">__IMG3__<span class="fignum">FIG 0.3</span></div><h3>Parts and rigging</h3><p>Sailboat parts for the Rhodes 19, Mariner and JC 9, plus trailers and outboard motors.</p></div>
 </div>
 <div class="stats rv"><div><strong>1982</strong><span>Building in Maine since</span></div><div><strong>3,500</strong><span>Rhodes 19 hulls</span></div><div><strong>4,000</strong><span>Mariner hulls</span></div><div><strong>2 yr</strong><span>Warranty on new boats</span></div></div>
</div></section>

<section class="band" id="compare" style="padding-top:0"><div class="wrap split">
 <div class="rv"><span class="kicker">COMPARE THE FLEET</span>
  <h2>Pick a boat, <span class="m">see the numbers.</span></h2>
  <p style="color:var(--mute);margin-top:16px;max-width:44ch">The same specs the current site lists, laid out so they still read on a phone.</p>
  <div class="seg" data-toggle role="group" aria-label="Boat"><button type="button" aria-pressed="true">Rhodes 19</button><button type="button" aria-pressed="false">Mariner</button><button type="button" aria-pressed="false">Stuart 19</button><button type="button" aria-pressed="false">JC 9</button></div></div>
 <div class="spec rv" id="spec" data-toggle-target aria-live="polite"></div>
</div></section>

<section class="band navy" id="built"><div class="wrap split">
 <div class="rv"><span class="kicker">HOW THEY ARE BUILT</span>
  <h2>Traditional fiberglass, <span class="m">built to last on cold water.</span></h2>
  <ul class="ticks"><li>Traditional hand-laminated fiberglass composites</li><li>Unsinkable foam flotation</li><li>Double-hull construction</li><li>Proven name-brand material suppliers</li><li>Non-corrosive hardware and a two-year warranty</li></ul></div>
 <div class="pic rv">__IMG4__</div>
</div></section>

<section class="band" id="builder"><div class="wrap">
 <div class="head rv"><div><h2>Spec your boat <span class="m">before you call.</span></h2><p>A simple builder for each model, with options and trailer in one place.</p></div></div>
 <div class="window rv"><div class="bar"><span class="dots"><i></i><i></i><i></i></span><span class="url">stuartmarine.com/build/rhodes-19</span></div>
  <div class="app">
   <div class="vis"><svg viewBox="0 0 300 200" width="100%" style="max-width:360px" aria-hidden="true"><path d="M150 20v130H70z" fill="#fff" stroke="#0e2a47" stroke-width="1.5"/><path d="M156 30l80 116h-74z" fill="#eaf2f8" stroke="#0e2a47" stroke-width="1.5"/><path d="M50 152q4 16 30 18h150q20-4 28-20z" fill="#0e2a47"/><path d="M54 158h200" stroke="#c8372d" stroke-width="4"/><path d="M135 170l6 22h16l6-22z" fill="#0b1b2c"/></svg></div>
   <div class="opts"><h3 class="h4">Rhodes 19</h3>
    <div><small style="color:var(--mute);font-size:13px">Model</small><div class="opt"><span class="on">Keel</span><span>Centerboard</span></div></div>
    <div><small style="color:var(--mute);font-size:13px">Molded colours</small><div class="sw"><i class="on" style="background:#0e2a47"></i><i style="background:#c8372d"></i><i style="background:#2f6f9f"></i><i style="background:#e9e4d6"></i></div></div>
    <div><small style="color:var(--mute);font-size:13px">Add</small><div class="opt"><span class="on">Galvanized trailer</span><span>Torqeedo motor</span><span>Tohatsu motor</span></div></div>
    <div class="pr"><span>From $59,800</span><span class="fake" aria-hidden="true">Request quote (sample)</span></div>
   </div>
  </div></div>
 <p class="samp">Sample builder screen using list prices from the current site. Not live.</p>
</div></section>

<section class="band" id="yard" style="padding-top:0"><div class="wrap">
 <div class="head rv"><div><h2>Yard services, <span class="m">priced up front.</span></h2><p>Filter or search the services the yard already lists. Each line would add to a service request.</p></div></div>
 <label for="q" class="sr">Search services</label>
 <div class="tools rv"><div class="chips" id="chips" role="group" aria-label="Filter by type"></div>
  <label class="search">__SEARCH__<input id="q" type="search" placeholder="Search transport, storage, mast" aria-label="Search services" autocomplete="off"></label></div>
 <div class="list" id="grid" data-grid></div>
 <p class="empty" id="empty">No match. Try "storage" or "launch".</p>
</div></section>

<section class="band" id="contact" style="padding-top:0"><div class="wrap">
 <h2 class="rv">Visit the shop <span class="m">or call Dave.</span></h2>
 <div class="cards3">
  <div class="panel rv"><span class="kicker">ROCKLAND, MAINE</span><p><strong>Stuart Marine Corp.</strong></p><p>38 Gordon Drive, Rockland Industrial Park, Rockland, ME 04841</p><p>April 1 to December 31</p></div>
  <div class="panel rv"><span class="kicker">CALL, TEXT, EMAIL</span><p>207-594-5515 phone</p><p>207-619-0663 text</p><p>info@StuartMarine.com</p></div>
  <div class="panel rv"><span class="kicker">HOURS</span><p>Tuesday to Friday, 9 AM to 5 PM</p><p>Saturday to Monday by appointment</p><p>Dave Whittier, president</p></div>
 </div>
 <div class="note rv"><h3>What this concept changes</h3><ul>
  <li>The menu has seven drop-downs and about forty links. Here the boats, yard and contact are one tap away.</li>
  <li>Spec tables turn into one long column of numbers on a phone. Here boats compare side by side.</li>
  <li>The footer reads "Copyright &copy; 1982-2027", a year that has not happened yet.</li>
  <li>Yard prices sit deep inside the store. Here they are searchable on one page.</li></ul></div>
</div></section>

<section class="band final"><div class="wrap">
 <h2 class="rv" style="max-width:20ch">Ready for a boat that lasts? <span class="m">Start with a call.</span></h2>
 <div class="rv" style="display:flex;gap:10px;flex-wrap:wrap"><a class="btn" href="#contact">Contact the yard <span class="ar" aria-hidden="true">&rarr;</span></a><a class="btn sec" href="#compare">Compare boats</a></div>
</div></section>

<footer><div class="wrap">
 <div><a class="logo" href="#top" style="margin-bottom:10px">__LOGO__<span>Stuart Marine Corp.</span></a><p style="max-width:32ch">Maine builders and repairers of traditional fiberglass boats since 1982.</p></div>
 <div><h4>Boats</h4><a href="#compare">Rhodes 19</a><a href="#compare">Mariner</a><a href="#compare">Stuart 19</a><a href="#compare">JC 9 / Stuart 9</a></div>
 <div><h4>Yard</h4><a href="#yard">Services</a><a href="#builder">Build a boat</a><a href="#built">Construction</a></div>
 <div><h4>Contact</h4><a href="#contact">207-594-5515</a><a href="#contact">info@StuartMarine.com</a></div>
 <div class="legal"><span>Prototype by Sandeep Ravindran. Not affiliated with Stuart Marine Corp. Model names belong to their owners.</span><span class="credit">Photos: Leon Bredella, Brad Weaver, Andrew Castillo, Bonnie Kittle (Unsplash).</span></div>
</div></footer>
"""

PLAN_JS = r"""
(function(){
const sec=$('#top'),plan=$('#plan'),svg=plan&&plan.querySelector('svg');if(!svg)return;
const lines=[...svg.querySelectorAll('.ln')],day=svg.querySelector('#day'),fills=svg.querySelector('#fills'),dims=svg.querySelector('#dims'),lg=svg.querySelector('#lines'),tag=$('#ptag'),st=[...document.querySelectorAll('#steps span')];
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
const A=[214,232,247],B=[14,42,71];const cl=(x)=>Math.min(1,Math.max(0,x));
function set(p){const draw=cl(p/.45),fill=cl((p-.45)/.35),d2=cl((p-.15)/.3);
 lines.forEach((l,i)=>{const k=cl(draw*1.35-i*.035);l.style.strokeDasharray='1';l.style.strokeDashoffset=String(1-k);});
 const c=A.map((a,i)=>Math.round(a+(B[i]-a)*fill));lg.setAttribute('stroke',`rgb(${c})`);dims.setAttribute('fill',`rgb(${c})`);dims.setAttribute('stroke',`rgb(${c})`);
 dims.setAttribute('opacity',String(d2*(1-fill*.35)));fills.setAttribute('opacity',String(fill));day.setAttribute('opacity',String(fill));
 plan.classList.toggle('day',fill>.5);if(tag)tag.textContent=fill>.5?'RHODES 19 TYPE / FINISHED':'SAIL PLAN / 19 FT DAYSAILER';
 st.forEach((s,i)=>s.classList.toggle('on',p>=[0,.42,.8][i]));}
let intro=0;function prog(){const r=sec.getBoundingClientRect(),s=r.height-innerHeight;const p=s>0?cl(-r.top/s):1;return Math.max(intro*.32,.32+.68*p>0.32&&p>0?.32+.68*p:intro*.32);}
if(reduce){set(1);return;}
let raf=0,cur=0;function tick(){const t=prog();cur+=(t-cur)*.14;set(cur);raf=Math.abs(t-cur)>.001?requestAnimationFrame(tick):0;}
set(0);addEventListener('scroll',()=>{if(!raf)raf=requestAnimationFrame(tick);},{passive:true});
const t0=performance.now();(function go(n){intro=Math.min(1,(n-t0)/1400);if(!raf)raf=requestAnimationFrame(tick);if(intro<1)requestAnimationFrame(go);})(t0);
})();
"""

SCRIPT = f"""
catalogue({json.dumps(ITEMS)},{json.dumps(CATS)},{json.dumps(ICONS)},"#contact",{json.dumps(COLORS)});
{{const A={json.dumps(BOATS)},box=$('#spec');
toggle('[data-toggle]',(i)=>{{const b=A[i];box.innerHTML='<div class="top"><span class="kicker" style="color:#9fd0f2">'+b[1]+'</span><h3>'+b[0]+'</h3><p>'+b[2]+'</p></div><dl>'+b[3].map(r=>'<div><dt>'+r[0]+'</dt><dd>'+r[1]+'</dd></div>').join('')+'</dl><div class="foot">Prices and specifications FOB Rockland, Maine, and subject to change.</div>';}});}}
""" + PLAN_JS

PROTO = '<b>Prototype concept.</b> Not the official Stuart Marine Corp. website. Unofficial redesign by Sandeep Ravindran, independent IT consultant, built from public information on stuartmarine.com. Demo only.'

def build():
    body = (BODY.replace("__PLAN__", PLAN).replace("__SEARCH__", SEARCH_ICON).replace("__LOGO__", LOGO)
            .replace("__IMG1__", img("s-bredella2", "A white sloop sailing on calm grey water between islands", 900))
            .replace("__IMG2__", img("s-docked", "Wooden sailboats tied up in a Maine harbour", 900))
            .replace("__IMG3__", img("s-castillo", "Coiled rope and rigging framing a schooner under sail", 900))
            .replace("__IMG4__", img("s-kittle", "A Downeast workboat on a quiet Maine river at dusk", 1100)))
    html = page(title="Stuart Marine Concept", theme_css=THEME, extra_css=CSS, proto_html=PROTO, logo_svg=LOGO,
                name="Stuart Marine Corp.", sub_name="", links=[("Boats", "compare"), ("Build", "builder"), ("Yard", "yard"), ("Contact", "contact")],
                cta=("Contact the yard", "contact"), body=body, script=SCRIPT)
    return finish(html, FONT)

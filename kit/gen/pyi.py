import json, math
from base import page, box, line3, fig, P, esc, SEARCH_ICON

THEME = """
:root{color-scheme:dark;--bg:#08090a;--ink:#f7f8f8;--mute:#8a8f98;--mute2:#5f646d;--line:rgba(255,255,255,.08);--line2:rgba(255,255,255,.15);
--card:#0e0f11;--hover:rgba(255,255,255,.045);--btn:#f7f8f8;--btnInk:#08090a;--glow:rgba(79,155,255,.28);--accent:#5aa2ff;
--win:#0e0f11;--winBar:#111214;--protoBg:#000;--protoInk:#b9bec6;--figInk:#7d838c;--figFace:rgba(255,255,255,.015);--red:#ef5a4c;--c1:#5aa2ff;--c2:#2dd4bf;--c3:#f5a524;--c4:#ff6b5b}
"""

CSS = r"""
.hero{padding-bottom:0}
.glow{position:absolute;z-index:0;left:50%;top:180px;width:min(1200px,140vw);height:700px;transform:translateX(-50%);background:radial-gradient(50% 45% at 50% 40%,rgba(64,140,255,.22),transparent 70%),radial-gradient(30% 30% at 70% 30%,rgba(239,90,76,.10),transparent 70%);pointer-events:none}
.htop{display:flex;flex-wrap:wrap;align-items:end;justify-content:space-between;gap:24px}
.htop h1{max-width:15ch}
.htop .sub{margin-top:18px}
.newlink{font-size:14px;color:var(--mute);text-decoration:none;display:inline-flex;gap:8px;align-items:center;min-height:44px}
.newlink b{color:var(--ink);font-weight:600}
.app{display:grid;grid-template-columns:200px minmax(0,1fr) minmax(0,.9fr);min-height:300px;font-size:13px}
.side{border-right:1px solid var(--line);padding:12px 8px;display:flex;flex-direction:column;gap:2px}
.side .ws{display:flex;align-items:center;gap:8px;padding:6px 8px 12px;font-weight:600;font-size:13px}
.side .ws i{width:18px;height:18px;border-radius:5px;background:var(--red)}
.side span{display:flex;justify-content:space-between;padding:6px 10px;border-radius:6px;color:var(--mute)}
.side span.on{background:var(--hover);color:var(--ink)}
.side small{font-size:13px;color:var(--mute2)}
.mid{border-right:1px solid var(--line)}
.mid .h{display:flex;justify-content:space-between;align-items:center;padding:10px 14px;border-bottom:1px solid var(--line);color:var(--mute)}
.mid .r{display:grid;grid-template-columns:16px minmax(0,1fr) auto;gap:10px;align-items:center;padding:9px 14px;border-bottom:1px solid var(--line)}
.mid .r.on{background:rgba(90,162,255,.08)}
.mid .r i{width:12px;height:12px;border-radius:50%;border:1.5px solid var(--mute)}
.mid .r i.f{border-color:var(--accent);background:radial-gradient(circle,var(--accent) 35%,transparent 40%)}
.mid .r em{font-style:normal;color:var(--mute2)}
.det{padding:18px 20px;display:flex;flex-direction:column;gap:14px}
.det h4{margin:0;font-size:18px;font-weight:600;letter-spacing:-.02em}
.props{display:grid;grid-template-columns:90px minmax(0,1fr);gap:8px 12px;color:var(--mute)}
.props b{color:var(--ink);font-weight:500}
.chipx{display:inline-flex;align-items:center;gap:6px;border:1px solid var(--line2);border-radius:999px;padding:2px 8px;font-size:13px;color:var(--ink)}
.chipx i{width:6px;height:6px;border-radius:50%;background:var(--accent)}
.det .act{border-top:1px solid var(--line);padding-top:12px;display:grid;gap:8px;color:var(--mute)}
.shotwrap{position:relative;margin-top:56px;-webkit-mask-image:linear-gradient(#000 70%,transparent);mask-image:linear-gradient(#000 70%,transparent)}
.stage{position:relative;aspect-ratio:1/0.82;background:radial-gradient(60% 60% at 50% 45%,rgba(64,140,255,.14),transparent 70%),var(--card);border:1px solid var(--line);border-radius:16px;overflow:hidden}
.stage svg{position:absolute;inset:0;width:100%;height:100%}
.stage .cap{position:absolute;left:16px;right:16px;bottom:14px;font-size:14px;color:var(--mute);display:flex;gap:10px;align-items:center}
.stage .cap i{width:8px;height:8px;border-radius:50%;background:var(--accent);box-shadow:0 0 12px var(--accent)}
.pl{stroke:#c9ced6;stroke-width:1.2;fill:rgba(255,255,255,.02);vector-effect:non-scaling-stroke}
.pl.br{fill:url(#bz);stroke:#f6d49a;fill-opacity:.92}
.pd{stroke:#5f646d;stroke-width:1;fill:none;stroke-dasharray:3 4;vector-effect:non-scaling-stroke}
#hub{transform-origin:300px 250px;transform-box:view-box}
.spin #hub{animation:spin 2.2s linear infinite}
@keyframes spin{to{transform:rotate(360deg)}}
.blade{transition:transform .9s cubic-bezier(.5,0,.2,1);transform-box:fill-box;transform-origin:0% 50%}
.feather .blade{transform:scaleY(.14)}
.flow{stroke:var(--accent);stroke-width:1;fill:none;stroke-dasharray:4 10;animation:fl 1.2s linear infinite;opacity:.7}
.feather .flow{animation-duration:3s;opacity:.35}
@keyframes fl{to{stroke-dashoffset:-28}}
.draw{stroke-dasharray:900;stroke-dashoffset:900}
.in .draw{animation:draw 3.5s ease forwards}
@keyframes draw{to{stroke-dashoffset:0}}
.sectors{display:flex;flex-wrap:wrap;gap:6px;margin:20px 0 26px}
.sectors span{border:1px solid var(--line2);border-radius:999px;padding:4px 12px;font-size:14px;color:var(--mute)}
.final .glow{top:-120px;height:500px}
.glow{background:radial-gradient(45% 40% at 40% 40%,rgba(64,140,255,.30),transparent 70%),radial-gradient(30% 30% at 70% 30%,rgba(45,212,191,.18),transparent 70%),radial-gradient(28% 28% at 25% 60%,rgba(255,107,91,.16),transparent 70%)}
.gt{background:linear-gradient(90deg,#ffffff 20%,#9ccbff 70%,#5eead4);-webkit-background-clip:text;background-clip:text;color:transparent}
.btn:not(.sec){background:linear-gradient(135deg,#ffffff,#d8e9ff);border-color:#d8e9ff}
.stats{background:linear-gradient(90deg,rgba(90,162,255,.07),rgba(45,212,191,.05),rgba(245,165,36,.05),rgba(255,107,91,.06))}
.stats strong{background:linear-gradient(180deg,#fff,var(--sc));-webkit-background-clip:text;background-clip:text;color:transparent}
.stats div:nth-child(1){--sc:var(--c1)}.stats div:nth-child(2){--sc:var(--c2)}.stats div:nth-child(3){--sc:var(--c3)}.stats div:nth-child(4){--sc:var(--c4)}
.logos span{transition:color .2s}.logos span:hover{color:var(--ink)}
.logos .wrap{position:relative}
.feather{background:radial-gradient(60% 80% at 80% 50%,rgba(64,140,255,.16),transparent 70%),linear-gradient(180deg,#08090a,#0a1424 50%,#08090a)}
.feather .stage{background:radial-gradient(60% 60% at 50% 45%,rgba(212,154,82,.18),transparent 70%),#0b1220;border-color:rgba(90,162,255,.25)}
.chips button[aria-pressed=true]{background:var(--c1);border-color:var(--c1);color:#04101f}
.seg button[aria-pressed=true]{background:linear-gradient(135deg,#ffffff,#d8e9ff)}
.sectors span:nth-child(1){color:var(--c1);border-color:rgba(90,162,255,.4)}.sectors span:nth-child(2){color:var(--c2);border-color:rgba(45,212,191,.4)}.sectors span:nth-child(3){color:var(--c3);border-color:rgba(245,165,36,.4)}.sectors span:nth-child(4){color:var(--c4);border-color:rgba(255,107,91,.4)}
.cards3 .panel{position:relative;overflow:hidden}
.cards3 .panel::before{content:"";position:absolute;left:0;right:0;top:0;height:2px;background:linear-gradient(90deg,var(--c1),var(--c2))}
.cards3 .panel:nth-child(2)::before{background:linear-gradient(90deg,var(--c2),var(--c3))}.cards3 .panel:nth-child(3)::before{background:linear-gradient(90deg,var(--c3),var(--c4))}
.final .wrap{border:1px solid rgba(90,162,255,.25);border-radius:24px;padding-top:48px;padding-bottom:48px;background:linear-gradient(135deg,rgba(90,162,255,.12),rgba(45,212,191,.06) 50%,rgba(255,107,91,.08))}
.mid .r.on{background:rgba(90,162,255,.12)}
.side .ws i{background:linear-gradient(135deg,var(--c4),var(--c3))}

@media(max-width:960px){.app{grid-template-columns:minmax(0,1fr) minmax(0,1fr)}.side{display:none}}
@media(max-width:600px){.app{grid-template-columns:minmax(0,1fr)}.det{display:none}}
"""

LOGO = '<svg viewBox="0 0 26 26" aria-hidden="true"><rect width="26" height="26" rx="7" fill="#ef5a4c"/><g fill="#fff"><path d="M13 13C9 7 11.5 4 13 3.5 14.5 4 17 7 13 13Z"/><path d="M13 13C9 7 11.5 4 13 3.5 14.5 4 17 7 13 13Z" transform="rotate(120 13 13)"/><path d="M13 13C9 7 11.5 4 13 3.5 14.5 4 17 7 13 13Z" transform="rotate(240 13 13)"/></g><circle cx="13" cy="13" r="2.4" fill="#ef5a4c"/></svg>'

BLADE = '<path class="blade pl br" d="M300 250 C318 180 372 140 404 152 C426 166 402 222 300 250Z"/>'

def prop_svg():
    rings = "".join(f'<circle cx="300" cy="250" r="{r}" class="pd"/>' for r in (150, 190))
    flows = "".join(f'<path class="flow" d="M40 {y} C200 {y-10} 400 {y+10} 560 {y}"/>' for y in (120, 180, 320, 380))
    return (f'<svg viewBox="0 0 600 500" preserveAspectRatio="xMidYMid meet" aria-hidden="true"><defs><linearGradient id="bz" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f6d49a"/><stop offset=".55" stop-color="#d49a52"/><stop offset="1" stop-color="#8f6431"/></linearGradient></defs>{rings}{flows}'
            '<path d="M120 250 H262" class="pl"/><rect x="120" y="242" width="142" height="16" rx="3" class="pl"/>'
            '<g id="hub"><g class="blades">'
            f'<g>{BLADE}</g><g transform="rotate(120 300 250)">{BLADE}</g><g transform="rotate(240 300 250)">{BLADE}</g>'
            '</g><circle cx="300" cy="250" r="30" class="pl" style="fill:url(#bz);stroke:#f6d49a"/><circle cx="300" cy="250" r="9" class="pl" style="fill:#8f6431"/></g>'
            '<g font-family="ui-monospace,Menlo,monospace" font-size="13" fill="#5f646d"><text x="40" y="470">MAX-PROP / AUTOMATIC FEATHERING</text></g></svg>')

def figs():
    # Fig 1: flat three-blade prop outline
    bl = '<path d="M160 120 C168 88 194 70 210 76 C222 84 208 110 160 120Z" class="ln"/>'
    f1 = (f'<circle cx="160" cy="120" r="80" class="hid"/>{bl}<g transform="rotate(120 160 120)">{bl}</g>'
          f'<g transform="rotate(240 160 120)">{bl}</g><circle cx="160" cy="120" r="14" class="ln"/><circle cx="160" cy="120" r="4" class="accf"/>')
    # Fig 2: rudder in iso
    f2 = (box(0,0,0,8,8,120,150,170) + '<path d="M150 70 L232 104 Q236 160 196 196 L150 176Z" class="ln"/>'
          '<path d="M150 70 L150 176" class="acc"/><path d="M60 200 H260" class="hid"/>')
    # Fig 3: machined block with bores
    o = (150, 140)
    f3 = box(0,0,0,130,90,40,*o, hidden=True)
    for (x,y) in [(35,45),(95,45)]:
        c = P(x,y,40,*o)
        f3 += f'<ellipse cx="{c[0]:.1f}" cy="{c[1]:.1f}" rx="20" ry="11.5" class="acc"/><ellipse cx="{c[0]:.1f}" cy="{c[1]+10:.1f}" rx="20" ry="11.5" class="hid"/>'
    return [fig(f1,"FIG 0.1"), fig(f2,"FIG 0.2"), fig(f3,"FIG 0.3")]

ICONS = {
 "prop":'<circle cx="9" cy="9" r="1.6"/><path d="M9 9C8 5 9.5 2.5 11 2.5S12.5 6 9 9ZM9 9c3.5 1.5 4.5 4.5 3.5 5.5s-4-1-3.5-5.5ZM9 9c-3.5 2-6 1-6.2-.6S5 6 9 9Z"/>',
 "wrench":'<path d="M11 3a3.5 3.5 0 0 0 3.5 4.5L7 15l-3-3 7.5-7.5A3.5 3.5 0 0 0 11 3Z"/>',
 "mount":'<rect x="3" y="10" width="12" height="4" rx="1"/><rect x="6.5" y="4" width="5" height="6" rx="1"/>',
 "coupling":'<path d="M2 9h4M12 9h4"/><rect x="6" y="5" width="6" height="8" rx="1.5"/>',
 "rudder":'<path d="M8 2v4M5 6h7c.5 5-1.5 8-4 10-2-2-3-5-3-10Z"/>',
 "wheel":'<circle cx="9" cy="9" r="6"/><circle cx="9" cy="9" r="1.5"/><path d="M9 1.5v15M1.5 9h15"/>',
 "hydraulic":'<rect x="2" y="7" width="10" height="4" rx="2"/><path d="M12 9h4M5 7V5"/>',
 "deck":'<rect x="2.5" y="4" width="13" height="10" rx="1.5"/><path d="M5 7h0M8 7h0M11 7h0M5 10h0M8 10h0M11 10h0" stroke-width="2"/>',
 "fender":'<rect x="6" y="3" width="6" height="12" rx="3"/><path d="M9 1v2M6 9h6"/>',
 "hook":'<path d="M3 15 13 5"/><path d="M13 5c2-1 3 1 2 2"/>',
 "anchor":'<circle cx="9" cy="3.5" r="1.5"/><path d="M9 5v10M4 11c0 3 2.5 4 5 4s5-1 5-4M6 8h6"/>',
 "clamp":'<circle cx="8" cy="9" r="5"/><rect x="12" y="7" width="4" height="4" rx="1"/>',
 "jacket":'<circle cx="9" cy="9" r="6"/><circle cx="9" cy="9" r="3"/>',
}
ICONS = {k: f'<svg viewBox="0 0 18 18" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round" >{v}</svg>' for k, v in ICONS.items()}

ITEMS = [
 ["Max-Prop feathering propellers","Propulsion","Automatic feathering props that cut drag under sail.","prop"],
 ["Max-Prop reconditioning","Propulsion","Service for existing Max-Prop propellers.","wrench"],
 ["R&D Marine engine mounts","Propulsion","Engine mounts from R&D Marine.","mount"],
 ["R&D Marine shaft couplings","Propulsion","Couplings between engine and shaft.","coupling"],
 ["Jefa rudders","Steering","Rudders from Jefa.","rudder"],
 ["Jefa bearings, steering and autopilots","Steering","Bearings, steering systems and autopilots.","wheel"],
 ["Lecomble & Schmitt","Steering","Hydraulic steering and autopilot drives.","hydraulic"],
 ["KiwiGrip non-skid","Deck","Non-skid deck coating you roll on yourself.","deck"],
 ["Fendertex textile fenders","Deck","Fabric fenders and accessories.","fender"],
 ["Revolve boat hook","Deck","A rollable boat hook that stows small.","hook"],
 ["Floor anchors","Deck","Floor anchors from the PYI range.","anchor"],
 ["316L hose clamps","Plumbing","Marine-grade stainless hose clamps.","clamp"],
 ["Clamp Jacket","Plumbing","Hose covers for clamps.","jacket"],
]
CATS = ["All","Propulsion","Steering","Deck","Plumbing"]

f1, f2, f3 = figs()
BODY = f"""
<section class="hero" id="top">
  <div class="glow" aria-hidden="true"></div>
  <div class="wrap">
    <div class="htop rv">
      <div>
        <h1><span class="gt">Marine gear that performs.</span> <span class="m">Supplied to sailors since 1981.</span></h1>
        <p class="sub">Feathering propellers, steering systems and deck hardware from Lynnwood, Washington and Fr&eacute;jus, France. Plus an in-house CNC shop.</p>
        <div class="cta"><a class="btn" href="#products">Find your part <span class="ar" aria-hidden="true">&rarr;</span></a><a class="btn sec" href="#machine">CNC machining</a></div>
      </div>
      <a class="newlink" href="#feather"><b>See it work</b> How a feathering prop cuts drag <span aria-hidden="true">&rarr;</span></a>
    </div>
    <div class="shotwrap rv">
      <div class="window">
        <div class="bar"><span class="dots"><i></i><i></i><i></i></span><span class="url">pyiinc.com/products</span></div>
        <div class="app">
          <div class="side"><div class="ws"><i></i>PYI Products</div>
            <span class="on">Propulsion <small>4</small></span><span>Steering <small>3</small></span><span>Deck <small>4</small></span><span>Plumbing <small>2</small></span><span>Machine shop</span><span>Support</span></div>
          <div class="mid"><div class="h"><span>Propulsion</span><span>4 lines</span></div>
            <div class="r on"><i class="f"></i><span>Max-Prop feathering propellers</span><em>Store</em></div>
            <div class="r"><i></i><span>Max-Prop reconditioning</span><em>Service</em></div>
            <div class="r"><i></i><span>R&amp;D Marine engine mounts</span><em>Store</em></div>
            <div class="r"><i></i><span>R&amp;D Marine shaft couplings</span><em>Store</em></div>
          </div>
          <div class="det"><h4>Max-Prop feathering propellers</h4>
            <div class="props"><span>System</span><b>Propulsion</b><span>Type</span><b>Automatic feathering</b><span>Service</span><b>Reconditioning</b><span>Docs</span><span><span class="chipx"><i></i>Manuals</span> <span class="chipx"><i></i>Videos</span></span></div>
            <div class="act"><span>Specs, sizing help and install videos on one page.</span><span>Order in the store, or send yours in for service.</span></div>
          </div>
        </div>
      </div>
    </div>
    <p class="samp">Sample product screen.</p>
  </div>
</section>

<section class="logos" aria-label="Brands we carry"><div class="wrap">
  <span>Max-Prop</span><span>KiwiGrip</span><span>Fendertex</span><span>Jefa</span><span>Lecomble &amp; Schmitt</span><span>R&amp;D Marine</span><span>Revolve</span>
</div></section>

<section class="band"><div class="wrap">
  <h2 class="rv">Everything below the waterline. <span class="m">And plenty above it.</span></h2>
  <div class="bento">
    <div class="cell tint rv" style="--c:var(--c1)">{f1}<h3>Propulsion</h3><p>Max-Prop feathering propellers, engine mounts and shaft couplings.</p></div>
    <div class="cell tint rv" style="--c:var(--c2)">{f2}<h3>Steering</h3><p>Jefa rudders and bearings, plus Lecomble &amp; Schmitt hydraulic steering.</p></div>
    <div class="cell tint rv" style="--c:var(--c3)">{f3}<h3>In-house CNC</h3><p>Machining for aerospace, marine, industrial and medical customers.</p></div>
  </div>
  <div class="stats rv"><div><strong>1981</strong><span>In business since</span></div><div><strong>3 offices</strong><span>USA, France, UK</span></div><div><strong>4 sectors</strong><span>Served by the CNC shop</span></div><div><strong class="nowrap">7:30&ndash;4:30</strong><span>Mon&ndash;Fri, Pacific time</span></div></div>
</div></section>

<section class="band feather" id="feather"><div class="wrap split">
  <div class="rv">
    <span class="kicker">HOW IT WORKS</span>
    <h2>Drive when motoring. <span class="m">Feather when sailing.</span></h2>
    <p style="color:var(--mute);margin-top:16px;max-width:44ch">A feathering propeller turns its blades edge-on to the water under sail, so it drags less. Switch modes to see it.</p>
    <div class="seg" data-toggle role="group" aria-label="Propeller mode"><button type="button" aria-pressed="true" data-m="motor">Motoring</button><button type="button" aria-pressed="false" data-m="sail">Sailing</button></div>
  </div>
  <div class="stage spin rv" id="stage">{prop_svg()}<p class="cap" id="cap" data-toggle-target aria-live="polite"><i></i>Motoring: the blades open and drive the boat.</p></div>
</div></section>

<section class="band" id="products" style="padding-top:0"><div class="wrap">
  <div class="head rv"><div><h2>Find the right part, fast.</h2><p>Filter by system or search by name. Each product would open specs, sizing help, manuals and the store.</p></div></div>
  <div class="tools rv"><div class="chips" id="chips" role="group" aria-label="Filter by system"></div>
    <label class="search">{SEARCH_ICON}<input id="q" type="search" placeholder="Search prop, rudder, fender" aria-label="Search products" autocomplete="off"></label></div>
  <div class="list" id="grid" data-grid></div>
  <p class="empty" id="empty">No match. Try "steering" or "deck".</p>
</div></section>

<section class="band" id="machine" style="padding-top:0"><div class="wrap split">
  <div class="rv"><span class="kicker">MACHINE SHOP</span><h2>Our CNC shop <span class="m">makes your parts too.</span></h2>
    <p style="color:var(--mute);margin-top:16px">The same shop that supports PYI's marine lines takes outside work, from one-off prototypes to production runs.</p>
    <div class="sectors"><span>Aerospace</span><span>Marine</span><span>Industrial</span><span>Medical</span></div>
    <a class="btn" href="#contact">Send drawings for a quote <span class="ar" aria-hidden="true">&rarr;</span></a></div>
  <div class="stage rv" style="aspect-ratio:4/3"><svg viewBox="0 0 400 300" aria-hidden="true">
    <defs><pattern id="gp" width="20" height="20" patternUnits="userSpaceOnUse"><path d="M20 0H0V20" fill="none" stroke="rgba(255,255,255,.05)"/></pattern></defs>
    <linearGradient id="cg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2dd4bf"/><stop offset="1" stop-color="#5aa2ff"/></linearGradient><rect width="400" height="300" fill="url(#gp)"/>
    <path class="draw" d="M80 90Q80 70 100 70H300Q320 70 320 90V210Q320 230 300 230H100Q80 230 80 210ZM110 150A35 35 0 1 0 180 150A35 35 0 1 0 110 150M220 150A35 35 0 1 0 290 150A35 35 0 1 0 220 150" fill="none" stroke="url(#cg)" stroke-width="2"/>
    <g stroke="#5f646d" fill="#5f646d" font-family="ui-monospace,Menlo,monospace" font-size="13"><path d="M80 256H320M80 250V262M320 250V262"/><text x="200" y="282" text-anchor="middle" stroke="none">TO YOUR DRAWING</text></g></svg></div>
</div></section>

<section class="band" id="support" style="padding-top:0"><div class="wrap">
  <h2 class="rv">Support that keeps you sailing.</h2>
  <div class="cards3">
    <div class="panel rv"><span class="kicker">SERVICE</span><h3>Max-Prop reconditioning</h3><p>Send your prop in for service.</p></div>
    <div class="panel rv"><span class="kicker">LEARN</span><h3>Videos and downloads</h3><p>Install videos and manuals for each line.</p></div>
    <div class="panel rv"><span class="kicker">STORE</span><h3>Order online</h3><p>Order parts from the PYI store any time.</p></div>
  </div>
</div></section>

<section class="band" id="contact" style="padding-top:0"><div class="wrap">
  <h2 class="rv">Talk to PYI. <span class="m">On either side of the Atlantic.</span></h2>
  <div class="cards3">
    <div class="panel rv"><span class="kicker">USA &middot; HEADQUARTERS</span><p><strong>12532 Beverly Park Road</strong></p><p>Lynnwood, WA 98087</p><p class="nowrap">425-355-3669</p><p class="nowrap">Toll free 800-523-7558</p><p>info@pyiinc.com</p></div>
    <div class="panel rv"><span class="kicker">EUROPE &middot; HEADQUARTERS</span><p><strong>Z.I. du Capitou, 85 rue Louis L&eacute;pine</strong></p><p>83600 Fr&eacute;jus, France</p><p class="nowrap">+33 4 94 53 27 70</p></div>
    <div class="panel rv"><span class="kicker">UK OFFICE</span><p><strong>By phone</strong></p><p class="nowrap">+44 (0) 7393 556751</p></div>
  </div>
  <div class="note rv"><h3>What this concept changes</h3><ul>
    <li>The "Email us" link on the current site points nowhere (<span class="nowrap">mailto:#</span>). Here every contact route works.</li>
    <li>Menu items that lead to "#" become real pages for Products, Services and Support.</li>
    <li>Search and filters across every product line, built for a phone at the dock.</li>
    <li>Fixed image labels, one domain, and https everywhere, which also helps search ranking.</li></ul></div>
</div></section>

<section class="band final"><div class="glow" aria-hidden="true"></div><div class="wrap">
  <h2 class="rv" style="max-width:18ch">Ready for the season? <span class="m">Find your part or talk to us.</span></h2>
  <div class="rv" style="display:flex;gap:10px;flex-wrap:wrap"><a class="btn" href="#products">Find your part <span class="ar" aria-hidden="true">&rarr;</span></a><a class="btn sec" href="#contact">Contact</a></div>
</div></section>

<footer><div class="wrap">
  <div><a class="logo" href="#top" style="margin-bottom:10px">{LOGO}<span>PYI Inc.</span></a><p style="max-width:30ch">Marine equipment since 1981. Lynnwood, Washington and Fr&eacute;jus, France.</p></div>
  <div><h4>Products</h4><a href="#products">Propulsion</a><a href="#products">Steering</a><a href="#products">Deck</a><a href="#products">Plumbing</a></div>
  <div><h4>Services</h4><a href="#machine">CNC machining</a><a href="#support">Reconditioning</a><a href="#support">Downloads</a></div>
  <div><h4>Contact</h4><a href="#contact">425-355-3669</a><a href="#contact">info@pyiinc.com</a></div>
  <div class="legal"><span>Prototype by Sandeep Ravindran. Not affiliated with PYI Inc. Product names belong to their owners.</span><span>Concept, not live</span></div>
</div></footer>
"""

SCRIPT = f"""
catalogue({json.dumps(ITEMS)},{json.dumps(CATS)},{json.dumps(ICONS)},"#products");
{{const stage=$('#stage'),cap=$('#cap');
toggle('[data-toggle]',(i,b)=>{{const sail=b.dataset.m==='sail';stage.classList.toggle('spin',!sail);stage.classList.toggle('feather',sail);
 cap.innerHTML='<i></i>'+(sail?'Sailing: the blades feather edge-on to cut drag.':'Motoring: the blades open and drive the boat.');}});}}
"""

PROTO = '<b>Prototype concept.</b> Not the official PYI Inc. website. Unofficial redesign by Sandeep Ravindran, independent IT consultant, built from public information on pyiinc.com. Demo only.'

def build():
    return page(title="PYI Marine Concept", theme_css=THEME, extra_css=CSS, proto_html=PROTO, logo_svg=LOGO, name="PYI Inc.",
                sub_name="", links=[("Products","products"),("Machine shop","machine"),("Support","support"),("Contact","contact")],
                cta=("Shop the store","products"), body=BODY, script=SCRIPT)

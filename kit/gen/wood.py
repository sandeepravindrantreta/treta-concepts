import json
from base import page, box, line3, fig, P, esc, steps_fig

THEME = """
:root{color-scheme:light dark;
--bg:light-dark(#ffffff,#0f0c0a);--ink:light-dark(#1c130c,#f4ece4);--mute:light-dark(#5f5146,#b4a596);--mute2:light-dark(#a29282,#7a6c5f);
--line:light-dark(rgba(28,19,12,.09),rgba(255,255,255,.08));--line2:light-dark(rgba(28,19,12,.18),rgba(255,255,255,.16));
--card:light-dark(#ffffff,#15110e);--hover:light-dark(rgba(28,19,12,.045),rgba(255,255,255,.05));
--btn:light-dark(#1c130c,#f4ece4);--btnInk:light-dark(#ffffff,#1c130c);--glow:rgba(194,97,31,.25);--accent:light-dark(#b5561a,#f0a565);
--win:light-dark(#ffffff,#15110e);--winBar:light-dark(#faf7f3,#1a1511);--protoBg:#1c130c;--protoInk:#e9dfd4;
--figInk:light-dark(#4a3424,#d7b999);--figFace:light-dark(rgba(181,86,26,.035),rgba(240,165,101,.05))}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
"""

CSS = r"""
.mesh{position:absolute;z-index:0;top:-30%;right:-15%;width:70%;height:150%;transform:skewY(-12deg);transform-origin:100% 0;
 background:radial-gradient(40% 50% at 25% 30%,#f6d79c 0,transparent 70%),radial-gradient(45% 55% at 75% 25%,#e2823e 0,transparent 70%),radial-gradient(50% 60% at 55% 75%,#8a5230 0,transparent 70%),radial-gradient(40% 50% at 90% 80%,#6f9fc4 0,transparent 70%),radial-gradient(50% 50% at 30% 90%,#f0b26a 0,transparent 70%),#f7e6cc;
 background-size:160% 160%;animation:mesh 16s ease-in-out infinite alternate;opacity:.95;
 -webkit-mask-image:linear-gradient(90deg,transparent,#000 35%),linear-gradient(0deg,transparent,#000 30%);-webkit-mask-composite:source-in;mask-image:linear-gradient(90deg,transparent,#000 35%),linear-gradient(0deg,transparent,#000 30%);mask-composite:intersect}
:root[data-theme=dark] .mesh{opacity:.5}
@media(prefers-color-scheme:dark){:root:not([data-theme=light]) .mesh{opacity:.5}}
@keyframes mesh{0%{background-position:0% 0%}50%{background-position:100% 30%}100%{background-position:40% 100%}}
.hgrid{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.05fr);gap:clamp(28px,4vw,56px);align-items:center}
.qapp{display:grid;grid-template-columns:170px minmax(0,1fr);min-height:360px;font-size:14px}
.qapp .nav2{border-right:1px solid var(--line);padding:16px 10px;display:flex;flex-direction:column;gap:2px;background:var(--winBar)}
.qapp .nav2 span{padding:7px 10px;border-radius:7px;color:var(--mute);font-size:13px}
.qapp .nav2 span.on{background:var(--card);color:var(--ink);box-shadow:0 1px 0 var(--line2)}
.qapp .main{padding:20px;display:flex;flex-direction:column;gap:14px}
.qapp h4{margin:0;font-size:20px;font-weight:600;letter-spacing:-.02em}
.fld{display:grid;grid-template-columns:110px minmax(0,1fr);gap:8px 14px;color:var(--mute);font-size:13px}
.fld b{color:var(--ink);font-weight:500}
.prog2{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:6px}
.prog2 div{font-size:13px;color:var(--mute)}
.prog2 div i{display:block;height:4px;border-radius:999px;background:var(--line2);margin-bottom:6px}
.prog2 div.done i{background:var(--accent)}
.prog2 div.now i{background:linear-gradient(90deg,var(--accent) 50%,var(--line2) 50%)}
.prog2 div.done,.prog2 div.now{color:var(--ink)}
.drawing{position:relative;border:1px solid var(--line);border-radius:12px;height:120px;background:repeating-linear-gradient(0deg,transparent 0 15px,var(--line) 15px 16px),repeating-linear-gradient(90deg,transparent 0 15px,var(--line) 15px 16px)}
.drawing svg{position:absolute;inset:0;width:100%;height:100%}
.float{position:absolute;right:-14px;bottom:-22px;background:var(--card);border:1px solid var(--line2);border-radius:12px;padding:10px 14px;font-size:13px;box-shadow:0 18px 40px -12px rgba(0,0,0,.25);display:flex;gap:10px;align-items:center}
.float i{width:8px;height:8px;border-radius:50%;background:var(--accent);box-shadow:0 0 0 4px rgba(181,86,26,.18)}
.eighty{display:grid;grid-template-columns:auto minmax(0,1fr);gap:clamp(24px,5vw,72px);align-items:center}
.big{font-size:clamp(120px,18vw,240px);font-weight:600;letter-spacing:-.07em;line-height:.8;background:linear-gradient(180deg,var(--ink) 30%,var(--accent));-webkit-background-clip:text;background-clip:text;color:transparent;font-variant-numeric:tabular-nums}
.tl{position:relative;height:2px;background:var(--line2);margin:24px 0 10px}
.tl i{position:absolute;inset:0 auto 0 0;width:0;background:var(--accent);transition:width 2s cubic-bezier(.2,.7,.2,1)}
.in .tl i{width:100%}
.tl::before,.tl::after{content:"";position:absolute;top:-4px;width:10px;height:10px;border-radius:50%;background:var(--accent)}
.tl::before{left:-2px}.tl::after{right:-2px}
.ends{display:flex;justify-content:space-between;font-weight:600;font-size:14px}
.stepview{display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr);gap:20px;align-items:center}
.stepview svg{width:100%;height:auto}
.stepview .ln{stroke:var(--figInk);stroke-width:1;fill:none}.stepview .face{fill:var(--figFace)}.stepview .acc{stroke:var(--accent);stroke-width:1.5;fill:none}.stepview .hid{stroke:var(--figInk);stroke-dasharray:2 3;opacity:.4;fill:none}
form{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:22px;display:grid;gap:14px}
.prog{display:flex;gap:6px}.prog i{flex:1;height:4px;border-radius:999px;background:var(--line2)}.prog i.on{background:var(--accent)}
fieldset{border:0;padding:0;margin:0;display:none;gap:12px}fieldset.on{display:grid}
legend{font-weight:600;font-size:20px;letter-spacing:-.02em;margin-bottom:6px}
.opts{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}
.opts label{display:flex;align-items:center;gap:10px;border:1px solid var(--line2);border-radius:10px;padding:10px 12px;min-height:48px;cursor:pointer;font-size:15px}
.opts label:has(input:checked){border-color:var(--accent);box-shadow:0 0 0 1px var(--accent) inset}
.opts input{width:18px;height:18px;accent-color:var(--accent)}
.field{display:grid;gap:6px}.field label{font-weight:500;font-size:14px}
.field input,.field select,.field textarea{font:16px Inter,system-ui,sans-serif;padding:10px 12px;min-height:46px;border:1px solid var(--line2);border-radius:10px;background:var(--bg);color:inherit}
.frow{display:flex;gap:10px;justify-content:space-between;flex-wrap:wrap}
.msg{display:none;background:var(--hover);border:1px solid var(--line2);border-radius:10px;padding:12px 14px;font-size:14px}
.msg.on{display:block}
.final .mesh{top:-60%;right:-10%;width:60%;height:220%}
@media(max-width:960px){.hgrid,.eighty,.stepview{grid-template-columns:minmax(0,1fr)}.mesh{width:120%;right:-40%;top:20%;height:110%}}
@media(max-width:600px){.qapp{grid-template-columns:minmax(0,1fr)}.qapp .nav2{display:none}.opts{grid-template-columns:minmax(0,1fr)}.float{right:8px}}
"""

LOGO = '<svg viewBox="0 0 26 26" aria-hidden="true"><rect width="26" height="26" rx="7" fill="#1c130c"/><path d="M6 8l3.2 10L13 10l3.8 8L20 8" stroke="#f0b26a" stroke-width="2" fill="none" stroke-linejoin="round"/></svg>'

def wrap_fig(ox=150, oy=150, k=1.0):
    s = box(0,0,0,150,60,70,ox,oy,k, hidden=True) + box(-6,-6,70,162,72,5,ox,oy,k)
    for x in (12, 56, 100):
        a, b = P(x,60,14,ox,oy,k), P(x+38,60,14,ox,oy,k)
        c, d = P(x+38,60,56,ox,oy,k), P(x,60,56,ox,oy,k)
        s += f'<polygon points="{a[0]:.1f},{a[1]:.1f} {b[0]:.1f},{b[1]:.1f} {c[0]:.1f},{c[1]:.1f} {d[0]:.1f},{d[1]:.1f}" class="acc"/>'
    return s

def figs():
    o = (160, 120)
    f1 = box(0,0,0,140,140,0,*o) + "".join(line3((i,0,0),(i,140,0),*o,cls="hid") for i in range(20,140,20)) + \
         "".join(line3((0,i,0),(140,i,0),*o,cls="hid") for i in range(20,140,20)) + box(30,30,0,60,40,40,*o) + \
         line3((30,-14,0),(90,-14,0),*o,cls="acc") + line3((30,-20,0),(30,-8,0),*o,cls="acc") + line3((90,-20,0),(90,-8,0),*o,cls="acc")
    f2 = steps_fig(7, 150, 150)
    f3 = wrap_fig(150, 135, .85)
    return [fig(f1,"FIG 0.1"), fig(f2,"FIG 0.2"), fig(f3,"FIG 0.3")]

ICONS = {
 "wrap":'<path d="M2 7l7-3 7 3-7 3Z"/><path d="M2 7v5l7 3 7-3V7"/>',
 "display":'<rect x="3" y="2" width="12" height="14" rx="1"/><path d="M3 7h12M3 11h12"/>',
 "cab":'<rect x="2.5" y="3" width="13" height="12" rx="1"/><path d="M9 3v12M7.5 9h0M10.5 9h0" stroke-width="2"/>',
 "room":'<path d="M2 15V4h14v11"/><path d="M5 15v-5h4v5M11 15V8h3v7"/>',
 "desk":'<path d="M2 7h14M3 7v8M11 7v8h4V7"/><path d="M11 11h4"/>',
 "lounge":'<rect x="2" y="8" width="14" height="5" rx="1.5"/><path d="M4 13v2M14 13v2M4 8V6h10v2"/>',
 "custom":'<rect x="3" y="3" width="12" height="12" rx="1" stroke-dasharray="2 2"/><path d="M6 12l3-6 3 6Z"/>',
}
ICONS = {k: f'<svg viewBox="0 0 18 18" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round" style="color:var(--accent)">{v}</svg>' for k, v in ICONS.items()}

ITEMS = [
 ["Cash wraps","Retail","Checkout counters built to fit the store and the brand.","wrap"],
 ["Retail displays and furniture","Retail","Fixtures that hold product and pull shoppers in.","display"],
 ["Cabinets","Interiors","Casework for stores, offices and back of house.","cab"],
 ["Commercial interiors","Interiors","Complete fit-outs, from millwork to finishing.","room"],
 ["Office furniture","Office","Desks, storage and reception pieces.","desk"],
 ["Break rooms and lounges","Office","Built-ins for staff spaces.","lounge"],
 ["Custom pieces","Custom","One-off pieces made to your drawing.","custom"],
]
CATS = ["All","Retail","Office","Interiors","Custom"]

f1, f2, f3 = figs()
STEPS = [
 ["Design","Shop drawings from your plans.", box(0,0,0,140,140,0,150,90) + box(30,30,0,70,50,50,150,90) + line3((30,-14,0),(100,-14,0),150,90,cls="acc")],
 ["Machine","Parts cut and shaped on our own machinery.", steps_fig(6,150,140)],
 ["Finish","Finishing done in the same shop.", wrap_fig(150,130,.8)],
 ["Deliver","Finished pieces, ready for your space.", box(0,0,0,150,80,70,140,120,hidden=True) + box(160,0,0,50,80,50,140,120)],
]
STEPS_JS = [[s[0], s[1], f'<svg viewBox="0 0 320 240" aria-hidden="true">{s[2]}</svg>'] for s in STEPS]

BODY = f"""
<section class="hero" id="top">
  <div class="mesh" aria-hidden="true"></div>
  <div class="wrap hgrid">
    <div class="rv">
      <a class="pill" href="#story"><b>80 years</b> Family owned since 1946 <span aria-hidden="true">&rarr;</span></a>
      <h1 style="margin-top:22px">Fixtures and millwork, built to last. <span class="m">Made in Philadelphia since 1946.</span></h1>
      <p class="sub">Cash wraps, retail displays, cabinets, office furniture and complete commercial interiors. Designed, machined and finished in one family-owned shop.</p>
      <div class="cta"><a class="btn" href="#quote">Request a quote <span class="ar" aria-hidden="true">&rarr;</span></a><a class="btn sec" href="#work">See what we build</a></div>
    </div>
    <div class="shot rv" style="margin-top:0">
      <div class="window">
        <div class="bar"><span class="dots"><i></i><i></i><i></i></span><span class="url">New site / Request a quote</span></div>
        <div class="qapp">
          <div class="nav2"><span class="on">New request</span><span>Project gallery</span><span>Capabilities</span><span>Contact</span></div>
          <div class="main">
            <h4>Cash wraps for a new store</h4>
            <div class="fld"><span>Product line</span><b>Cash wraps</b><span>Quantity</span><b>Sample entry</b><span>Finish</span><b>To your spec</b></div>
            <div class="drawing"><svg viewBox="0 0 320 120" aria-hidden="true" style="color:var(--figInk)"><g style="--figInk:currentColor">{wrap_fig(110,62,.55).replace('class="face"','fill="none"').replace('class="ln"','stroke="currentColor" fill="none"').replace('class="acc"','stroke="#b5561a" fill="none"').replace('class="hid"','stroke="currentColor" stroke-dasharray="2 3" opacity=".4" fill="none"')}</g></svg></div>
            <div class="prog2"><div class="done"><i></i>Design</div><div class="now"><i></i>Machine</div><div><i></i>Finish</div><div><i></i>Deliver</div></div>
          </div>
        </div>
      </div>
      <div class="float"><i></i>Designed, machined and finished in one shop</div>
    </div>
  </div>
</section>
<p class="wrap samp" style="text-align:right">Sample quote screen.</p>

<section class="logos" aria-label="What we build"><div class="wrap">
  <span>Cash wraps</span><span>Retail displays</span><span>Cabinets</span><span>Commercial interiors</span><span>Office furniture</span><span>Break rooms</span>
</div></section>

<section class="band"><div class="wrap">
  <h2 class="rv">One shop, start to finish. <span class="m">Design, machine, finish.</span></h2>
  <div class="bento">
    <div class="cell rv">{f1}<h3>Design</h3><p>Shop drawings from your plans, before a single cut.</p></div>
    <div class="cell rv">{f2}<h3>Machine</h3><p>Parts cut and shaped on our own machinery.</p></div>
    <div class="cell rv">{f3}<h3>Finish</h3><p>Fixtures, millwork and finishing under one roof.</p></div>
  </div>
  <div class="stats rv"><div><strong>1946</strong><span>Founded in Philadelphia</span></div><div><strong>80 years</strong><span>Family owned</span></div><div><strong>7</strong><span>Product lines</span></div><div><strong>1 shop</strong><span>Design to finish</span></div></div>
</div></section>

<section class="band" id="story" style="padding-top:0"><div class="wrap eighty rv">
  <div class="big" id="count" aria-label="80 years">80</div>
  <div>
    <span class="kicker">SINCE 1946</span>
    <h2>Eighty years of <span class="m">keeping one promise.</span></h2>
    <div class="tl"><i></i></div><div class="ends"><span>1946</span><span>2026</span></div>
    <p style="color:var(--mute);margin-top:18px;font-size:17px">Andrew Jacoby Sr. founded Woodcraft Products in 1946, after returning from the Second World War. It has stayed family owned and operated ever since, with the same goal: a quality product, and a satisfied customer.</p>
  </div>
</div></section>

<section class="band" id="work" style="padding-top:0"><div class="wrap">
  <div class="head rv"><div><h2>What we build.</h2><p>Each line would open a gallery of finished projects, with materials, finishes and lead times.</p></div></div>
  <div class="tools rv"><div class="chips" id="chips" role="group" aria-label="Filter by space"></div></div>
  <div class="list" id="grid" data-grid></div>
  <p class="empty" id="empty">Nothing in this group yet.</p>
</div></section>

<section class="band" id="process" style="background:var(--hover)"><div class="wrap">
  <div class="split">
    <div class="rv"><span class="kicker">HOW WE WORK</span><h2>Design to delivery, <span class="m">under one roof.</span></h2>
      <div class="seg" data-toggle role="group" aria-label="Process step"><button type="button" aria-pressed="true">Design</button><button type="button" aria-pressed="false">Machine</button><button type="button" aria-pressed="false">Finish</button><button type="button" aria-pressed="false">Deliver</button></div></div>
    <div class="panel stepview rv" id="stepview" data-toggle-target aria-live="polite"></div>
  </div>
</div></section>

<section class="band" id="quote"><div class="wrap split" style="align-items:start">
  <div class="rv"><span class="kicker">START A PROJECT</span><h2>Tell us what to build. <span class="m">Or call the shop.</span></h2>
    <div class="cards3" style="grid-template-columns:minmax(0,1fr) minmax(0,1fr);margin-top:28px">
      <div class="panel"><span class="kicker">SHOP</span><p><strong>4057 G Street</strong></p><p>Philadelphia, PA 19124</p></div>
      <div class="panel"><span class="kicker">PHONE</span><p><strong class="nowrap">215-426-6123</strong></p><p class="nowrap">Fax 215-426-8366</p></div>
    </div></div>
  <form id="qf" class="rv" novalidate>
    <div class="prog" aria-hidden="true"><i class="on"></i><i></i><i></i></div>
    <fieldset class="on"><legend>What are we building?</legend><div class="opts" id="types"></div></fieldset>
    <fieldset><legend>Size and timing</legend>
      <div class="field"><label for="qty">How many pieces or locations?</label><input id="qty" placeholder="e.g. 1 store, 12 cash wraps"></div>
      <div class="field"><label for="when">When do you need it?</label><select id="when"><option>Not sure yet</option><option>Within 1 month</option><option>1 to 3 months</option><option>3+ months</option></select></div></fieldset>
    <fieldset><legend>How do we reach you?</legend>
      <div class="field"><label for="nm">Name</label><input id="nm" autocomplete="off"></div>
      <div class="field"><label for="co">Company</label><input id="co" autocomplete="off"></div>
      <div class="field"><label for="ms">Anything else?</label><textarea id="ms" rows="3"></textarea></div></fieldset>
    <p class="msg" id="msg" data-form-msg>Prototype: this form doesn't send anything. On the live site it would go straight to the shop's inbox.</p>
    <div class="frow"><button type="button" class="btn sec" id="back">Back</button><button type="button" class="btn" id="next">Next <span class="ar" aria-hidden="true">&rarr;</span></button><button type="submit" class="btn" id="send" hidden>Send request</button></div>
  </form>
</div>
<div class="wrap"><div class="note rv"><h3>What this concept changes</h3><ul>
  <li>The current site still says "over 71 years". In 2026 it is 80, and this version says so.</li>
  <li>Leftover template text ("Embedded Files", "Report abuse", a stray link code in the heading) is gone.</li>
  <li>A real quote request and project gallery, so buyers can judge the work before they call.</li>
  <li>Your own domain and a business email address, in place of a free Google Sites link.</li></ul></div></div>
</section>

<section class="band final"><div class="mesh" aria-hidden="true"></div><div class="wrap">
  <h2 class="rv" style="max-width:18ch">Planning a store or office fit-out? <span class="m">Let's talk.</span></h2>
  <div class="rv" style="display:flex;gap:10px;flex-wrap:wrap"><a class="btn" href="#quote">Request a quote <span class="ar" aria-hidden="true">&rarr;</span></a><a class="btn sec" href="#work">See what we build</a></div>
</div></section>

<footer><div class="wrap">
  <div><a class="logo" href="#top" style="margin-bottom:10px">{LOGO}<span>Woodcraft Products</span></a><p style="max-width:30ch">Commercial fixtures and millwork. Philadelphia, since 1946.</p></div>
  <div><h4>What we build</h4><a href="#work">Cash wraps</a><a href="#work">Retail displays</a><a href="#work">Cabinets</a><a href="#work">Office furniture</a></div>
  <div><h4>Company</h4><a href="#story">Since 1946</a><a href="#process">How we work</a><a href="#quote">Request a quote</a></div>
  <div><h4>Contact</h4><a href="#quote">215-426-6123</a><a href="#quote">4057 G Street, Philadelphia</a></div>
  <div class="legal"><span>Prototype by Sandeep Ravindran. Not affiliated with Woodcraft Products Co., Inc.</span><span>Concept, not live</span></div>
</div></footer>
"""

SCRIPT = f"""
catalogue({json.dumps(ITEMS)},{json.dumps(CATS)},{json.dumps(ICONS)},"#quote");
const ST={json.dumps(STEPS_JS)};
toggle('[data-toggle]',i=>{{$('#stepview').innerHTML=ST[i][2]+`<div><span class="kicker">STEP ${{i+1}} OF 4</span><h3 style="font-size:22px">${{esc(ST[i][0])}}</h3><p style="color:var(--mute);margin:6px 0 0">${{esc(ST[i][1])}}</p></div>`;}});
$('#types').innerHTML=["Cash wraps","Retail displays","Cabinets","Office furniture","Commercial interior","Something custom"].map((t,i)=>`<label><input type="radio" name="t" value="${{t}}" ${{i===0?'checked':''}}>${{t}}</label>`).join('');
{{let n=0;const sets=[...document.querySelectorAll('#qf fieldset')],bars=[...document.querySelectorAll('.prog i')];
const go=k=>{{n=Math.max(0,Math.min(2,k));sets.forEach((f,j)=>f.classList.toggle('on',j===n));bars.forEach((b,j)=>b.classList.toggle('on',j<=n));$('#back').style.visibility=n?'visible':'hidden';$('#next').hidden=n===2;$('#send').hidden=n!==2;}};
$('#next').addEventListener('click',()=>go(n+1));$('#back').addEventListener('click',()=>go(n-1));
$('#qf').addEventListener('submit',e=>{{e.preventDefault();$('#msg').classList.add('on');}});go(0);}}
{{const c=$('#count');let done=false;const io2=new IntersectionObserver(es=>es.forEach(e=>{{if(e.isIntersecting&&!done&&!RM){{done=true;let v=0;const t=setInterval(()=>{{v+=2;c.textContent=Math.min(v,80);if(v>=80)clearInterval(t);}},22);}}}}),{{threshold:.3}});io2.observe(c);}}
"""

PROTO = "<b>Prototype concept.</b> Not the official Woodcraft Products website. Unofficial redesign by Sandeep Ravindran, independent IT consultant, built from public information on the company's Google Site. Demo only."

def build():
    return page(title="Woodcraft Products Concept", theme_css=THEME, extra_css=CSS, proto_html=PROTO, logo_svg=LOGO,
                name="Woodcraft Products", sub_name="", links=[("What we build","work"),("How we work","process"),("Since 1946","story"),("Contact","quote")],
                cta=("Request a quote","quote"), body=BODY, script=SCRIPT)

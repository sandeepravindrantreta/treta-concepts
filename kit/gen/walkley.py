import json
import b2common
from base import page, SEARCH_ICON
from b2common import img, finish
b2common.RAW = "/home/claude/b3/raw/"

FONT = "https://fonts.googleapis.com/css2?family=Archivo:wght@600;700;800&family=Source+Sans+3:wght@400;600;700&display=swap"

THEME = """
:root{color-scheme:light;--bg:#f7f2e8;--ink:#1b2340;--mute:#4f5670;--mute2:#5a6078;--line:rgba(27,35,64,.11);--line2:rgba(27,35,64,.22);
--card:#fffdf8;--hover:rgba(34,53,122,.05);--btn:#22357a;--btnInk:#fff;--glow:rgba(198,40,40,.25);--accent:#c62828;
--win:#fffdf8;--winBar:#eee6d6;--protoBg:#141a33;--protoInk:#e6e9f5;--figInk:#4f5670;--figFace:rgba(34,53,122,.04);
--c1:#22357a;--c2:#c62828;--c3:#9b5a2a;--c4:#d8b07a;--c5:#2f6b5a}
"""

CSS = r"""
body{font-family:"Source Sans 3",system-ui,sans-serif;font-size:17px}
h1,h2,h3,.logo span{font-family:Archivo,system-ui,sans-serif;letter-spacing:-.015em}
h1,h2{font-weight:800}h3{font-weight:700}
h1 .m,h2 .m{color:var(--c2)}
.logo span{text-transform:uppercase;letter-spacing:.12em;font-weight:800;font-size:15px}
.btn{font-family:Archivo,sans-serif;font-weight:700;border-radius:4px}
.btn.sec{background:transparent;color:var(--ink);border-color:var(--line2)}
.kicker{color:var(--c2);font-family:Archivo,sans-serif;font-weight:700}
/* exploded clog hero */
.ex{position:relative;height:230vh}
.pin{position:sticky;top:64px;height:calc(100vh - 64px);min-height:560px;overflow:hidden;background:radial-gradient(50% 60% at 75% 55%,rgba(216,176,122,.35),transparent 70%)}
.pin .wrap{height:100%;display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr);gap:24px;align-items:center}
.htxt h1{font-size:clamp(36px,4.3vw,60px);line-height:1.03}
.htxt .sub{color:var(--mute);font-size:17px;max-width:44ch;margin-top:18px}
.htxt .cta{display:flex;gap:10px;flex-wrap:wrap;margin-top:24px}
.eyebrow{display:inline-flex;gap:10px;align-items:center;font:700 13px Archivo,sans-serif;letter-spacing:.14em;text-transform:uppercase;color:var(--c1);margin-bottom:16px}
.eyebrow i{width:22px;height:4px;background:var(--c2)}
.clogsvg{width:100%;height:auto;max-height:78vh;display:block}
.lab{font:700 15px Archivo,sans-serif;fill:#1b2340}.lead{stroke:#1b2340;stroke-width:1;stroke-dasharray:3 3}
.hint{font-size:13px;color:var(--mute);text-align:right}
/* photos */
.ph{position:relative;aspect-ratio:4/3;border-radius:6px;overflow:hidden;margin:-8px -8px 14px;background:#e6dcc8}
.ph img{width:100%;height:100%;object-fit:cover;display:block}
.ph .fignum{position:absolute;left:10px;top:10px;border-radius:4px;padding:2px 8px;font:700 13px ui-monospace,Menlo,monospace;color:var(--c1)}
.cell{border-radius:8px}.cell h3{font-size:20px}
.stats strong{font-family:Archivo,sans-serif;color:var(--sc)}
.stats div:nth-child(1){--sc:var(--c1)}.stats div:nth-child(2){--sc:var(--c2)}.stats div:nth-child(3){--sc:var(--c3)}.stats div:nth-child(4){--sc:var(--c5)}
.chips button[aria-pressed=true]{background:var(--c1);border-color:var(--c1);color:#fff}
/* colour picker */
.pickc{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,.9fr);gap:28px;align-items:center}
.swatchbox{background:#fffdf8;border:1px solid var(--line);border-radius:14px;padding:18px}
.seg{flex-wrap:wrap;gap:8px;background:transparent;border:0;padding:0}
.seg button{min-height:44px;border-radius:999px;border:1px solid var(--line2);padding:0 16px 0 10px;display:inline-flex;align-items:center;gap:8px;font-weight:700;background:#fff;color:var(--ink)}
.seg button::before{content:"";width:22px;height:22px;border-radius:50%;background:var(--sw);box-shadow:inset 0 0 0 2px rgba(255,255,255,.5)}
.seg button[aria-pressed=true]{border-color:var(--ink);box-shadow:0 0 0 2px var(--ink)}
.capt{margin-top:14px;color:var(--mute)}.capt b{color:var(--ink)}
/* navy visit band */
.navy{background:linear-gradient(160deg,#141a33,#22357a 65%,#1b2a63);color:#e6e9f5}
.navy h2{color:#fff}.navy h2 .m{color:#ff8a80}.navy p,.navy dd,.navy dt{color:#d5daeb}.navy .kicker{color:#ff8a80}
.navy dl{display:grid;grid-template-columns:auto minmax(0,1fr);gap:8px 18px;margin:18px 0 0}.navy dt{font-weight:700;color:#fff}.navy dd{margin:0}
.how{display:grid;gap:12px}.how div{background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.18);border-radius:10px;padding:14px 16px}
.how b{display:block;font-family:Archivo,sans-serif;color:#fff;margin-bottom:2px}
.pic{border-radius:10px;overflow:hidden;aspect-ratio:4/3}.pic img{width:100%;height:100%;object-fit:cover;display:block}
/* order mockup */
.app{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);font-size:14px}
.app .l{padding:18px;border-right:1px solid var(--line);display:grid;gap:12px;align-content:start}
.app .r{padding:18px;display:grid;gap:10px;align-content:start}
.app .h4{margin:0;font:800 18px Archivo,sans-serif}
.opt{display:flex;flex-wrap:wrap;gap:6px}.opt span{border:1px solid var(--line2);border-radius:4px;padding:6px 10px;font-size:13px;color:var(--mute)}
.opt span.on{border-color:var(--c1);background:var(--c1);color:#fff}
.app small{color:var(--mute);font-size:13px}
.app .row2{display:flex;justify-content:space-between;color:var(--mute)}.app .row2 b{color:var(--ink)}
.app .tot{border-top:1px solid var(--line);padding-top:10px;font-weight:700}
.app .fake{border-radius:4px;background:var(--c2);color:#fff;text-align:center;padding:11px;font-weight:700}
.cards3 .panel{border-top:4px solid var(--c1);border-radius:6px}
.final .wrap{background:linear-gradient(135deg,#141a33,#22357a 55%,#c62828);border-radius:10px;padding-top:48px;padding-bottom:48px}
.final h2{color:#fff}.final h2 .m{color:#ffb4ab}.final .btn{background:#fff;color:var(--ink);border-color:#fff}.final .btn.sec{background:transparent;color:#fff;border-color:rgba(255,255,255,.5)}
.credit{font-size:13px;color:var(--mute2)}
@media(max-width:900px){.ex{height:210vh}.pin .wrap{grid-template-columns:minmax(0,1fr);align-content:center;gap:10px}.htxt h1{font-size:clamp(30px,8vw,42px)}.htxt .sub{font-size:16px;margin-top:10px}.htxt .cta{margin-top:14px}.clogsvg{max-height:42vh}.hint{display:none}.pickc{grid-template-columns:minmax(0,1fr)}}
@media(max-width:600px){.lab{font-size:25px}}
@media(max-height:760px) and (max-width:900px){.htxt .sub{display:none}}
@media(max-width:700px){.app{grid-template-columns:minmax(0,1fr)}.app .r{border-top:1px solid var(--line)}.app .l{border-right:0}}
@media(max-width:600px){footer .wrap>div:first-child{grid-column:1/-1}footer .wrap>div>a{display:flex;align-items:center;min-height:44px}}
@media(prefers-reduced-motion:reduce){.ex{height:auto}.pin{position:relative;top:0;height:auto;min-height:0}.pin .wrap{padding-top:48px;padding-bottom:48px}}
:focus-visible{outline:2px solid var(--c2)!important;outline-offset:2px}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
"""

LOGO = ('<svg viewBox="0 0 28 28" aria-hidden="true"><rect width="28" height="28" rx="4" fill="#22357a"/>'
        '<path d="M5 18.5c0-4 .5-6.5 1.6-7.6 2.6-.6 5.6-.5 7.4.2 1.5 1.3 3 2 4.6 2.2 3 .5 4.4 1.4 4.4 3.2z" fill="#c62828"/><path d="M4.6 18.5h18.6c0 1.6-1 2.7-3 3l-6 .3-2 1H4.6z" fill="#d8b07a"/></svg>')

def clog(pid, color, strap, labels=False):
    lab = ""
    if labels:
        lab = f'''<g id="{pid}L" opacity="0">
  <path class="lead" d="M300 120 L380 70"/><text class="lab" x="386" y="66">Leather upper</text>
  <path class="lead" d="M250 60 L190 24"/><text class="lab" x="60" y="22">Strap and buckle</text>
  <path class="lead" d="M140 338 L96 384"/><text class="lab" x="20" y="402">Wooden sole</text>
  <path class="lead" d="M300 424 L250 452"/><text class="lab" x="20" y="460">Irons, or rubber soling</text></g>'''
    return f'''<svg class="clogsvg" viewBox="0 0 600 480" role="img" aria-label="Side view of a leather clog on a wooden sole{', separating into its parts as you scroll' if labels else ''}">
 <ellipse cx="320" cy="{372 if not labels else 430}" rx="230" ry="12" fill="rgba(27,35,64,.10)"/>
 <g id="{pid}I"><path d="M98 344 L228 344 L228 354 Q163 358 98 354 Z" fill="#4a4f57"/><path d="M270 330 L420 324 C470 322 510 316 532 296 L539 302 C516 326 472 334 420 335 L270 341 Z" fill="#4a4f57"/>
  <g fill="#8a9099">{''.join(f'<circle cx="{x}" cy="349" r="1.8"/>' for x in range(110,226,16))}{''.join(f'<circle cx="{x}" cy="{335-((x-270)*0.04):.1f}" r="1.8"/>' for x in range(285,470,18))}</g></g>
 <g id="{pid}S"><path d="M98 292 L512 280 C530 278 540 270 538 258 C548 268 548 284 532 296 C510 316 470 322 420 324 L270 330 C255 331 245 338 228 344 L98 344 Z" fill="#d8b07a"/>
  <path d="M110 306 L500 296 M110 320 L240 318 M290 316 L470 309" stroke="#b98d55" stroke-width="1.4" fill="none"/></g>
 <g id="{pid}W"><path d="M98 290 L534 276 L534 284 L98 298 Z" fill="#3b2416"/><path d="M106 293 L528 280" stroke="#d8b07a" stroke-width="1" stroke-dasharray="3 4" fill="none"/></g>
 <g id="{pid}U"><path class="up" d="M100 292 C94 240 98 206 110 188 C150 176 200 176 236 184 C262 198 282 212 302 216 C362 224 432 236 490 252 C514 258 532 266 534 278 L100 292 Z" fill="{color}"/>
  <path d="M302 222 C362 230 430 242 486 258" stroke="rgba(255,255,255,.35)" stroke-width="1.2" stroke-dasharray="4 4" fill="none"/>
  <path d="M112 196 C150 186 200 186 230 192" stroke="rgba(255,255,255,.3)" stroke-width="1.2" stroke-dasharray="4 4" fill="none"/></g>
 <g id="{pid}T"><path class="st" d="M226 186 C250 196 270 206 292 214 L286 228 C262 220 242 210 220 200 Z" fill="{strap}"/><rect x="286" y="208" width="15" height="20" rx="2" fill="none" stroke="#c9ccd3" stroke-width="3"/></g>
 {lab}
</svg>'''

ICONS = {
 "clog": '<path d="M2 12c0-4 .5-6 1.5-7 2.5-.5 5-.4 6.5.2 1.4 1.2 2.8 1.8 4.3 2 1.6.3 2.2 1 2.2 2.3z"/><path d="M2 12h14.5c0 1.5-.8 2.3-2.5 2.5H2z"/>',
 "boot": '<path d="M4 2.5h5v7c2 .4 5 1 5 3.5V15H4z"/><path d="M4 12h10"/>',
 "safe": '<path d="M9 2 15 4.5V9c0 3.3-2.6 5.8-6 7-3.4-1.2-6-3.7-6-7V4.5z"/>',
 "gift": '<rect x="3" y="7" width="12" height="8" rx="1"/><path d="M3 10h12M9 7v8M9 7C7 3 4 5 6 7M9 7c2-4 5-2 3 0"/>',
}
ICONS = {k: f'<svg viewBox="0 0 18 18" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round">{v}</svg>' for k, v in ICONS.items()}

ITEMS = [
 ["Men's new style slip-on", "Men's", "Comes further up the instep to hold the foot. Sizes 41-46. &pound;90.00", "clog"],
 ["Men's slip-on with buckle", "Men's", "Adjustable instep strap. Sizes 41-46. &pound;85.00", "clog"],
 ["Men's hand-dyed tooled slip-on", "Men's", "Individually hand dyed and hand tooled. Sizes 41-46. &pound;112.00", "clog"],
 ["Men's sheepskin swivel slip-on", "Men's", "Real sheepskin lining. Strap over the instep or round the back. &pound;110.00", "clog"],
 ["Safety Derby clog", "Safety", "Internal toecap, tested to EN345. Rubber or iron sole and heel. Sizes 6-11. &pound;180.00", "safe"],
 ["Para safety boot clog", "Safety", "Nine or eleven eyelets, ankle support and an internal toecap. Made to order.", "safe"],
 ["Gibson clog", "Shoe & dance", "Shoe clog, made individually to order.", "clog"],
 ["Bar style clog", "Shoe & dance", "Shoe clog, made individually to order.", "clog"],
 ["Dance clog", "Shoe & dance", "Made for dancers, to order.", "clog"],
 ["Traditional hand-dyed tooled clog", "Shoe & dance", "Hand dyed and tooled leather.", "clog"],
 ["Women's clogs", "Women's", "Slip-ons and more, in a range of leathers and colours.", "clog"],
 ["Children's clogs", "Children's", "Clogs for children, made to size.", "clog"],
 ["Boot clogs", "Boots", "Leather boot clogs on wooden soles.", "boot"],
 ["Vegan clogs", "Vegan", "Vegan styles. Ask the clog makers for details.", "clog"],
 ["Clog purses, belts and leather gifts", "Gifts", "Small leather novelties and gift sets.", "gift"],
]
CATS = ["All", "Men's", "Women's", "Children's", "Safety", "Shoe & dance", "Boots", "Vegan", "Gifts"]
COLORS = {"Men's": "#22357a", "Women's": "#a2224a", "Children's": "#2f6b5a", "Safety": "#c62828", "Shoe & dance": "#9b5a2a", "Boots": "#4a4f57", "Vegan": "#3d7a3a", "Gifts": "#7a4a8a"}

SW = [["Black", "#1d1b1a", "#0f0e0d"], ["Pink", "#d9739a", "#b85579"], ["Red", "#b5262b", "#8e1c20"], ["Blue", "#24529a", "#1a3d75"], ["Orange", "#d9731f", "#b05a14"]]

BODY = """
<section class="ex" id="top" aria-label="Introduction">
 <div class="pin"><div class="wrap">
  <div class="htxt rv"><span class="eyebrow"><i></i>Clog makers &middot; Mytholmroyd, West Yorkshire</span>
   <h1>The great British clog, <span class="m">made by hand.</span></h1>
   <p class="sub">Leather uppers on wooden soles, made at the clog shop near Hebden Bridge. Call in, watch them being made, and talk to the clog makers.</p>
   <div class="cta"><a class="btn" href="#styles">See the styles <span class="ar" aria-hidden="true">&rarr;</span></a><a class="btn sec" href="#visit">Visit the shop</a></div></div>
  <div><div id="exsvg">__HEROCLOG__</div><p class="hint">Scroll to take a clog apart.</p></div>
 </div></div>
</section>

<section class="logos" aria-label="Clog styles"><div class="wrap">
 <span>Slip-on clogs</span><span>Boot clogs</span><span>Safety clogs</span><span>Shoe and dance clogs</span><span>Vegan clogs</span><span>Children's clogs</span><span>Clog purses</span>
</div></section>

<section class="band"><div class="wrap">
 <h2 class="rv">Made the way clogs <span class="m">have always been made.</span></h2>
 <div class="bento">
  <div class="cell tint rv" style="--c:var(--c1)"><div class="ph">__IMG1__<span class="fignum">FIG 0.1</span></div><h3>Cut to your size</h3><p>Any clog to any size. If you don't see what you want, just ask.</p></div>
  <div class="cell tint rv" style="--c:var(--c3)"><div class="ph">__IMG2__<span class="fignum">FIG 0.2</span></div><h3>Hand-made in the shop</h3><p>Alan, master clog maker, and Nigel, clog maker, make the clogs. Sue manages and stitches.</p></div>
  <div class="cell tint rv" style="--c:var(--c5)"><div class="ph">__IMG3__<span class="fignum">FIG 0.3</span></div><h3>Natural materials</h3><p>Natural materials that keep feet cool in summer and warm in winter, like natural wool.</p></div>
 </div>
 <div class="stats rv"><div><strong>70</strong><span>Years of trading</span></div><div><strong>EN345</strong><span>Safety clogs tested to</span></div><div><strong>5</strong><span>Leather colours listed</span></div><div><strong>6 wks</strong><span>Up to, for made-to-order clogs</span></div></div>
</div></section>

<section class="band" id="colour" style="padding-top:0"><div class="wrap pickc">
 <div class="rv">__COLCLOG__</div>
 <div class="rv"><span class="kicker">PICK YOUR LEATHER</span>
  <h2>Same clog, <span class="m">your colour.</span></h2>
  <div class="swatchbox" style="margin-top:18px">
   <div class="seg" data-toggle role="group" aria-label="Leather colour">__SWBTN__</div>
   <p class="capt" id="capt" data-toggle-target aria-live="polite"></p></div></div>
</div></section>

<section class="band" id="styles" style="padding-top:0"><div class="wrap">
 <div class="head rv"><div><h2>Every style, <span class="m">one list.</span></h2><p>Filter by type or search. Prices from the current site where listed.</p></div></div>
 <label for="q" class="sr">Search styles</label>
 <div class="tools rv"><div class="chips" id="chips" role="group" aria-label="Filter by type"></div>
  <label class="search">__SEARCH__<input id="q" type="search" placeholder="Search safety, slip-on, boot" aria-label="Search styles" autocomplete="off"></label></div>
 <div class="list" id="grid" data-grid></div>
 <p class="empty" id="empty">No match. Try "boot" or "safety".</p>
</div></section>

<section class="band" id="order" style="padding-top:0"><div class="wrap">
 <div class="head rv"><div><h2>Order a pair <span class="m">without the phone tag.</span></h2><p>Style, size, colour and soling in one simple request. The clog makers confirm and start your pair.</p></div></div>
 <div class="window rv"><div class="bar"><span class="dots"><i></i><i></i><i></i></span><span class="url">clogs.co.uk/order</span></div>
  <div class="app">
   <div class="l"><h3 class="h4">Men's slip-on with buckle</h3>
    <div><small>Size (EU)</small><div class="opt"><span>41</span><span>42</span><span class="on">43</span><span>44</span><span>45</span><span>46</span></div></div>
    <div><small>Colour</small><div class="opt"><span>Black</span><span class="on">Red</span><span>Blue</span><span>Pink</span><span>Orange</span></div></div>
    <div><small>Soling</small><div class="opt"><span class="on">Rubber</span><span>Irons</span></div></div>
   </div>
   <div class="r"><h3 class="h4">Your request</h3>
    <div class="row2"><span>Men's slip-on with buckle</span><b>&pound;85.00</b></div><div class="row2"><span>Made to order</span><b>Clog makers confirm</b></div>
    <div class="row2 tot"><span>Total</span><b>&pound;85.00</b></div><div class="fake" aria-hidden="true">Send request (sample)</div>
   </div>
  </div></div>
 <p class="samp">Sample order screen using a style and price from the current site. Not live.</p>
</div></section>

<section class="band navy" id="visit"><div class="wrap split">
 <div class="rv"><span class="kicker">VISIT THE CLOG SHOP</span>
  <h2>See clogs being made <span class="m">in Mytholmroyd.</span></h2>
  <dl><dt>Monday</dt><dd>Closed</dd><dt>Tue to Thu</dt><dd>10am to 4pm</dd><dt>Friday</dt><dd>10am to 2pm</dd><dt>Saturday</dt><dd>10am to 4pm</dd></dl></div>
 <div class="how rv"><div><b>By car</b>On the A646 Burnley Road. In Mytholmroyd, follow the brown signs for the clog factory.</div><div><b>By rail</b>Less than 10 minutes' walk from Mytholmroyd station.</div><div><b>By bus</b>Buses run between Burnley and Halifax along the A646 about every 30 minutes.</div></div>
</div></section>

<section class="band" id="contact"><div class="wrap">
 <h2 class="rv">Questions about sizes or styles? <span class="m">Just ask.</span></h2>
 <div class="cards3">
  <div class="panel rv"><span class="kicker">THE CLOG SHOP</span><p><strong>Walkley Clogs</strong></p><p>Unit 10, Mount Pleasant Mills, Midgley Road, Mytholmroyd, Hebden Bridge, West Yorkshire, HX7 5LR</p></div>
  <div class="panel rv"><span class="kicker">PHONE</span><p>01422 885757</p></div>
  <div class="panel rv"><span class="kicker">EMAIL</span><p>walkclogs@aol.com</p></div>
 </div>
 <div class="note rv"><h3>What this concept changes</h3><ul>
  <li>Pages ask visitors to "double click the pics for more info", which doesn't work on phones.</li>
  <li>The home page says "Your can visit us", and the safety page offers the "pater work".</li>
  <li>Page addresses have spaces in them (like "about%20us.htm"), which break easily when shared.</li>
  <li>Ordering is by phone or email only. Here a pair can be requested with size, colour and soling chosen.</li></ul></div>
</div></section>

<section class="band final"><div class="wrap">
 <h2 class="rv" style="max-width:18ch">Quite simply, <span class="m">you'll be delighted.</span></h2>
 <div class="rv" style="display:flex;gap:10px;flex-wrap:wrap"><a class="btn" href="#styles">See the styles <span class="ar" aria-hidden="true">&rarr;</span></a><a class="btn sec" href="#visit">Visit</a></div>
</div></section>

<footer><div class="wrap">
 <div><a class="logo" href="#top" style="margin-bottom:10px">__LOGO__<span>Walkley Clogs</span></a><p style="max-width:32ch">Traditional hand-made clogs from Mytholmroyd, near Hebden Bridge.</p></div>
 <div><h4>Clogs</h4><a href="#styles">All styles</a><a href="#colour">Leather colours</a><a href="#order">Order a pair</a></div>
 <div><h4>Visit</h4><a href="#visit">Opening times</a><a href="#visit">How to find us</a></div>
 <div><h4>Contact</h4><a href="#contact">01422 885757</a><a href="#contact">walkclogs@aol.com</a></div>
 <div class="legal"><span>Prototype by Dhruva Sandeep, Treta Partners. Not affiliated with Walkley Clogs.</span><span class="credit">Photos: Cohen Berg, Carter Yocham, Luke, Ian Cylkowski (Unsplash).</span></div>
</div></footer>
"""

EX_JS = r"""
(function(){
const sec=$('#top');const g=id=>document.getElementById(id);const U=g('hU'),T=g('hT'),W=g('hW'),S=g('hS'),I=g('hI'),L=g('hL');if(!U)return;
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;const cl=x=>Math.min(1,Math.max(0,x));
function set(p){const e=p*p*(3-2*p);U.setAttribute('transform',`translate(0 ${-70*e})`);T.setAttribute('transform',`translate(${-30*e} ${-140*e})`);W.setAttribute('transform',`translate(0 ${-26*e})`);
 S.setAttribute('transform',`translate(0 ${18*e})`);I.setAttribute('transform',`translate(0 ${86*e})`);L.setAttribute('opacity',String(cl((p-.45)/.3)));}
function prog(){const r=sec.getBoundingClientRect(),s=r.height-innerHeight;return s>0?cl(-r.top/s*1.25):1;}
if(reduce){set(1);return;}
let cur=0,raf=0;function tick(){const t=prog();cur+=(t-cur)*.15;set(cur);raf=Math.abs(t-cur)>.001?requestAnimationFrame(tick):0;}
set(0);addEventListener('scroll',()=>{if(!raf)raf=requestAnimationFrame(tick);},{passive:true});
})();
"""

SCRIPT = f"""
catalogue({json.dumps(ITEMS)},{json.dumps(CATS)},{json.dumps(ICONS)},"#order",{json.dumps(COLORS)});
{{const A={json.dumps(SW)},cap=$('#capt'),up=document.querySelector('#cU .up'),st=document.querySelector('#cT .st');
toggle('[data-toggle]',(i)=>{{const a=A[i];up.setAttribute('fill',a[1]);st.setAttribute('fill',a[2]);cap.innerHTML='Shown in <b>'+a[0].toLowerCase()+' leather</b>. Many styles can also be made in other colours. Just ask.';}});}}
""" + EX_JS

PROTO = '<b>Prototype concept.</b> Not the official Walkley Clogs website. Unofficial redesign by Dhruva Sandeep, Treta Partners, built from public information on clogs.co.uk. Demo only.'

def build():
    swb = "".join(f'<button type="button" aria-pressed="{"true" if i == 0 else "false"}" style="--sw:{c}">{n}</button>' for i, (n, c, _) in enumerate(SW))
    body = (BODY.replace("__HEROCLOG__", clog("h", "#1d1b1a", "#0f0e0d", True)).replace("__COLCLOG__", clog("c", "#1d1b1a", "#0f0e0d"))
            .replace("__SWBTN__", swb).replace("__SEARCH__", SEARCH_ICON).replace("__LOGO__", LOGO)
            .replace("__IMG1__", img("w-trace", "Hands tracing a paper pattern onto a piece of leather", 900))
            .replace("__IMG2__", img("w-wood", "A craftsman's hands at work at a wooden bench", 900))
            .replace("__IMG3__", img("w-roofs", "Mill rooftops and chimneys below a misty Pennine hillside", 900)))
    html = page(title="Walkley Clogs Concept", theme_css=THEME, extra_css=CSS, proto_html=PROTO, logo_svg=LOGO,
                name="Walkley Clogs", sub_name="", links=[("Styles", "styles"), ("Colours", "colour"), ("Visit", "visit"), ("Contact", "contact")],
                cta=("Order a pair", "order"), body=body, script=SCRIPT)
    return finish(html, FONT)

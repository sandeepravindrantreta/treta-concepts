import json
import b2common
from base import page, SEARCH_ICON
from b2common import img, finish
b2common.RAW = "/home/claude/b3/raw/"

FONT = "https://fonts.googleapis.com/css2?family=Sansita+One&family=Arimo:wght@400;500;600;700&display=swap"

THEME = """
:root{color-scheme:light;--bg:#fffaf0;--ink:#2a1d14;--mute:#5e4b3c;--mute2:#6a5646;--line:rgba(42,29,20,.11);--line2:rgba(42,29,20,.22);
--card:#ffffff;--hover:rgba(248,183,66,.12);--btn:#2a1d14;--btnInk:#fff;--glow:rgba(248,183,66,.35);--accent:#c9820f;
--win:#fff;--winBar:#fbf1dc;--protoBg:#2a1d14;--protoInk:#f6e7c8;--figInk:#5e4b3c;--figFace:rgba(248,183,66,.05);
--c1:#f8b742;--c2:#c9820f;--c3:#3a2a1f;--c4:#7a8c3a;--c5:#b5541c}
"""

CSS = r"""
body{font-family:Arimo,system-ui,sans-serif;font-size:16.5px}
h1,h2,h3,.logo span{font-family:"Sansita One",Georgia,serif;font-weight:400;letter-spacing:.005em}
h1 .m,h2 .m{color:var(--c2)}
.btn{font-family:Arimo,sans-serif;font-weight:700;border-radius:999px}
.btn:not(.sec){background:var(--c1);color:#2a1d14;border-color:var(--c1)}
.btn.sec{background:transparent;color:inherit;border-color:currentColor}
.kicker{color:var(--c2);font-weight:700}
/* hero: particle honeycomb */
.hero2{position:relative;overflow:hidden;background:radial-gradient(50% 60% at 72% 50%,rgba(248,183,66,.16),transparent 70%),linear-gradient(160deg,#241811,#3a2a1f 60%,#2a1d14);color:#fbe9c4;padding:clamp(48px,7vw,96px) 0}
.hero2 .wrap{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:24px;align-items:center}
.hero2 h1{color:#fff;font-size:clamp(38px,4.6vw,64px);line-height:1.05}.hero2 h1 .m{color:var(--c1)}
.hero2 .sub{color:#e9d6b2;font-size:17px;max-width:46ch;margin-top:18px}
.hero2 .cta{display:flex;gap:10px;flex-wrap:wrap;margin-top:26px}
.hero2 .btn.sec{color:#fbe9c4}
.pill{display:inline-flex;align-items:center;gap:8px;border:1px solid rgba(248,183,66,.4);background:rgba(248,183,66,.1);color:#ffd987;border-radius:999px;padding:6px 12px;font-size:13px;font-weight:600;margin-bottom:20px}
.hivewrap{position:relative;aspect-ratio:1/1;max-height:560px;width:100%}
#hive{position:absolute;inset:0;width:100%;height:100%;touch-action:pan-y;cursor:crosshair}
.hint{font-size:13px;color:#c9b28c;text-align:center;margin-top:6px}
/* photos + bento */
.ph{position:relative;aspect-ratio:4/3;border-radius:10px;overflow:hidden;margin:-8px -8px 14px;background:#f3e3c2}
.ph img{width:100%;height:100%;object-fit:cover;display:block}
.ph .fignum{position:absolute;left:10px;top:10px;border-radius:6px;padding:2px 8px;font:700 13px ui-monospace,Menlo,monospace;color:var(--c3)}
.cell h3{font-size:22px}
.stats strong{font-family:"Sansita One",serif;font-weight:400;color:var(--sc)}
.stats div:nth-child(1){--sc:var(--c2)}.stats div:nth-child(2){--sc:var(--c3)}.stats div:nth-child(3){--sc:var(--c5)}.stats div:nth-child(4){--sc:var(--c4)}
.chips button[aria-pressed=true]{background:var(--c3);border-color:var(--c3);color:#fff}
/* sponsor band */
.honey{background:radial-gradient(50% 80% at 85% 20%,rgba(255,255,255,.35),transparent 70%),linear-gradient(160deg,#f8b742,#f2a52b 60%,#e8951c);color:#2a1d14}
.honey h2 .m{color:#5a3412}.honey .kicker{color:#5a3412}.honey p{color:#3b2a1d}
.honey .seg{background:rgba(42,29,20,.08);border-color:rgba(42,29,20,.2)}.honey .seg button{color:#2a1d14;min-height:44px;font-weight:700}
.honey .seg button[aria-pressed=true]{background:#2a1d14;color:#ffd987}
.spons{background:#fffaf0;border-radius:20px;padding:clamp(22px,3vw,34px);box-shadow:0 30px 60px -30px rgba(90,52,18,.6);min-height:250px;display:flex;flex-direction:column;gap:12px}
.spons .pr{font:400 40px "Sansita One",serif;color:var(--c2)}.spons .pr small{font:600 15px Arimo,sans-serif;color:var(--mute)}
.spons ul{margin:0;padding-left:18px;color:var(--mute)}.spons h3{font-size:26px;margin:0}
.seg{flex-wrap:wrap}
.pic{border-radius:18px;overflow:hidden;aspect-ratio:4/3}.pic img{width:100%;height:100%;object-fit:cover;display:block}
/* wholesale mockup */
.app{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,1fr);font-size:14px}
.app .l{padding:18px;border-right:1px solid var(--line);display:grid;gap:10px;align-content:start}
.app .it{display:grid;grid-template-columns:40px minmax(0,1fr) auto;gap:12px;align-items:center;border:1px solid var(--line);border-radius:12px;padding:10px}
.app .it i{width:40px;height:40px;border-radius:8px;background:linear-gradient(160deg,#ffd987,#e8951c)}
.app .it i.wx{background:linear-gradient(160deg,#fff6dc,#e9d29a)}.app .it i.bz{background:repeating-linear-gradient(45deg,#2a1d14 0 6px,#f8b742 6px 12px)}
.app .it small{display:block;color:var(--mute);font-size:13px}
.app .r{padding:18px;display:grid;gap:10px;align-content:start}
.app .row2{display:flex;justify-content:space-between;color:var(--mute)}.app .row2 b{color:var(--ink)}
.app .tot{border-top:1px solid var(--line);padding-top:10px;font-weight:700}
.app .fake{border-radius:999px;background:var(--c1);color:#2a1d14;text-align:center;padding:11px;font-weight:700}
.app .h4{margin:0 0 4px;font:400 19px "Sansita One",serif}
.cards3 .panel{border-top:3px solid var(--c1)}
.final .wrap{background:linear-gradient(135deg,#2a1d14,#5a3412 60%,#c9820f);border-radius:24px;padding-top:48px;padding-bottom:48px}
.final h2{color:#fff}.final h2 .m{color:#ffd987}.final .btn.sec{color:#fff}
.credit{font-size:13px;color:var(--mute2)}
@media(max-width:900px){.hero2 .wrap{grid-template-columns:minmax(0,1fr)}.hivewrap{max-height:420px;max-width:460px;margin:0 auto}}
@media(max-width:700px){.app{grid-template-columns:minmax(0,1fr)}.app .r{border-top:1px solid var(--line)}.app .l{border-right:0}}
@media(max-width:600px){footer .wrap>div:first-child{grid-column:1/-1}footer .wrap>div>a{display:flex;align-items:center;min-height:44px}}
:focus-visible{outline:2px solid var(--c2)!important;outline-offset:2px}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
"""

LOGO = ('<svg viewBox="0 0 28 28" aria-hidden="true"><path d="M14 1.5 25 7.8v12.4L14 26.5 3 20.2V7.8z" fill="#f8b742"/>'
        '<path d="M14 7.5l5.6 3.2v6.6L14 20.5l-5.6-3.2v-6.6z" fill="#3a2a1f"/><circle cx="14" cy="14" r="2.4" fill="#f8b742"/></svg>')

ICONS = {
 "jar": '<rect x="4.5" y="5" width="9" height="10.5" rx="2"/><path d="M6 5V3h6v2M4.5 9.5h9"/>',
 "pail": '<path d="M4 6h10l-1.2 9.5H5.2z"/><path d="M4 6c0-3 10-3 10 0"/>',
 "pollen": '<circle cx="6" cy="7" r="2"/><circle cx="12" cy="6" r="2"/><circle cx="9" cy="12" r="2.4"/>',
 "wax": '<rect x="3" y="7" width="12" height="7" rx="1.5"/><path d="M3 10h12"/>',
 "bee": '<ellipse cx="9" cy="10.5" rx="3.2" ry="4.5"/><path d="M5.8 9h6.4M5.8 12h6.4M7 6.5 5 3.5M11 6.5l2-3"/>',
}
ICONS = {k: f'<svg viewBox="0 0 18 18" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round">{v}</svg>' for k, v in ICONS.items()}

ITEMS = [
 ["6 x 1 lb containers of raw honey", "Honey", "CAD $60.00", "jar"],
 ["3 kg pail of raw honey", "Honey", "CAD $60.00", "pail"],
 ["7 kg pail of raw honey", "Honey", "CAD $131.25", "pail"],
 ["Case of 24 containers of raw honey", "Honey", "CAD $222.00", "jar"],
 ["15 kg pail of raw honey", "Honey", "CAD $280.50", "pail"],
 ["Six 1 lb containers of pollen", "Pollen", "CAD $180.00 (out of stock on the current site)", "pollen"],
 ["50 lb box of pollen", "Pollen", "CAD $1,250.00 (out of stock on the current site)", "pollen"],
 ["Coloured beeswax", "Beeswax", "As low as CAD $247.50", "wax"],
 ["Yellow beeswax", "Beeswax", "As low as CAD $573.00", "wax"],
 ["White beeswax", "Beeswax", "As low as CAD $744.00", "wax"],
 ["Packaged bees (1 kg)", "Packaged bees", "CAD $265.00. Minimum order 50 packages.", "bee"],
 ["Packaged bees (1.5 kg)", "Packaged bees", "CAD $305.00. Minimum order 50 packages.", "bee"],
]
CATS = ["All", "Honey", "Pollen", "Beeswax", "Packaged bees"]
COLORS = {"Honey": "#a86a0a", "Pollen": "#5f6f22", "Beeswax": "#8a5a1a", "Packaged bees": "#3a2a1f"}

SPONSOR = [
 ["Sponsor a Queen", "$400", "a year", "Sponsors the whole hive.", ["One 7 kg pail of honey", "Certificate of sponsorship by mail"]],
 ["Sponsor a Drone", "$200", "a year", "Sponsors half a hive.", ["One 3 kg pail of honey", "Certificate of sponsorship by mail"]],
 ["Sponsor a Worker", "$100", "a year", "Sponsors part of a hive, with others.", ["Two 500 g containers of honey", "Certificate of sponsorship by mail"]],
 ["Bee a Supporter", "$50", "a year", "Helps support the whole colony.", ["A thank-you gift (details on the current site)"]],
]

BODY = """
<section class="hero2" id="top"><div class="wrap">
 <div class="rv"><span class="pill">Family apiary &middot; Girouxville, Alberta &middot; est. 1974</span>
  <h1>Raw Canadian honey, <span class="m">as the bees made it.</span></h1>
  <p class="sub">Seven generations of the Paradis family, 3,500 colonies, and the clover fields of the Peace River region. Raw honey, beeswax, pollen and packaged bees.</p>
  <div class="cta"><a class="btn" href="#shop">Shop honey <span class="ar" aria-hidden="true">&rarr;</span></a><a class="btn sec" href="#sponsor">Sponsor a hive</a></div></div>
 <div><div class="hivewrap"><canvas id="hive" role="img" aria-label="A honeycomb made of golden particles that scatter when you move over it"></canvas></div><p class="hint">Move over the comb. It always rebuilds.</p></div>
</div></section>

<section class="logos" aria-label="Products"><div class="wrap">
 <span>Raw honey</span><span>Honey pails</span><span>White beeswax</span><span>Yellow beeswax</span><span>Bee pollen</span><span>Queen bees</span><span>Packaged bees</span><span>Pollination</span>
</div></section>

<section class="band"><div class="wrap">
 <h2 class="rv">From the hive <span class="m">to your table.</span></h2>
 <div class="bento">
  <div class="cell tint rv" style="--c:var(--c1)"><div class="ph">__IMG1__<span class="fignum">FIG 0.1</span></div><h3>Raw honey</h3><p>Unpasteurized and non-filtered. Extracted from the comb and nothing more, from alfalfa, clover and wildflowers.</p></div>
  <div class="cell tint rv" style="--c:var(--c5)"><div class="ph">__IMG2__<span class="fignum">FIG 0.2</span></div><h3>Beeswax</h3><p>A commercial wax rendering plant running for over 50 years, now processing white beeswax too.</p></div>
  <div class="cell tint rv" style="--c:var(--c4)"><div class="ph">__IMG3__<span class="fignum">FIG 0.3</span></div><h3>Bees and pollination</h3><p>Pollination services, bee pollen, queen bees, and packaged honey bees from New Zealand.</p></div>
 </div>
 <div class="stats rv"><div><strong>7th</strong><span>Generation of beekeepers</span></div><div><strong>3,500</strong><span>Colonies cared for</span></div><div><strong>50+</strong><span>Years rendering beeswax</span></div><div><strong>1974</strong><span>Paradis Honey Ltd. founded</span></div></div>
</div></section>

<section class="band" id="shop" style="padding-top:0"><div class="wrap">
 <div class="head rv"><div><h2>The whole store, <span class="m">one list.</span></h2><p>Filter by type or search. Prices as listed on the current store, in Canadian dollars.</p></div></div>
 <label for="q" class="sr">Search products</label>
 <div class="tools rv"><div class="chips" id="chips" role="group" aria-label="Filter by type"></div>
  <label class="search">__SEARCH__<input id="q" type="search" placeholder="Search pail, wax, pollen" aria-label="Search products" autocomplete="off"></label></div>
 <div class="list" id="grid" data-grid></div>
 <p class="empty" id="empty">No match. Try "pail" or "wax".</p>
</div></section>

<section class="band honey" id="sponsor"><div class="wrap split">
 <div class="rv"><span class="kicker">GET INVOLVED</span>
  <h2>Sponsor a hive, <span class="m">get honey back.</span></h2>
  <p style="margin-top:16px;max-width:44ch">A yearly sponsorship supports the bees, and a thank-you gift comes back to you. Pick a level.</p>
  <div class="seg" data-toggle role="group" aria-label="Sponsorship level"><button type="button" aria-pressed="true">Queen</button><button type="button" aria-pressed="false">Drone</button><button type="button" aria-pressed="false">Worker</button><button type="button" aria-pressed="false">Supporter</button></div></div>
 <div class="spons rv" id="spons" data-toggle-target aria-live="polite"></div>
</div></section>

<section class="band" id="wholesale"><div class="wrap">
 <div class="head rv"><div><h2>Bulk orders <span class="m">without the back and forth.</span></h2><p>Pails, cases, wax and packaged bees in one cart, with pickup booked in the same step.</p></div></div>
 <div class="window rv"><div class="bar"><span class="dots"><i></i><i></i><i></i></span><span class="url">paradishoney.com/cart</span></div>
  <div class="app">
   <div class="l"><h3 class="h4">Your order</h3>
    <div class="it"><i></i><div>15 kg pail of raw honey<small>Honey</small></div><b>&times; 2</b></div>
    <div class="it"><i class="wx"></i><div>White beeswax<small>Beeswax</small></div><b>&times; 1</b></div>
    <div class="it"><i class="bz"></i><div>Packaged bees (1 kg)<small>Minimum 50 packages</small></div><b>&times; 50</b></div>
   </div>
   <div class="r"><h3 class="h4">Pickup</h3>
    <div class="row2"><span>Onsite pickup</span><b>By appointment</b></div><div class="row2"><span>Store hours</span><b>Mon-Fri, 8:30-5:00</b></div>
    <div class="row2 tot"><span>Total</span><b>Shown at checkout</b></div><div class="fake" aria-hidden="true">Book pickup (sample)</div>
   </div>
  </div></div>
 <p class="samp">Sample order screen using products from the current store. Not live.</p>
</div></section>

<section class="band" id="story" style="padding-top:0"><div class="wrap split">
 <div class="pic rv">__IMG4__</div>
 <div class="rv"><span class="kicker">OUR STORY</span>
  <h2>A beekeeper's <span class="m">"Paradis".</span></h2>
  <p style="color:var(--mute);margin-top:16px;max-width:48ch">Charles Paradis came west from St. Hughes de Bagot, Quebec, in 1954, drawn by the Peace River's clover fields. In 1967 he and his son Jean Luc chartered a cargo plane to fly packaged bees from California to Peace River. Jean Luc founded Paradis Honey Ltd. in 1974.</p>
  <p style="color:var(--mute);margin-top:12px;max-width:48ch">Today Michael and Lise Paradis run the company with their eldest, Tyler.</p></div>
</div></section>

<section class="band" id="contact" style="padding-top:0"><div class="wrap">
 <h2 class="rv">Questions or a big order? <span class="m">Get in touch.</span></h2>
 <div class="cards3">
  <div class="panel rv"><span class="kicker">PARADIS HONEY LTD.</span><p>Girouxville, Alberta, Canada</p><p>Onsite pickup by appointment</p></div>
  <div class="panel rv"><span class="kicker">PHONE AND EMAIL</span><p>(780) 323-4183</p><p>info@paradishoney.com</p></div>
  <div class="panel rv"><span class="kicker">STORE HOURS</span><p>Monday to Friday</p><p>8:30 am to 5:00 pm</p></div>
 </div>
 <div class="note rv"><h3>What this concept changes</h3><ul>
  <li>The footer still says "Copyright &copy; 2019".</li>
  <li>The contact page has "Honey Facility:" and "Wax Facility:" headings with nothing under them.</li>
  <li>The "Get Involved!" menu item links to "#", so it goes nowhere on a phone.</li>
  <li>Prices, minimum orders and stock sit across separate pages. Here they are one searchable list.</li></ul></div>
</div></section>

<section class="band final"><div class="wrap">
 <h2 class="rv" style="max-width:18ch">Taste the Peace River. <span class="m">Straight from the comb.</span></h2>
 <div class="rv" style="display:flex;gap:10px;flex-wrap:wrap"><a class="btn" href="#shop">Shop honey <span class="ar" aria-hidden="true">&rarr;</span></a><a class="btn sec" href="#contact">Contact</a></div>
</div></section>

<footer><div class="wrap">
 <div><a class="logo" href="#top" style="margin-bottom:10px">__LOGO__<span>Paradis Honey</span></a><p style="max-width:32ch">Family-owned apiary in Girouxville, Alberta. Raw honey, beeswax, pollen and bees.</p></div>
 <div><h4>Shop</h4><a href="#shop">Honey</a><a href="#shop">Beeswax</a><a href="#shop">Packaged bees</a></div>
 <div><h4>About</h4><a href="#story">Our story</a><a href="#sponsor">Sponsor a hive</a><a href="#wholesale">Bulk orders</a></div>
 <div><h4>Contact</h4><a href="#contact">(780) 323-4183</a><a href="#contact">info@paradishoney.com</a></div>
 <div class="legal"><span>Prototype by Dhruva Sandeep, Treta Partners. Not affiliated with Paradis Honey Ltd.</span><span class="credit">Photos: Cristina Marin, Micke Lindstr&ouml;m, Boba Jaglicic, Simon Kadula (Unsplash).</span></div>
</div></footer>
"""

HIVE_JS = r"""
(function(){
const cv=$('#hive');if(!cv)return;const ctx=cv.getContext('2d');
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
let W=1,H=1,dpr=1,P=[],run=false,vis=true;const m={x:-1e4,y:-1e4};
function build(){const r=cv.getBoundingClientRect();dpr=Math.min(devicePixelRatio||1,2);W=Math.max(1,r.width);H=Math.max(1,r.height);cv.width=W*dpr;cv.height=H*dpr;ctx.setTransform(dpr,0,0,dpr,0,0);
 const s=Math.min(W,H)*.105,T=[],S3=Math.sqrt(3);let seed=7;const rnd=()=>{seed=(seed*16807)%2147483647;return seed/2147483647;};
 for(let q=-2;q<=2;q++)for(let r=-2;r<=2;r++){if(Math.abs(-q-r)>2)continue;const cx=W/2+s*1.5*q,cy=H/2+s*S3*(r+q/2);
  for(let k=0;k<6;k++){const a0=Math.PI/3*k,a1=Math.PI/3*(k+1);for(let t=0;t<1;t+=1/15){T.push([cx+s*.9*((1-t)*Math.cos(a0)+t*Math.cos(a1)),cy+s*.9*((1-t)*Math.sin(a0)+t*Math.sin(a1)),0]);}}
  if(((q*7+r*3)%3+3)%3!==0){for(let i=0;i<120;i++){let x,y;do{x=(rnd()*2-1)*.78;y=(rnd()*2-1)*.68;}while(Math.abs(y)>.68||Math.abs(x)*.866+Math.abs(y)*.5>.7);T.push([cx+x*s,cy+y*s,1]);}}}
 const old=P;P=T.map((t,i)=>{const o=old[i];return o?{x:o.x,y:o.y,vx:0,vy:0,tx:t[0],ty:t[1],k:t[2]}:{x:reduce?t[0]:Math.random()*W,y:reduce?t[1]:Math.random()*H,vx:0,vy:0,tx:t[0],ty:t[1],k:t[2]};});}
function frame(){ctx.clearRect(0,0,W,H);const R=Math.min(W,H)*.16,R2=R*R;
 for(const p of P){if(!reduce){const dx=p.x-m.x,dy=p.y-m.y,d2=dx*dx+dy*dy;if(d2<R2){const f=(1-d2/R2)*2.4/Math.sqrt(d2+1);p.vx+=dx*f;p.vy+=dy*f;}
  p.vx+=(p.tx-p.x)*.03;p.vy+=(p.ty-p.y)*.03;p.vx*=.84;p.vy*=.84;p.x+=p.vx;p.y+=p.vy;}
  ctx.fillStyle=p.k?'rgba(240,160,40,.9)':'#ffd987';const z=p.k?2.6:2.4;ctx.fillRect(p.x,p.y,z,z);}}
function loop(){if(!vis){run=false;return;}frame();requestAnimationFrame(loop);}
function start(){if(!run){run=true;requestAnimationFrame(loop);}}
function pt(e){const r=cv.getBoundingClientRect();m.x=e.clientX-r.left;m.y=e.clientY-r.top;}
cv.addEventListener('pointermove',pt);cv.addEventListener('pointerdown',pt);cv.addEventListener('pointerleave',()=>{m.x=m.y=-1e4;});
build();new ResizeObserver(()=>{build();if(reduce)frame();}).observe(cv);
if(reduce){frame();return;}
new IntersectionObserver(es=>{vis=es[0].isIntersecting;if(vis)start();}).observe(cv);start();
})();
"""

SCRIPT = f"""
catalogue({json.dumps(ITEMS)},{json.dumps(CATS)},{json.dumps(ICONS)},"#wholesale",{json.dumps(COLORS)});
{{const A={json.dumps(SPONSOR)},box=$('#spons');
toggle('[data-toggle]',(i)=>{{const a=A[i];box.innerHTML='<span class="kicker">YEARLY SPONSORSHIP</span><h3>'+a[0]+'</h3><div class="pr">'+a[1]+' <small>'+a[2]+'</small></div><p style="margin:0;color:var(--mute)">'+a[3]+'</p><ul>'+a[4].map(x=>'<li>'+x+'</li>').join('')+'</ul>';}});}}
""" + HIVE_JS

PROTO = '<b>Prototype concept.</b> Not the official Paradis Honey website. Unofficial redesign by Dhruva Sandeep, Treta Partners, built from public information on paradishoney.com. Demo only.'

def build():
    body = (BODY.replace("__SEARCH__", SEARCH_ICON).replace("__LOGO__", LOGO)
            .replace("__IMG1__", img("p-drip", "Honey dripping from a spoon onto honeycomb", 900))
            .replace("__IMG2__", img("p-comb2", "Close-up of wax honeycomb cells filled with honey", 900))
            .replace("__IMG3__", img("p-frame", "Honey bees working on a frame of comb", 900))
            .replace("__IMG4__", img("p-hive", "Bees crowding a frame of capped golden comb", 1100)))
    html = page(title="Paradis Honey Concept", theme_css=THEME, extra_css=CSS, proto_html=PROTO, logo_svg=LOGO,
                name="Paradis Honey", sub_name="", links=[("Shop", "shop"), ("Sponsor", "sponsor"), ("Our story", "story"), ("Contact", "contact")],
                cta=("Shop honey", "shop"), body=body, script=SCRIPT)
    return finish(html, FONT)

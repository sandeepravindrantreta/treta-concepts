import json
from base import page, SEARCH_ICON
from b2common import img, photo, finish

FONT = "https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,600;0,700;1,600&family=Open+Sans:wght@400;500;600;700&display=swap"

THEME = """
:root{color-scheme:light;--bg:#fbf7f0;--ink:#2b1a12;--mute:#6b5548;--mute2:#66534a;--line:rgba(43,26,18,.10);--line2:rgba(43,26,18,.2);
--card:#ffffff;--hover:rgba(119,73,54,.06);--btn:#774936;--btnInk:#fff;--glow:rgba(200,120,30,.3);--accent:#b8661a;
--win:#fff;--winBar:#f6efe5;--protoBg:#2b1a12;--protoInk:#f3e7da;--figInk:#5a3626;--figFace:rgba(119,73,54,.04);
--c1:#774936;--c2:#c8781e;--c3:#3f5d43;--c4:#9c4b2c;--c5:#d9a441}
"""

CSS = r"""
body{font-family:"Open Sans",system-ui,sans-serif}
h1,h2,h3,.logo span{font-family:"Playfair Display",Georgia,serif;letter-spacing:-.01em}
h1,h2{font-weight:700}h3{font-weight:600}
h1 .m,h2 .m{color:var(--c2);font-style:italic;font-weight:600}
.btn{font-family:"Open Sans",system-ui,sans-serif;font-weight:600}
.btn.sec{background:transparent;color:var(--c1);border-color:var(--line2)}
.pill{display:inline-flex;align-items:center;gap:8px;border:1px solid rgba(63,93,67,.3);background:rgba(63,93,67,.07);color:#3f5d43;border-radius:999px;padding:6px 12px;font-size:13px;font-weight:600;margin-bottom:20px}
.pill i{width:7px;height:7px;border-radius:50%;background:#3f5d43}
/* hero: pinned bottle spin */
.spin{position:relative;height:260vh}
.pin{position:sticky;top:64px;height:calc(100vh - 64px);min-height:600px;overflow:hidden;background:radial-gradient(60% 70% at 78% 55%,rgba(217,164,65,.28),transparent 70%),radial-gradient(40% 50% at 10% 90%,rgba(63,93,67,.10),transparent 70%)}
.pin .wrap{height:100%;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:24px;align-items:center}
.htxt h1{font-size:clamp(40px,4.6vw,66px);line-height:1.05}
.htxt .sub{color:var(--mute);font-size:17px;max-width:46ch;margin-top:18px}
.htxt .cta{display:flex;gap:10px;flex-wrap:wrap;margin-top:26px}
.stagewrap{position:relative;height:100%;display:flex;flex-direction:column;justify-content:center}
.stage{position:relative;flex:1;min-height:320px;max-height:640px}
.stage canvas{position:absolute;inset:0;width:100%!important;height:100%!important}
.stage.nogl{background:url(__LEAF__) center/cover;border-radius:24px;margin:24px 0}
.readout{display:flex;align-items:flex-end;justify-content:space-between;gap:16px;border-top:1px solid var(--line2);padding:14px 0 6px}
.readout b{display:block;font:700 28px/1.1 "Playfair Display",serif}
.readout span{color:var(--mute);font-size:14px}
.readout .pr{font:700 30px "Playfair Display",serif;color:var(--c4)}
.dots{display:flex;gap:6px;margin-top:6px}.dots i{width:22px;height:4px;border-radius:4px;background:var(--line2);transition:background .3s}.dots i.on{background:var(--c2)}
.hint{font-size:13px;color:var(--mute);margin-top:6px}
/* bento photos */
.ph{position:relative;aspect-ratio:4/3;border-radius:10px;overflow:hidden;margin:-8px -8px 14px;background:#efe6da}
.ph img{width:100%;height:100%;object-fit:cover;display:block}
.ph .fignum{position:absolute;left:10px;top:10px;background:rgba(251,247,240,.94);border-radius:6px;padding:2px 8px;font:600 13px ui-monospace,Menlo,monospace;color:var(--c1)}
.cell h3{font-size:22px}
.stats strong{font-family:"Playfair Display",serif;color:var(--sc)}
.stats div:nth-child(1){--sc:var(--c2)}.stats div:nth-child(2){--sc:var(--c3)}.stats div:nth-child(3){--sc:var(--c4)}.stats div:nth-child(4){--sc:var(--c1)}
/* forest band */
.forest{background:radial-gradient(50% 80% at 90% 20%,rgba(217,164,65,.22),transparent 70%),linear-gradient(160deg,#24392a,#3f5d43 60%,#2d4432);color:#f4ede2}
.forest h2,.forest h3{color:#fff}.forest h2 .m{color:#f0c27a}.forest p{color:#dfe6dc}.forest .kicker{color:#f0c27a}
.forest .seg{background:rgba(255,255,255,.08);border-color:rgba(255,255,255,.2)}
.forest .seg button{color:#f4ede2}.forest .seg button[aria-pressed=true]{background:#f4ede2;color:#2b1a12}
.stagecard{background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.18);border-radius:20px;padding:clamp(22px,3vw,34px);min-height:250px;display:flex;flex-direction:column;gap:14px}
.stagecard .k{font:600 13px ui-monospace,Menlo,monospace;color:#f0c27a}
.stagecard h3{font-size:clamp(24px,2.4vw,30px)}
.stagecard p{margin:0;font-size:16px;max-width:52ch}
.seg{flex-wrap:wrap}.seg button{min-height:44px}
.chips button[aria-pressed=true]{background:var(--c1);border-color:var(--c1);color:#fff}
.pic{border-radius:18px;overflow:hidden;aspect-ratio:4/3;border:1px solid var(--line)}
.pic img{width:100%;height:100%;object-fit:cover;display:block}
/* order mockup */
.app{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,1fr);font-size:14px;min-height:280px}
.app .l{padding:18px;border-right:1px solid var(--line);display:grid;gap:10px;align-content:start}
.app .it{display:grid;grid-template-columns:44px minmax(0,1fr) auto;gap:12px;align-items:center;border:1px solid var(--line);border-radius:12px;padding:10px}
.app .it i{width:44px;height:44px;border-radius:10px;background:linear-gradient(160deg,#f0c27a,#b8661a)}
.app .it i.lf{border-radius:50% 50% 12px 50%;transform:rotate(45deg) scale(.8)}
.app .it small{display:block;color:var(--mute);font-size:13px}
.app .r{padding:18px;display:grid;gap:10px;align-content:start}
.app .row2{display:flex;justify-content:space-between;color:var(--mute)}.app .row2 b{color:var(--ink)}
.app .tot{border-top:1px solid var(--line);padding-top:10px;font-weight:700}
.app .fake{border-radius:999px;background:var(--btn);color:#fff;text-align:center;padding:11px;font-weight:600}
.app .h4{margin:0 0 4px;font:700 18px "Playfair Display",serif}
.final{background:radial-gradient(50% 80% at 80% 40%,rgba(217,164,65,.25),transparent 70%)}
.final .wrap{background:linear-gradient(135deg,#774936,#9c5a33 55%,#c8781e);border-radius:24px;padding-top:48px;padding-bottom:48px;color:#fff}
.final h2{color:#fff}.final h2 .m{color:#ffe2b3}
.final .btn{background:#fff;color:#2b1a12;border-color:#fff}.final .btn.sec{background:transparent;color:#fff;border-color:rgba(255,255,255,.5)}
.credit{font-size:13px;color:var(--mute2)}
@media(max-width:900px){
 .spin{height:230vh}
 .pin .wrap{grid-template-columns:minmax(0,1fr);grid-template-rows:auto minmax(0,1fr);gap:4px;padding-top:20px;align-content:stretch}
 .htxt h1{font-size:clamp(32px,8.4vw,46px)}
 .htxt .sub{font-size:15px;margin-top:10px}
 .htxt .cta{margin-top:14px}
 .pill{margin-bottom:12px}
 .readout b{font-size:22px}.readout .pr{font-size:24px}
 .hint{display:none}
 .stagewrap{padding-bottom:58px}
}
@media(max-height:760px) and (max-width:900px){.htxt .sub{display:none}}
@media(max-width:700px){.app{grid-template-columns:minmax(0,1fr)}.app .r{border-top:1px solid var(--line)}.app .l{border-right:0}}
@media(max-width:600px){footer .wrap>div:first-child{grid-column:1/-1}footer .wrap>div>a{display:flex;align-items:center;min-height:44px}}
@media(prefers-reduced-motion:reduce){.spin{height:auto}.pin{position:relative;top:0;height:auto;min-height:0}.pin .wrap{padding-top:40px;padding-bottom:40px}.stage{height:420px;flex:none}.hint{display:none}}
:focus-visible{outline:2px solid var(--c2)!important;outline-offset:2px}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
"""

LOGO = ('<svg viewBox="0 0 28 28" aria-hidden="true"><circle cx="14" cy="14" r="12.5" fill="#774936"/><circle cx="14" cy="14" r="9.5" fill="none" stroke="#c8781e" stroke-width="1"/>'
        '<circle cx="14" cy="14" r="6.5" fill="none" stroke="#c8781e" stroke-width="1"/><path d="M14 7.5c1.2 2 3.6 2.4 4.6 1.6-.4 2 .9 3.3 2.3 3.6-1.6 1.2-1.9 2.4-.6 3.6-2.2.2-3.8-.4-4.9.7l.6 4.5h-4l.6-4.5c-1.1-1.1-2.7-.5-4.9-.7 1.3-1.2 1-2.4-.6-3.6 1.4-.3 2.7-1.6 2.3-3.6 1 .8 3.4.4 4.6-1.6z" fill="#fbf7f0"/></svg>')

ICONS = {
 "jar": '<rect x="5" y="5" width="8" height="11" rx="2.5"/><path d="M7 5V2.5h4V5"/><path d="M5 10h8"/>',
 "leaf": '<path d="M9 2l1.6 3.2 2.9-1-.7 3.4 2.9 1.3-2.6 1.8.8 2.8-3.1-.8L9 16l-1.8-3.3-3.1.8.8-2.8-2.6-1.8 2.9-1.3-.7-3.4 2.9 1z"/>',
 "cabin": '<path d="M2.5 9 9 3.5 15.5 9"/><rect x="4.5" y="9" width="9" height="6.5"/><path d="M8 15.5v-3h2v3"/>',
 "bulk": '<rect x="3" y="6" width="12" height="10" rx="2"/><path d="M6 6V3.5h6V6M3 10h12"/>',
 "birch": '<path d="M9 2v14M6 5h2M10 8h2M6 11h2M10 14h2"/>',
}
ICONS = {k: f'<svg viewBox="0 0 18 18" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round">{v}</svg>' for k, v in ICONS.items()}

ITEMS = [
 ["1 Quart (32 oz)", "Glass bottles", "100% pure certified organic maple syrup. $15.00", "jar"],
 ["1 Pint (16 oz)", "Glass bottles", "Pure certified organic maple syrup. $8.00", "jar"],
 ["1/2 Pint (8 oz)", "Glass bottles", "Pure certified organic maple syrup. $5.00", "jar"],
 ["Maple Leaf (250 mL)", "Maple leaf", "Maple syrup in a leaf-shaped glass bottle. $8.00", "leaf"],
 ["Maple Leaf (100 mL)", "Maple leaf", "The smaller leaf bottle. $6.00", "leaf"],
 ["Glass Log Cabin (250 mL)", "Gifts", "Maple syrup in a log cabin glass bottle.", "cabin"],
 ["Birch Syrup", "Birch syrup", "60 mL, 100 mL, 125 mL, 250 mL or pint.", "birch"],
 ["Larger containers", "Bulk", "Bulk and larger sizes on request. Plastic containers by special order.", "bulk"],
]
CATS = ["All", "Glass bottles", "Maple leaf", "Gifts", "Birch syrup", "Bulk"]
COLORS = {"Glass bottles": "#774936", "Maple leaf": "#8f4c0e", "Gifts": "#9c4b2c", "Birch syrup": "#3f5d43", "Bulk": "#6b5548"}

STAGES = [
 ["TAPPING", "It starts on the tree lines.", "Beaner and Dennis run tree lines alongside their father Dave, across family-owned and leased land in Taylor County. Over 50,000 trees are tapped."],
 ["THE RUN", "Four to six weeks in March and April.", "Sap flows when days rise above freezing and nights drop below, \"charging\" the trees for the next day. That narrow window is the whole year's supply."],
 ["BOILING", "Small batches, modern kit.", "Sap is boiled down in small batches at the sugar shack, with electronic pumps and reverse osmosis doing the heavy lifting."],
 ["GRADING", "Every batch is tasted.", "Each batch is taste tested and colour graded before it is bottled, so it meets the family's own standard."],
 ["BOTTLING", "Glass, all year round.", "Syrup is packed in glass to protect the taste, from 100 mL maple leaf bottles to quarts. Plastic containers can be arranged for special orders."],
]

BODY = """
<section class="spin" id="top" aria-label="Introduction">
 <div class="pin"><div class="wrap">
  <div class="htxt rv">
   <span class="pill"><i></i>MOSA certified organic &middot; Medford, Wisconsin</span>
   <h1>Pure maple syrup, <span class="m">from 50,000 taps in Taylor County.</span></h1>
   <p class="sub">A family and friends business run by Dave, Beaner and Dennis Lemke. Made in small batches, sold in glass, and taste tested batch by batch.</p>
   <div class="cta"><a class="btn" href="#bottles">Choose a bottle <span class="ar" aria-hidden="true">&rarr;</span></a><a class="btn sec" href="#contact">Bulk orders</a></div>
  </div>
  <div class="stagewrap">
   <div class="stage" id="stage" role="img" aria-label="Glass bottles of maple syrup in each size, turning as you scroll"></div>
   <div class="readout" aria-live="polite"><div><b id="rName">1 Quart</b><span id="rVol">32 oz glass bottle</span><div class="dots" id="rDots"><i class="on"></i><i></i><i></i><i></i><i></i></div></div><div class="pr" id="rPrice">$15</div></div>
   <p class="hint">Scroll to see every size.</p>
  </div>
 </div></div>
</section>

<section class="logos" aria-label="What they make"><div class="wrap">
 <span>Quarts</span><span>Pints</span><span>Half pints</span><span>Maple leaf bottles</span><span>Glass log cabins</span><span>Birch syrup</span><span>Bulk on request</span>
</div></section>

<section class="band"><div class="wrap">
 <h2 class="rv">Made the slow way, <span class="m">bottled the careful way.</span></h2>
 <div class="bento">
  <div class="cell tint rv" style="--c:var(--c3)"><div class="ph">__IMG1__<span class="fignum">FIG 0.1</span></div><h3>Boiled each spring</h3><p>Sap is collected in March and April and boiled down at the sugar shack in small batches.</p></div>
  <div class="cell tint rv" style="--c:var(--c2)"><div class="ph">__IMG2__<span class="fignum">FIG 0.2</span></div><h3>Glass, every size</h3><p>From 100 mL maple leaf bottles to quarts. Glass keeps the taste the way it left the pan.</p></div>
  <div class="cell tint rv" style="--c:var(--c4)"><div class="ph">__IMG3__<span class="fignum">FIG 0.3</span></div><h3>Graded batch by batch</h3><p>Every batch is taste tested and colour graded before it goes into a bottle.</p></div>
 </div>
 <div class="stats rv"><div><strong>50,000+</strong><span>Trees tapped</span></div><div><strong>3rd</strong><span>Generation of Lemkes</span></div><div><strong>4&ndash;6</strong><span>Weeks of sap each spring</span></div><div><strong>100%</strong><span>Pure, certified organic</span></div></div>
</div></section>

<section class="band forest" id="season"><div class="wrap split">
 <div class="rv"><span class="kicker">FROM TREE TO BOTTLE</span>
  <h2>One short season, <span class="m">a year of syrup.</span></h2>
  <p style="margin-top:16px;max-width:44ch">Pick a step to see how it is done at Running Tree.</p>
  <div class="seg" data-toggle role="group" aria-label="Step"><button type="button" aria-pressed="true">Tap</button><button type="button" aria-pressed="false">Run</button><button type="button" aria-pressed="false">Boil</button><button type="button" aria-pressed="false">Grade</button><button type="button" aria-pressed="false">Bottle</button></div></div>
 <div class="stagecard rv" id="stagecard" data-toggle-target aria-live="polite"></div>
</div></section>

<section class="band" id="bottles"><div class="wrap">
 <div class="head rv"><div><h2>Every bottle, <span class="m">one list.</span></h2><p>Filter by type or search. Each line would add straight to a cart on this site.</p></div></div>
 <label for="q" class="sr">Search products</label>
 <div class="tools rv"><div class="chips" id="chips" role="group" aria-label="Filter by type"></div>
  <label class="search">__SEARCH__<input id="q" type="search" placeholder="Search quart, leaf, birch" aria-label="Search products" autocomplete="off"></label></div>
 <div class="list" id="grid" data-grid></div>
 <p class="empty" id="empty">No match. Try "leaf" or "pint".</p>
</div></section>

<section class="band" id="order" style="padding-top:0"><div class="wrap">
 <div class="head rv"><div><h2>Order here, <span class="m">not somewhere else.</span></h2><p>A simple cart on the Running Tree site, with bulk requests in the same place.</p></div></div>
 <div class="window rv"><div class="bar"><span class="dots"><i></i><i></i><i></i></span><span class="url">runningtreesugarhouse.com/cart</span></div>
  <div class="app">
   <div class="l"><h3 class="h4">Your order</h3>
    <div class="it"><i></i><div>1 Quart (32 oz)<small>Glass bottle</small></div><b>&times; 2</b></div>
    <div class="it"><i class="lf"></i><div>Maple Leaf (250 mL)<small>Leaf-shaped glass</small></div><b>&times; 1</b></div>
    <div class="it"><i></i><div>Birch Syrup<small>Size on request</small></div><b>&times; 1</b></div>
   </div>
   <div class="r"><h3 class="h4">Summary</h3>
    <div class="row2"><span>Quart &times; 2</span><b>$30.00</b></div><div class="row2"><span>Maple Leaf 250 mL</span><b>$8.00</b></div><div class="row2"><span>Birch syrup</span><b>Quote</b></div>
    <div class="row2 tot"><span>Subtotal</span><b>$38.00</b></div><div class="fake" aria-hidden="true">Checkout (sample)</div>
   </div>
  </div></div>
 <p class="samp">Sample order screen using prices listed on the current site. Not live.</p>
</div></section>

<section class="band" id="family" style="padding-top:0"><div class="wrap split">
 <div class="pic rv">__IMG4__</div>
 <div class="rv"><span class="kicker">OUR STORY</span>
  <h2>Started with <span class="m">thirty trees.</span></h2>
  <p style="color:var(--mute);margin-top:16px;max-width:48ch">Their grandmother, Hessafort, started tapping as a little girl in New York before the family moved to Wisconsin. Beaner and Dennis helped on visits as boys, then tapped about thirty trees after school with their father, Dave. Today it is over 50,000, with spouses, children and friends running every part of the business.</p>
  <p style="color:var(--mute);margin-top:12px;max-width:48ch">They also work with local vendors and farmers who promote sustainable agriculture.</p></div>
</div></section>

<section class="band" id="contact" style="padding-top:0"><div class="wrap">
 <h2 class="rv">Bulk order or a question? <span class="m">Talk to the family.</span></h2>
 <div class="cards3">
  <div class="panel rv"><span class="kicker">EMAIL</span><p><strong>Running Tree Sugarhouse</strong></p><p>runningtreesugarhouse@gmail.com</p><p>Medford, WI 54451</p></div>
  <div class="panel rv"><span class="kicker">DAVID LEMKE</span><p>(715) 965-1697</p></div>
  <div class="panel rv"><span class="kicker">DENNIS LEMKE</span><p>(715) 490-3584</p></div>
 </div>
 <div class="note rv"><h3>What this concept changes</h3><ul>
  <li>The current site is a free Google Site with no shop of its own. Visitors see prices, then get sent to Etsy to buy.</li>
  <li>It lists two different street addresses: W5032 County Road M in the footer and W6869 Cedar Street on the contact page.</li>
  <li>Bulk orders can only be asked for by email. Here they sit next to the cart.</li>
  <li>Product names like "Gallon (500mL)" are unclear. Here every size has one clear line and price.</li></ul></div>
</div></section>

<section class="band final"><div class="wrap">
 <h2 class="rv" style="max-width:18ch">Pancakes are waiting. <span class="m">So is the syrup.</span></h2>
 <div class="rv" style="display:flex;gap:10px;flex-wrap:wrap"><a class="btn" href="#bottles">Choose a bottle <span class="ar" aria-hidden="true">&rarr;</span></a><a class="btn sec" href="#contact">Contact</a></div>
</div></section>

<footer><div class="wrap">
 <div><a class="logo" href="#top" style="margin-bottom:10px">__LOGO__<span>Running Tree Sugarhouse</span></a><p style="max-width:32ch">Certified organic maple syrup from Medford, Wisconsin.</p></div>
 <div><h4>Shop</h4><a href="#bottles">Glass bottles</a><a href="#bottles">Maple leaf</a><a href="#bottles">Birch syrup</a></div>
 <div><h4>About</h4><a href="#season">Tree to bottle</a><a href="#family">Our story</a></div>
 <div><h4>Contact</h4><a href="#contact">runningtreesugarhouse@gmail.com</a><a href="#contact">Bulk orders</a></div>
 <div class="legal"><span>Prototype by Sandeep Ravindran. Not affiliated with Running Tree Sugarhouse.</span><span class="credit">Photos: Alain Bonnardeaux, Nadine Primeau, Jonathan Lim (Unsplash).</span></div>
</div></footer>
"""

SPIN_JS = r"""
(function(){
const host=$('#stage');if(!host)return;
const SZ=[["1 Quart","32 oz glass bottle","$15"],["1 Pint","16 oz glass bottle","$8"],["1/2 Pint","8 oz glass bottle","$5"],["Maple Leaf","250 mL leaf-shaped glass","$8"],["Maple Leaf","100 mL leaf-shaped glass","$6"]];
const rN=$('#rName'),rV=$('#rVol'),rP=$('#rPrice'),dots=[...document.querySelectorAll('#rDots i')],sec=$('#top');
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
function show(i){rN.textContent=SZ[i][0];rV.textContent=SZ[i][1];rP.textContent=SZ[i][2];dots.forEach((d,k)=>d.classList.toggle('on',k===i));}
let ok=false;try{const c=document.createElement('canvas');ok=!!(window.T&&(c.getContext('webgl2')||c.getContext('webgl')));}catch(e){}
function prog(){const r=sec.getBoundingClientRect(),s=r.height-innerHeight;return s>0?Math.min(1,Math.max(0,-r.top/s)):0;}
if(!ok){host.classList.add('nogl');if(!reduce)addEventListener('scroll',()=>show(Math.min(4,Math.floor(prog()*5))),{passive:true});return;}
const R=new T.WebGLRenderer({antialias:true,alpha:true,powerPreference:'low-power'});
R.setPixelRatio(Math.min(devicePixelRatio||1,innerWidth<700?1.5:2));R.outputColorSpace=T.SRGBColorSpace;R.toneMapping=T.ACESFilmicToneMapping;R.toneMappingExposure=1.05;
host.appendChild(R.domElement);
const S=new T.Scene(),pm=new T.PMREMGenerator(R);S.environment=pm.fromScene(new T.RoomEnvironment(),.04).texture;
const cam=new T.PerspectiveCamera(30,1,.1,100);cam.position.set(0,2.6,11);cam.lookAt(0,1.6,0);
const glass=new T.MeshPhysicalMaterial({color:0xffffff,transmission:1,roughness:.05,thickness:.25,ior:1.5,transparent:true,opacity:1});
const syrup=new T.MeshPhysicalMaterial({color:0x6b3206,roughness:.16,clearcoat:1,clearcoatRoughness:.1,emissive:0x8a4a0c,emissiveIntensity:.22,sheen:0});
const gold=new T.MeshStandardMaterial({color:0xc9a24a,metalness:.75,roughness:.35});
// wood slice stand
const cv=document.createElement('canvas');cv.width=cv.height=512;const g=cv.getContext('2d');
g.fillStyle='#e3c08f';g.fillRect(0,0,512,512);for(let r=250;r>8;r-=9+Math.random()*7){g.beginPath();g.ellipse(256,256,r,r*.97,0,0,Math.PI*2);g.strokeStyle=`rgba(${120+Math.random()*30|0},${70+Math.random()*20|0},40,${.25+Math.random()*.3})`;g.lineWidth=1.5+Math.random()*2;g.stroke();}
const top=new T.MeshStandardMaterial({map:new T.CanvasTexture(cv),roughness:.8}),bark=new T.MeshStandardMaterial({color:0x5a3626,roughness:.95});
top.map.colorSpace=T.SRGBColorSpace;
const slice=new T.Mesh(new T.CylinderGeometry(2.0,2.08,.38,64),[bark,top,bark]);slice.position.y=-.21;S.add(slice);
function round(sc){const grp=new T.Group(),p=[],q=[];
 const pts=[[0,0],[.9,0],[.98,.08],[1,.3],[1,2.2],[.96,2.55],[.75,2.9],[.42,3.15],[.32,3.3],[.32,3.75],[.36,3.8]];
 pts.forEach(([x,y])=>p.push(new T.Vector2(x,y)));
 const b=new T.Mesh(new T.LatheGeometry(p,72),glass);grp.add(b);
 [[0,.06],[.9,.06],[.94,.3],[.94,2.15],[.9,2.5],[.6,2.75],[0,2.75]].forEach(([x,y])=>q.push(new T.Vector2(x,y)));
 const s=new T.Mesh(new T.LatheGeometry(q,72),syrup);grp.add(s);
 const cap=new T.Mesh(new T.CylinderGeometry(.4,.4,.42,48),gold);cap.position.y=3.95;grp.add(cap);
 grp.scale.setScalar(sc);return grp;}
function leafShape(k){const s=new T.Shape();const P=[[0,1.9],[.28,1.25],[.75,1.45],[.62,.95],[1.25,1.15],[1.05,.6],[1.45,.4],[.95,0],[1.05,-.45],[.45,-.3],[.1,-.85],[-.1,-.85],[-.45,-.3],[-1.05,-.45],[-.95,0],[-1.45,.4],[-1.05,.6],[-1.25,1.15],[-.62,.95],[-.75,1.45],[-.28,1.25]];
 P.forEach(([x,y],i)=>i?s.lineTo(x*k,y*k):s.moveTo(x*k,y*k));s.closePath();return s;}
function leaf(sc){const grp=new T.Group();
 const b=new T.Mesh(new T.ExtrudeGeometry(leafShape(1),{depth:.45,bevelEnabled:true,bevelThickness:.14,bevelSize:.12,bevelSegments:4,curveSegments:8}),glass);b.position.z=-.225;
 const s=new T.Mesh(new T.ExtrudeGeometry(leafShape(.86),{depth:.36,bevelEnabled:true,bevelThickness:.06,bevelSize:.05,bevelSegments:2}),syrup);s.position.set(0,-.06,-.18);
 const body=new T.Group();body.add(b,s);body.position.y=1.0;grp.add(body);
 const neck=new T.Mesh(new T.CylinderGeometry(.2,.24,.5,32),glass);neck.position.y=3.05;grp.add(neck);
 const cap=new T.Mesh(new T.CylinderGeometry(.27,.27,.34,40),gold);cap.position.y=3.45;grp.add(cap);
 grp.scale.setScalar(sc);return grp;}
const B=[round(1.0),round(.84),round(.68),leaf(.95),leaf(.74)];
B.forEach((b,i)=>{b.visible=i===0;b.userData.k=i===0?1:0;S.add(b);});
S.add(new T.AmbientLight(0xffffff,.35));const dl=new T.DirectionalLight(0xfff0d8,2.2);dl.position.set(4,7,6);S.add(dl);const dl2=new T.DirectionalLight(0xffd59a,1.2);dl2.position.set(-6,3,-4);S.add(dl2);
let cur=0,want=0,vis=true,run=false,w=1,h=1;
function size(){const r=host.getBoundingClientRect();w=Math.max(1,r.width);h=Math.max(1,r.height);R.setSize(w,h,false);cam.aspect=w/h;const far=w/h<.8?15:12;cam.position.set(0,2.8,far);cam.lookAt(0,1.8,0);cam.updateProjectionMatrix();}
function frame(now){const t=now/1000;if(!reduce){want=Math.min(4,Math.floor(prog()*5));if(want!==cur){cur=want;show(cur);}}
 B.forEach((b,i)=>{const tgt=i===cur?1:0;b.userData.k+=(tgt-b.userData.k)*.12;const k=b.userData.k;b.visible=k>.12&&(i===cur||k>.35);const e=k*k*(3-2*k);b.scale.setScalar((i<3?[1,.84,.68][i]:[.95,.74][i-3])*(.15+.85*e));b.position.y=(1-e)*-.8;b.rotation.y=reduce?-.5:t*.45+(1-e)*2;
  b.traverse(m=>{if(m.material&&m.material!==glass&&m.material!==syrup){}});});
 slice.rotation.y=reduce?0:t*.08;R.render(S,cam);}
function loop(n){if(!vis){run=false;return;}frame(n);requestAnimationFrame(loop);}
function start(){if(!run){run=true;requestAnimationFrame(loop);}}
size();new ResizeObserver(()=>{size();if(reduce)frame(0);}).observe(host);
if(reduce){B.forEach((b,i)=>b.userData.k=i===0?1:0);frame(0);return;}
new IntersectionObserver(es=>{vis=es[0].isIntersecting;if(vis)start();}).observe(host);start();
document.addEventListener('visibilitychange',()=>{vis=!document.hidden;if(vis)start();});
})();
"""

SCRIPT = f"""
catalogue({json.dumps(ITEMS)},{json.dumps(CATS)},{json.dumps(ICONS)},"#contact",{json.dumps(COLORS)});
{{const A={json.dumps(STAGES)},box=$('#stagecard');
toggle('[data-toggle]',(i)=>{{const a=A[i];box.innerHTML='<span class="k">'+String(i+1).padStart(2,'0')+' / '+a[0]+'</span><h3>'+a[1]+'</h3><p>'+a[2]+'</p>';}});}}
""" + SPIN_JS

PROTO = '<b>Prototype concept.</b> Not the official Running Tree Sugarhouse website. Unofficial redesign by Sandeep Ravindran, independent IT consultant, built from public information on their Google Site. Demo only.'

def build():
    leaf, _, _ = photo("m-leafbottle", 900, 68)
    body = (BODY.replace("__SEARCH__", SEARCH_ICON).replace("__LOGO__", LOGO)
            .replace("__IMG1__", img("m-snowhouse", "Wooden sugar shack in the snow with steam rising and a sap bucket on a tree", 900))
            .replace("__IMG2__", "__LEAFIMG__")
            .replace("__IMG3__", img("m-honey", "Glass bottles of maple syrup on a wooden slice with a spoon of syrup", 900))
            .replace("__IMG4__", img("m-bucket", "Sap buckets hanging on an old maple tree in the snow", 1000)))
    body = body.replace("__LEAFIMG__", f'<img src="{leaf}" alt="Maple syrup in leaf-shaped glass bottles" loading="lazy" decoding="async">')
    html = page(title="Running Tree Sugarhouse Concept", theme_css=THEME, extra_css=CSS.replace("__LEAF__", leaf), proto_html=PROTO, logo_svg=LOGO,
                name="Running Tree Sugarhouse", sub_name="", links=[("Bottles", "bottles"), ("Tree to bottle", "season"), ("Our story", "family"), ("Contact", "contact")],
                cta=("Order syrup", "bottles"), body=body, script=SCRIPT)
    return finish(html, FONT, three=True)

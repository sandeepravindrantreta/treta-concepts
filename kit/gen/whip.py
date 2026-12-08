import json
import b2common
from base import page, SEARCH_ICON
from b2common import img, photo, finish
b2common.RAW = "/home/claude/b3/raw/"

FONT = "https://fonts.googleapis.com/css2?family=Roboto+Slab:wght@500;600;700;800&family=Nunito+Sans:wght@400;600;700&display=swap"

THEME = """
:root{color-scheme:light;--bg:#faf5ea;--ink:#2a1a10;--mute:#5d4a3a;--mute2:#66523f;--line:rgba(42,26,16,.12);--line2:rgba(42,26,16,.22);
--card:#fffdf8;--hover:rgba(204,0,0,.05);--btn:#cc0000;--btnInk:#fff;--glow:rgba(232,185,35,.3);--accent:#cc0000;
--win:#fffdf8;--winBar:#f3e9d4;--protoBg:#1d120b;--protoInk:#f0e2c8;--figInk:#5d4a3a;--figFace:rgba(107,58,30,.05);
--c1:#cc0000;--c2:#22533b;--c3:#e8b923;--c4:#6b3a1e;--c5:#a8642b}
"""

CSS = r"""
body{font-family:"Nunito Sans",system-ui,sans-serif;font-size:16.5px}
h1,h2,h3,.logo span{font-family:"Roboto Slab",Georgia,serif;letter-spacing:-.01em}
h1,h2{font-weight:800}h3{font-weight:700}
h1 .m,h2 .m{color:var(--c1)}
.btn{font-family:"Nunito Sans",sans-serif;font-weight:700;border-radius:6px}
.btn.sec{background:transparent;color:var(--ink);border-color:var(--line2)}
.kicker{color:var(--c2);font-weight:700}
.nav{border-bottom:4px solid var(--c3)}
/* plait hero (pinned) */
.plait{position:relative;height:250vh;background:linear-gradient(#f3e9d4,#faf5ea)}
.pin{position:sticky;top:68px;height:calc(100vh - 68px);min-height:560px;overflow:hidden}
.pin .wrap{height:100%;display:grid;grid-template-rows:auto minmax(0,1fr) auto;gap:6px;padding-top:clamp(18px,3vh,40px);padding-bottom:14px}
.htop{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,.9fr);gap:24px;align-items:end}
.htop h1{font-size:clamp(34px,4.2vw,58px);line-height:1.04}
.htop .sub{color:var(--mute);font-size:16.5px;max-width:46ch;margin:0}
.htop .cta{display:flex;gap:10px;flex-wrap:wrap;margin-top:18px}
.eyebrow{display:inline-block;font:700 13px "Nunito Sans",sans-serif;letter-spacing:.14em;text-transform:uppercase;color:var(--c2);margin-bottom:12px}
.stage{position:relative;min-height:220px}
#whip{position:absolute;inset:0;width:100%;height:100%}
.read{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:12px;border-top:2px solid var(--ink);padding-top:12px}
.read b{font:800 24px "Roboto Slab",serif}.read span{color:var(--mute)}
.read .pr{font:800 24px "Roboto Slab",serif;color:var(--c1)}
.strands{display:flex;gap:6px}.strands i{font-style:normal;font:700 13px "Nunito Sans",sans-serif;border:1.5px solid var(--line2);border-radius:999px;padding:4px 10px;color:var(--mute)}
.strands i.on{background:var(--c2);border-color:var(--c2);color:#fff}
/* photos */
.ph{position:relative;aspect-ratio:4/3;border-radius:8px;overflow:hidden;margin:-8px -8px 14px;background:#e9dcc2}
.ph img{width:100%;height:100%;object-fit:cover;display:block}
.ph .fignum{position:absolute;left:10px;top:10px;border-radius:4px;padding:2px 8px;font:700 13px ui-monospace,Menlo,monospace;color:var(--c4)}
.cell{border-radius:10px}.cell h3{font-size:20px}
.stats strong{font-family:"Roboto Slab",serif;color:var(--sc)}
.stats div:nth-child(1){--sc:var(--c1)}.stats div:nth-child(2){--sc:var(--c2)}.stats div:nth-child(3){--sc:var(--c4)}.stats div:nth-child(4){--sc:#8a6a00}
.chips button[aria-pressed=true]{background:var(--c2);border-color:var(--c2);color:#fff}
/* green band: whip finder */
.bush{background:radial-gradient(50% 80% at 85% 15%,rgba(232,185,35,.25),transparent 70%),linear-gradient(160deg,#15382a,#22533b 60%,#1a4230);color:#efe6d2}
.bush h2{color:#fff}.bush h2 .m{color:#ffd65a}.bush p{color:#d8e3d8}.bush .kicker{color:#ffd65a}
.bush .seg{background:rgba(255,255,255,.08);border-color:rgba(255,255,255,.22);border-radius:8px}
.bush .seg button{color:#efe6d2;border-radius:6px;min-height:44px;font-weight:700}
.bush .seg button[aria-pressed=true]{background:#ffd65a;color:#15382a}
.pick{background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.2);border-radius:14px;padding:clamp(22px,3vw,34px);min-height:240px;display:flex;flex-direction:column;gap:10px}
.pick .k{font:700 13px ui-monospace,Menlo,monospace;color:#ffd65a}.pick h3{color:#fff;font-size:clamp(22px,2.2vw,28px);margin:0}
.pick .pr{font:800 30px "Roboto Slab",serif;color:#ffd65a}.pick p{margin:0}
.seg{flex-wrap:wrap}
.pic{border-radius:12px;overflow:hidden;aspect-ratio:4/3}.pic img{width:100%;height:100%;object-fit:cover;display:block}
/* order mockup */
.app{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);font-size:14px}
.app .l{padding:18px;border-right:1px solid var(--line);display:grid;gap:12px;align-content:start}
.app .r{padding:18px;display:grid;gap:10px;align-content:start}
.app .h4{margin:0;font:800 18px "Roboto Slab",serif}
.opt{display:flex;flex-wrap:wrap;gap:6px}.opt span{border:1px solid var(--line2);border-radius:6px;padding:6px 10px;font-size:13px;color:var(--mute)}
.opt span.on{border-color:var(--c2);background:var(--c2);color:#fff}
.app small{color:var(--mute);font-size:13px}
.app .row2{display:flex;justify-content:space-between;color:var(--mute)}.app .row2 b{color:var(--ink)}
.app .tot{border-top:1px solid var(--line);padding-top:10px;font-weight:700}
.app .fake{border-radius:6px;background:var(--c1);color:#fff;text-align:center;padding:11px;font-weight:700}
.cards3 .panel{border-top:4px solid var(--c3);border-radius:8px}
.final .wrap{background:linear-gradient(135deg,#2a1a10,#6b3a1e 55%,#cc0000);border-radius:14px;padding-top:48px;padding-bottom:48px}
.final h2{color:#fff}.final h2 .m{color:#ffd65a}.final .btn{background:#ffd65a;color:#2a1a10;border-color:#ffd65a}.final .btn.sec{background:transparent;color:#fff;border-color:rgba(255,255,255,.5)}
.credit{font-size:13px;color:var(--mute2)}
@media(max-width:900px){.plait{height:220vh}.htop{grid-template-columns:minmax(0,1fr);gap:8px}.htop h1{font-size:clamp(30px,8vw,40px)}.htop .sub{font-size:15px}.read b,.read .pr{font-size:19px}}
@media(max-height:760px) and (max-width:900px){.htop .sub{display:none}}
@media(max-width:700px){.app{grid-template-columns:minmax(0,1fr)}.app .r{border-top:1px solid var(--line)}.app .l{border-right:0}.strands{display:none}}
@media(max-width:600px){footer .wrap>div:first-child{grid-column:1/-1}footer .wrap>div>a{display:flex;align-items:center;min-height:44px}.read{padding-bottom:52px}.read .pr{width:100%;text-align:right}}
@media(prefers-reduced-motion:reduce){.plait{height:auto}.pin{position:relative;top:0;height:auto;min-height:0}.stage{height:320px}}
:focus-visible{outline:2px solid var(--c1)!important;outline-offset:2px}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
"""

LOGO = ('<svg viewBox="0 0 28 28" aria-hidden="true"><rect width="28" height="28" rx="6" fill="#cc0000"/>'
        '<path d="M6 21c3-8 8-12 16-13" stroke="#ffd65a" stroke-width="3" fill="none" stroke-linecap="round"/><path d="M22 8c1.5 0 2.5.6 3 1.6" stroke="#fff" stroke-width="1.4" fill="none" stroke-linecap="round"/><circle cx="6" cy="21" r="2.6" fill="#fff"/></svg>')

ICONS = {
 "bull": '<path d="M3 14c2-6 6-9 12-10"/><circle cx="3" cy="14" r="1.6"/>',
 "stock": '<path d="M2.5 15.5 7 11"/><path d="M7 11c3-3 6-5 9-5.5"/><rect x="1.5" y="13.5" width="3" height="3" rx=".8"/>',
 "kid": '<path d="M4 13c2-4 5-6 9-6.5"/><circle cx="4" cy="13" r="1.4"/>',
}
ICONS = {k: f'<svg viewBox="0 0 18 18" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round">{v}</svg>' for k, v in ICONS.items()}

ITEMS = [
 ["4 ft x 8 plait kangaroo hide bullwhip", "Kangaroo bullwhips", "Very fast action. AUD $397.60", "bull"],
 ["6 ft x 8 plait kangaroo hide bullwhip", "Kangaroo bullwhips", "AUD $461.44", "bull"],
 ["6 ft x 12 plait kangaroo hide bullwhip", "Kangaroo bullwhips", "AUD $589.12", "bull"],
 ["8 ft x 12 plait kangaroo hide bullwhip", "Kangaroo bullwhips", "AUD $644.00", "bull"],
 ["12 ft x 12 plait kangaroo hide bullwhip", "Kangaroo bullwhips", "AUD $926.24", "bull"],
 ["7 ft x 12 plait red hide bullwhip", "Red hide bullwhips", "Chosen by cattlemen to work on foot. AUD $511.84", "bull"],
 ["9 ft x 12 plait red hide bullwhip", "Red hide bullwhips", "Ideal for working from the saddle. AUD $576.80", "bull"],
 ["5 ft x 4 plait kangaroo hide stockwhip", "Kangaroo stockwhips", "AUD $292.32", "stock"],
 ["6 ft x 8 plait kangaroo hide stockwhip", "Kangaroo stockwhips", "Loaded and balanced full plait handle. AUD $584.64", "stock"],
 ["7 ft x 12 plait kangaroo hide stockwhip", "Kangaroo stockwhips", "The usual pick for use from the saddle. AUD $645.12", "stock"],
 ["8 ft x 12 plait kangaroo hide stockwhip", "Kangaroo stockwhips", "Keeps wild cattle at their distance. AUD $672.00", "stock"],
 ["4 ft x 4 plait red hide yard whip", "Red hide stockwhips", "AUD $182.56", "stock"],
 ["6 ft x 4 plait red hide stockwhip", "Red hide stockwhips", "AUD $232.96", "stock"],
 ["3 ft x 4 plait red hide kids whip", "Red hide stockwhips", "AUD $151.20", "kid"],
]
CATS = ["All", "Kangaroo bullwhips", "Red hide bullwhips", "Kangaroo stockwhips", "Red hide stockwhips"]
COLORS = {"Kangaroo bullwhips": "#cc0000", "Red hide bullwhips": "#6b3a1e", "Kangaroo stockwhips": "#22533b", "Red hide stockwhips": "#7a5a00"}

PICKS = [
 ["WORKING ON FOOT", "7 ft x 12 plait red hide bullwhip", "AUD $511.84", "The length cattlemen in Australia choose to work on foot. A smooth, flowing 12 plait."],
 ["FROM THE SADDLE", "7 ft x 12 plait kangaroo hide stockwhip", "AUD $645.12", "On a full plait handle. Free flowing with total accuracy, and the usual choice from the saddle."],
 ["WILD CATTLE", "8 ft x 12 plait kangaroo hide stockwhip", "AUD $672.00", "A bit more distance between you and the target, to keep wild cattle back."],
 ["FIRST WHIP", "3 ft x 4 plait red hide kids whip", "AUD $151.20", "A short whip for young hands. Short whips are fast, so choose the length with care."],
]

BODY = """
<section class="plait" id="top" aria-label="Introduction">
 <div class="pin"><div class="wrap">
  <div class="htop">
   <div class="rv"><span class="eyebrow">Five generations of whipmakers &middot; Macleay Island, QLD</span>
    <h1>Hand-plaited whips, <span class="m">built to fit you.</span></h1></div>
   <div class="rv"><p class="sub">Bullwhips and stockwhips in kangaroo or red hide, custom built to your hand size, weight and the work you do. Made by Gayle Nemeth on Moreton Bay.</p>
    <div class="cta"><a class="btn" href="#range">See the range <span class="ar" aria-hidden="true">&rarr;</span></a><a class="btn sec" href="#finder">Which whip for me?</a></div></div>
  </div>
  <div class="stage"><canvas id="whip" role="img" aria-label="A plaited whip that gains more strands, from 4 to 8 to 12, as you scroll"></canvas></div>
  <div class="read" aria-live="polite"><div><b id="wN">4 plait</b> <span id="wT">Kangaroo hide stockwhip</span></div><div class="strands" id="wS"><i class="on">4</i><i>8</i><i>12</i></div><div class="pr" id="wP">from AUD $271.04</div></div>
 </div></div>
</section>

<section class="logos" aria-label="Whips and hides"><div class="wrap">
 <span>Kangaroo hide bullwhips</span><span>Red hide bullwhips</span><span>Stockwhips</span><span>Whip kits</span><span>Two-tone colours</span><span>Kids whips</span>
</div></section>

<section class="band"><div class="wrap">
 <h2 class="rv">More strands, <span class="m">more flow.</span></h2>
 <p class="rv" style="color:var(--mute);max-width:60ch;margin-top:10px">A whip is like a chain: the more links it has, the more fluidly it moves. Kangaroo hide is the strongest leather for its weight, so it takes the finest strands.</p>
 <div class="bento">
  <div class="cell tint rv" style="--c:var(--c1)"><div class="ph">__IMG1__<span class="fignum">FIG 0.1</span></div><h3>Bullwhips</h3><p>Loaded and balanced, with the weight in the belly and a weighted grip that puts control in your palm.</p></div>
  <div class="cell tint rv" style="--c:var(--c2)"><div class="ph">__IMG2__<span class="fignum">FIG 0.2</span></div><h3>Stockwhips</h3><p>Real Australian stockwhips, in 4, 8 and 12 plait, made for working cattle from the saddle or on foot.</p></div>
  <div class="cell tint rv" style="--c:var(--c4)"><div class="ph">__IMG3__<span class="fignum">FIG 0.3</span></div><h3>Hand-selected hides</h3><p>Every hide is picked by hand for strength and to be free of stretch and blemishes.</p></div>
 </div>
 <div class="stats rv"><div><strong>1846</strong><span>Joseph Nemeth arrives in Moreton Bay</span></div><div><strong>5th</strong><span>Generation whipmaker</span></div><div><strong>2004</strong><span>Queensland Excellence in Export Award</span></div><div><strong>3 wks</strong><span>Usual time from order to delivery</span></div></div>
</div></section>

<section class="band bush" id="finder"><div class="wrap split">
 <div class="rv"><span class="kicker">WHICH WHIP FOR ME?</span>
  <h2>Tell us the job, <span class="m">we'll match the whip.</span></h2>
  <p style="margin-top:16px;max-width:44ch">Short whips are fast, longer whips are slower. Pick how you'll use it.</p>
  <div class="seg" data-toggle role="group" aria-label="Use"><button type="button" aria-pressed="true">On foot</button><button type="button" aria-pressed="false">From the saddle</button><button type="button" aria-pressed="false">Wild cattle</button><button type="button" aria-pressed="false">First whip</button></div></div>
 <div class="pick rv" id="pick" data-toggle-target aria-live="polite"></div>
</div></section>

<section class="band" id="range"><div class="wrap">
 <div class="head rv"><div><h2>The range, <span class="m">priced up front.</span></h2><p>Filter by type or search a length. Prices in Australian dollars from the current site; add $30 for two-tone.</p></div></div>
 <label for="q" class="sr">Search whips</label>
 <div class="tools rv"><div class="chips" id="chips" role="group" aria-label="Filter by type"></div>
  <label class="search">__SEARCH__<input id="q" type="search" placeholder="Search 8 ft, 12 plait, kids" aria-label="Search whips" autocomplete="off"></label></div>
 <div class="list" id="grid" data-grid></div>
 <p class="empty" id="empty">No match. Try "12 plait" or "red hide".</p>
</div></section>

<section class="band" id="order" style="padding-top:0"><div class="wrap">
 <div class="head rv"><div><h2>Build your whip <span class="m">in one form.</span></h2><p>Length, plait, hide, colours and hand size in one place, with prices shown in your own currency.</p></div></div>
 <div class="window rv"><div class="bar"><span class="dots"><i></i><i></i><i></i></span><span class="url">aussiewhipmaker.com/build</span></div>
  <div class="app">
   <div class="l"><h3 class="h4">Kangaroo hide bullwhip</h3>
    <div><small>Length</small><div class="opt"><span>5 ft</span><span class="on">6 ft</span><span>7 ft</span><span>8 ft</span></div></div>
    <div><small>Plait</small><div class="opt"><span>8</span><span class="on">12</span></div></div>
    <div><small>Colour</small><div class="opt"><span>Single colour</span><span class="on">Two-tone (+$30)</span></div></div>
    <div><small>Hand</small><div class="opt"><span class="on">Right</span><span>Left</span></div></div>
   </div>
   <div class="r"><h3 class="h4">Summary</h3>
    <div class="row2"><span>6 ft x 12 plait</span><b>AUD $589.12</b></div><div class="row2"><span>Two-tone</span><b>AUD $30.00</b></div>
    <div class="row2 tot"><span>Total</span><b>AUD $619.12</b></div><div class="row2"><span>Shown in</span><b>USD / GBP / EUR</b></div>
    <div class="fake" aria-hidden="true">Order (sample)</div>
   </div>
  </div></div>
 <p class="samp">Sample order screen using prices from the current site. Not live.</p>
</div></section>

<section class="band" id="story" style="padding-top:0"><div class="wrap split">
 <div class="pic rv">__IMG4__</div>
 <div class="rv"><span class="kicker">THE NEMETH FAMILY</span>
  <h2>Since a soldier saddler <span class="m">landed in 1846.</span></h2>
  <p style="color:var(--mute);margin-top:16px;max-width:48ch">Joseph Nemeth, soldier, saddler and whipmaker, arrived in Australia in 1846, not far from where the workshop sits today on Macleay Island in Moreton Bay. Gayle Nemeth is the fifth generation to carry on the family trade.</p>
  <p style="color:var(--mute);margin-top:12px;max-width:48ch">They make the real Australian stockwhip, the kind made famous at the Sydney 2000 Olympic Games Opening Ceremony, and the workshop now supplies the Australian Stockman's Hall of Fame.</p></div>
</div></section>

<section class="band" id="contact" style="padding-top:0"><div class="wrap">
 <h2 class="rv">Talk to Gayle <span class="m">before you order.</span></h2>
 <div class="cards3">
  <div class="panel rv"><span class="kicker">WORKSHOP</span><p><strong>Aussie Whip Maker</strong></p><p>20 Wake St, Macleay Island, Queensland 4184, Australia</p></div>
  <div class="panel rv"><span class="kicker">PHONE AND EMAIL</span><p>(07) 3409 4019</p><p>International +61 7 3409 4019</p><p>whipmaker@aussiewhipmaker.com</p></div>
  <div class="panel rv"><span class="kicker">HOURS AND PAYMENT</span><p>7 days, 8am to 8pm (Queensland time)</p><p>PayPal, direct deposit, Visa or MasterCard</p></div>
 </div>
 <div class="note rv"><h3>What this concept changes</h3><ul>
  <li>The site says "169 years later" and "&copy; Copyright 2015". Counting from 1846, it is 180 years now.</li>
  <li>It still lists a Skype contact, a service Microsoft has since shut down.</li>
  <li>One page title says "Since 1845", while the About page says 1846.</li>
  <li>Prices are only in Australian dollars, with a link out to a currency converter. Here the order form can show local prices.</li></ul></div>
</div></section>

<section class="band final"><div class="wrap">
 <h2 class="rv" style="max-width:20ch">A whip that falls straight and true. <span class="m">Built for you.</span></h2>
 <div class="rv" style="display:flex;gap:10px;flex-wrap:wrap"><a class="btn" href="#range">See the range <span class="ar" aria-hidden="true">&rarr;</span></a><a class="btn sec" href="#contact">Contact</a></div>
</div></section>

<footer><div class="wrap">
 <div><a class="logo" href="#top" style="margin-bottom:10px">__LOGO__<span>Aussie Whip Maker</span></a><p style="max-width:32ch">Custom hand-plaited bullwhips and stockwhips by Gayle Nemeth.</p></div>
 <div><h4>Whips</h4><a href="#range">Bullwhips</a><a href="#range">Stockwhips</a><a href="#finder">Which whip?</a></div>
 <div><h4>About</h4><a href="#story">Our story</a><a href="#order">How to order</a></div>
 <div><h4>Contact</h4><a href="#contact">(07) 3409 4019</a><a href="#contact">whipmaker@aussiewhipmaker.com</a></div>
 <div class="legal"><span>Prototype by Dhruva Sandeep, Treta Partners. Not affiliated with Aussie Whip Maker or G. J. Nemeth.</span><span class="credit">Photos: Bailey Alexander, Ric Matkowski, Alexander Kirov (Unsplash).</span></div>
</div></footer>
"""

WHIP_JS = r"""
(function(){
const cv=$('#whip'),sec=$('#top');if(!cv)return;const ctx=cv.getContext('2d');
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
const INFO={4:["4 plait","Kangaroo hide stockwhip","from AUD $271.04"],8:["8 plait","Kangaroo hide bullwhip","from AUD $397.60"],12:["12 plait","Kangaroo hide bullwhip","from AUD $558.88"]};
const wN=$('#wN'),wT=$('#wT'),wP=$('#wP'),tags=[...document.querySelectorAll('#wS i')];
let W=1,H=1,dpr=1,cur=0,shown=4,vis=true,run=false;
function size(){const r=cv.getBoundingClientRect();dpr=Math.min(devicePixelRatio||1,2);W=Math.max(1,r.width);H=Math.max(1,r.height);cv.width=W*dpr;cv.height=H*dpr;ctx.setTransform(dpr,0,0,dpr,0,0);}
function prog(){const r=sec.getBoundingClientRect(),s=r.height-innerHeight;return s>0?Math.min(1,Math.max(0,-r.top/s)):0;}
function bez(a,b,c,d,t){const u=1-t;return u*u*u*a+3*u*u*t*b+3*u*t*t*c+t*t*t*d;}
function draw(N,t){ctx.clearRect(0,0,W,H);const sw=Math.sin(t*.8)*.04;
 const P=[[.04*W,.72*H],[.3*W,(.05+sw)*H],[.62*W,(1.05-sw)*H],[.95*W,.32*H]];
 const pts=[];const n=420;for(let i=0;i<=n;i++){const s=i/n;pts.push([bez(P[0][0],P[1][0],P[2][0],P[3][0],s),bez(P[0][1],P[1][1],P[2][1],P[3][1],s)]);}
 const len=[0];for(let i=1;i<=n;i++){len.push(len[i-1]+Math.hypot(pts[i][0]-pts[i-1][0],pts[i][1]-pts[i-1][1]));}const L=len[n];
 const w0=Math.min(H*.13,W*.035),M=N/2;const at=(d)=>{let i=1;while(i<n&&len[i]<d)i++;const f=(d-len[i-1])/(len[i]-len[i-1]||1);const x=pts[i-1][0]+(pts[i][0]-pts[i-1][0])*f,y=pts[i-1][1]+(pts[i][1]-pts[i-1][1])*f;const tx=pts[i][0]-pts[i-1][0],ty=pts[i][1]-pts[i-1][1],tl=Math.hypot(tx,ty)||1;return[x,y,tx/tl,ty/tl];};
 const A=['#7a3f1b','#d9a35b'],HND=['#3b1f0e','#8c5a2b'];let d=0,k=0;
 while(d<L*.965){const s=d/L,hand=s<.2,w=hand?w0*1.18:w0*(1-.78*(s-.2)/.8),seg=Math.max(1.6,w/M*1.05);const [x,y,tx,ty]=at(d+seg/2),nx=-ty,ny=tx;
  for(let j=0;j<M;j++){const o=-w/2+(j+.5)*w/M,hw=w/M/2,sh=((k+j)%2?1:-1)*seg*.45;const col=(hand?HND:A)[((j+k)>>0)%2];
   ctx.beginPath();ctx.moveTo(x+nx*(o-hw)-tx*seg/2+tx*sh,y+ny*(o-hw)-ty*seg/2+ty*sh);ctx.lineTo(x+nx*(o+hw)-tx*seg/2-tx*sh,y+ny*(o+hw)-ty*seg/2-ty*sh);
   ctx.lineTo(x+nx*(o+hw)+tx*seg/2-tx*sh,y+ny*(o+hw)+ty*seg/2-ty*sh);ctx.lineTo(x+nx*(o-hw)+tx*seg/2+tx*sh,y+ny*(o-hw)+ty*seg/2+ty*sh);ctx.closePath();
   ctx.fillStyle=col;ctx.fill();ctx.strokeStyle='rgba(30,15,5,.35)';ctx.lineWidth=.6;ctx.stroke();}
  d+=seg;k++;}
 const [kx,ky]=at(2);ctx.beginPath();ctx.arc(kx,ky,w0*.85,0,Math.PI*2);ctx.fillStyle='#2a1a10';ctx.fill();ctx.strokeStyle='#d9a35b';ctx.lineWidth=1.5;for(let a=0;a<6;a++){ctx.beginPath();ctx.arc(kx,ky,w0*.85,a,a+.6);ctx.stroke();}
 const [ex,ey,etx,ety]=at(L*.965);ctx.strokeStyle='#5a3418';ctx.lineWidth=1.6;ctx.beginPath();ctx.moveTo(ex,ey);const fx=ex+etx*W*.03,fy=ey+ety*W*.03;ctx.lineTo(fx,fy);ctx.stroke();
 ctx.strokeStyle='#e8d9bd';ctx.lineWidth=1;for(let i=-2;i<=2;i++){ctx.beginPath();ctx.moveTo(fx,fy);ctx.lineTo(fx+etx*16+(-ety)*i*3,fy+ety*16+etx*i*3);ctx.stroke();}}
function set(N){if(N===shown)return;shown=N;const f=INFO[N];wN.textContent=f[0];wT.textContent=f[1];wP.textContent=f[2];tags.forEach(t=>t.classList.toggle('on',+t.textContent===N));}
function frame(now){const p=reduce?0:prog();const N=p<.34?4:p<.67?8:12;set(N);draw(N,reduce?0:now/1000);}
function loop(n){if(!vis){run=false;return;}frame(n);requestAnimationFrame(loop);}
function start(){if(!run){run=true;requestAnimationFrame(loop);}}
size();new ResizeObserver(()=>{size();frame(0);}).observe(cv);
if(reduce){frame(0);return;}
new IntersectionObserver(es=>{vis=es[0].isIntersecting;if(vis)start();}).observe(cv);start();
})();
"""

SCRIPT = f"""
catalogue({json.dumps(ITEMS)},{json.dumps(CATS)},{json.dumps(ICONS)},"#order",{json.dumps(COLORS)});
{{const A={json.dumps(PICKS)},box=$('#pick');
toggle('[data-toggle]',(i)=>{{const a=A[i];box.innerHTML='<span class="k">'+a[0]+'</span><h3>'+a[1]+'</h3><div class="pr">'+a[2]+'</div><p>'+a[3]+'</p>';}});}}
""" + WHIP_JS

PROTO = '<b>Prototype concept.</b> Not the official Aussie Whip Maker website. Unofficial redesign by Dhruva Sandeep, Treta Partners, built from public information on aussiewhipmaker.com. Demo only.'

def build():
    body = (BODY.replace("__SEARCH__", SEARCH_ICON).replace("__LOGO__", LOGO)
            .replace("__IMG1__", img("a-sunsetride", "Two riders on horseback moving a large herd of cattle", 900))
            .replace("__IMG2__", img("a-ride", "Stockmen on horses working cattle across dry grassland", 900))
            .replace("__IMG3__", img("a-tools", "Leather pieces and leatherworking tools on a workbench", 900))
            .replace("__IMG4__", img("a-cattle", "Cattle spread across dry plains under a sunset sky", 1100)))
    html = page(title="Aussie Whip Maker Concept", theme_css=THEME, extra_css=CSS, proto_html=PROTO, logo_svg=LOGO,
                name="Aussie Whip Maker", sub_name="", links=[("Range", "range"), ("Which whip?", "finder"), ("Our story", "story"), ("Contact", "contact")],
                cta=("Order a whip", "order"), body=body, script=SCRIPT)
    return finish(html, FONT)

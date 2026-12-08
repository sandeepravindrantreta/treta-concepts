import json
from base import page, SEARCH_ICON
from b2common import img, photo, finish

FONT = "https://fonts.googleapis.com/css2?family=Raleway:wght@500;600;700;800;900&family=Lato:wght@400;700&display=swap"

THEME = """
:root{color-scheme:light;--bg:#f6f0e4;--ink:#1f1a15;--mute:#5d5247;--mute2:#5f554a;--line:rgba(31,26,21,.11);--line2:rgba(31,26,21,.22);
--card:#fffaf1;--hover:rgba(90,58,34,.06);--btn:#1f1a15;--btnInk:#f6f0e4;--glow:rgba(215,154,43,.3);--accent:#b3312a;
--win:#fffaf1;--winBar:#efe6d6;--protoBg:#1f1a15;--protoInk:#efe6d6;--figInk:#5a3a22;--figFace:rgba(90,58,34,.04);
--c1:#b3312a;--c2:#d79a2b;--c3:#4e6a35;--c4:#5a3a22;--c5:#8a5a9c}
"""

CSS = r"""
body{font-family:Lato,system-ui,sans-serif;font-size:16.5px}
h1,h2,h3,.logo span{font-family:Raleway,system-ui,sans-serif;text-transform:uppercase;letter-spacing:.02em}
h1,h2{font-weight:800;line-height:1.02}h3{font-weight:700;letter-spacing:.04em}
h2{font-size:clamp(28px,3.4vw,44px)}
h1 .m,h2 .m{color:var(--c1)}
.logo span{font-weight:800;letter-spacing:.16em;font-size:15px}
.btn{font-family:Raleway,system-ui,sans-serif;font-weight:700;text-transform:uppercase;letter-spacing:.08em;font-size:13.5px;border-radius:4px}
.btn.sec{background:transparent;color:var(--ink);border-color:var(--line2)}
.kicker{font-family:Raleway,sans-serif;font-weight:700;letter-spacing:.2em;color:var(--c1)}
/* letter portal hero */
.lp{position:relative;height:260vh;--orch:url(__ORCH__)}
.stagep{position:sticky;top:64px;height:calc(100vh - 64px);min-height:560px;overflow:hidden;display:grid;place-items:center;background:var(--bg)}
.lp .full{position:absolute;inset:0;background:var(--orch) center/cover;opacity:0;will-change:opacity}
.lp .full::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(20,16,12,.15),rgba(20,16,12,.6))}
.lp .inner{position:relative;z-index:2;text-align:center;width:min(1180px,92vw)}
.lp .eb{font:700 13px Raleway,sans-serif;letter-spacing:.24em;text-transform:uppercase;color:var(--c4);will-change:opacity}
.word{display:block;font:900 clamp(96px,23vw,330px)/.86 Raleway,"Arial Black",system-ui,sans-serif;letter-spacing:-.02em;text-transform:uppercase;margin:14px 0 18px;
 background:var(--orch) 50% 60%/cover;-webkit-background-clip:text;background-clip:text;color:transparent;transform-origin:15% 55%}
.lp .below{will-change:opacity}
.lp .below p{color:var(--mute);font-size:18px;max-width:48ch;margin:0 auto}
.lp .below .cta{display:flex;gap:10px;justify-content:center;flex-wrap:wrap;margin-top:24px}
.lp .over{position:absolute;z-index:3;left:0;right:0;bottom:12%;text-align:center;color:#fff;opacity:0;padding:0 6vw;will-change:opacity}
.lp .over h2{color:#fff;font-size:clamp(28px,4vw,54px)}.lp .over h2 .m{color:#f3c56a}
.lp .over p{color:#f4ead9;font-size:17px;margin:12px auto 0;max-width:46ch}
/* photos */
.ph{position:relative;aspect-ratio:4/3;border-radius:6px;overflow:hidden;margin:-8px -8px 14px;background:#e9dfcc}
.ph img{width:100%;height:100%;object-fit:cover;display:block}
.ph .fignum{position:absolute;left:10px;top:10px;background:rgba(246,240,228,.95);border-radius:4px;padding:2px 8px;font:700 13px ui-monospace,Menlo,monospace;color:var(--c4)}
.cell{border-radius:10px}.cell h3{font-size:18px}
.stats strong{font-family:Raleway,sans-serif;font-weight:900;color:var(--sc)}
.stats div:nth-child(1){--sc:var(--c1)}.stats div:nth-child(2){--sc:var(--c4)}.stats div:nth-child(3){--sc:var(--c3)}.stats div:nth-child(4){--sc:var(--c2)}
.chips button{font-family:Raleway,sans-serif;font-weight:700;letter-spacing:.04em}
.chips button[aria-pressed=true]{background:var(--ink);border-color:var(--ink);color:var(--bg)}
.fine{font-size:13px;color:var(--mute2);margin-top:12px}
/* shop mockup */
.shopg{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px;padding:18px}
.pc{border:1px solid var(--line);border-radius:8px;overflow:hidden;background:#fff}
.pc .bx{height:120px;display:grid;place-items:center;background:linear-gradient(160deg,#f3e3c2,#e2c48c)}
.pc .bx i{display:block;width:70px;height:84px;border-radius:6px;background:linear-gradient(160deg,#c8955a,#8b5a2b);box-shadow:inset 0 0 0 3px rgba(255,255,255,.25);position:relative}
.pc .bx i::after{content:"";position:absolute;left:24px;bottom:-8px;width:22px;height:12px;border-radius:3px;background:#1f1a15}
.pc .b{padding:12px}.pc .b b{display:block;font:800 14px Raleway,sans-serif;text-transform:uppercase;letter-spacing:.04em}
.pc .b span{display:block;color:var(--mute);font-size:13px;margin-top:2px}
.pc .sz{display:flex;gap:6px;margin-top:10px}.pc .sz em{font-style:normal;font-size:13px;border:1px solid var(--line2);border-radius:4px;padding:4px 8px}.pc .sz em.on{background:var(--ink);color:#fff;border-color:var(--ink)}
/* oak band */
.oak{background:radial-gradient(50% 80% at 85% 20%,rgba(215,154,43,.3),transparent 70%),linear-gradient(160deg,#2b1c10,#5a3a22 60%,#3a2615);color:#f1e6d3}
.oak h2{color:#fff}.oak h2 .m{color:#f3c56a}.oak p{color:#e5d7c0}.oak .kicker{color:#f3c56a}
.oak .seg{background:rgba(255,255,255,.08);border-color:rgba(255,255,255,.2);border-radius:6px}
.oak .seg button{color:#f1e6d3;border-radius:4px;min-height:44px;font-family:Raleway,sans-serif;font-weight:700;letter-spacing:.06em;text-transform:uppercase;font-size:13px}
.oak .seg button[aria-pressed=true]{background:#f1e6d3;color:#2b1c10}
.hours{background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.18);border-radius:10px;padding:clamp(20px,3vw,32px);min-height:240px}
.hours h3{color:#fff;font-size:20px;margin-bottom:12px}
.hours dl{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:10px 18px;margin:0}
.hours dt{color:#e5d7c0}.hours dd{margin:0;font-weight:700;color:#fff;text-align:right}
.goods{display:flex;flex-wrap:wrap;gap:6px;margin-top:20px}.goods span{border:1px solid rgba(241,230,211,.35);border-radius:4px;padding:5px 10px;font-size:14px}
.pic{border-radius:10px;overflow:hidden;aspect-ratio:4/3}.pic img{width:100%;height:100%;object-fit:cover;display:block}
.cards3 .panel{border-top:3px solid var(--c1);border-radius:8px}
.final .wrap{background:linear-gradient(135deg,#1f1a15,#5a3a22 60%,#b3312a);border-radius:12px;padding-top:48px;padding-bottom:48px}
.final h2{color:#fff}.final h2 .m{color:#f3c56a}.final .btn{background:#f6f0e4;color:#1f1a15;border-color:#f6f0e4}.final .btn.sec{background:transparent;color:#fff;border-color:rgba(255,255,255,.5)}
.credit{font-size:13px;color:var(--mute2)}
.age{font-size:13px;color:var(--mute2)}
@media(max-width:900px){.shopg{grid-template-columns:repeat(2,minmax(0,1fr))}.lp{height:220vh}.lp .below p{font-size:16px}}
@media(max-width:560px){.shopg{grid-template-columns:minmax(0,1fr)}.word{margin:10px 0 14px}}
@media(max-width:600px){footer .wrap>div:first-child{grid-column:1/-1}footer .wrap>div>a{display:flex;align-items:center;min-height:44px}}
@media(prefers-reduced-motion:reduce){.lp{height:auto}.stagep{position:relative;top:0;height:auto;min-height:0;padding:64px 0}.lp .over{display:none}}
:focus-visible{outline:2px solid var(--c1)!important;outline-offset:2px}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
"""

LOGO = ('<svg viewBox="0 0 28 28" aria-hidden="true"><circle cx="14" cy="14" r="13" fill="#1f1a15"/>'
        '<path d="M14 9.5c-2.4-1.6-6.5-.8-6.5 4.2 0 4 2.7 7.3 4.6 7.3.9 0 1.2-.5 1.9-.5s1 .5 1.9.5c1.9 0 4.6-3.3 4.6-7.3 0-5-4.1-5.8-6.5-4.2z" fill="#b3312a"/>'
        '<path d="M14 9.6c.2-1.9 1-3 2.4-3.6" stroke="#f6f0e4" stroke-width="1.2" fill="none" stroke-linecap="round"/><path d="M14.8 7.6c1.4-.9 3-.6 3.6.2-1.1.7-2.6.6-3.6-.2z" fill="#d79a2b"/></svg>')

ICONS = {
 "drop": '<path d="M9 2.5S4.5 8 4.5 11a4.5 4.5 0 0 0 9 0C13.5 8 9 2.5 9 2.5z"/>',
 "apple": '<path d="M9 6c-2-1.3-5.5-.6-5.5 3.5 0 3.3 2.2 6 3.8 6 .8 0 1-.4 1.7-.4s.9.4 1.7.4c1.6 0 3.8-2.7 3.8-6C14.5 5.4 11 4.7 9 6z"/><path d="M9 6c.1-1.5.8-2.5 2-3"/>',
 "glass": '<path d="M5 2.5h8l-1 13H6z"/><path d="M5.4 7h7.2"/>',
}
ICONS = {k: f'<svg viewBox="0 0 18 18" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round">{v}</svg>' for k, v in ICONS.items()}

ITEMS = [
 ["Brown's Apple", "Crisp & dry", "Bred in Devon. Crisp and acidic with elderflower overtones.", "apple"],
 ["Loyal Drain (Red Jersey)", "Bittersweet", "From the Shepton Mallet area. Lots of tannin and a smoky finish.", "apple"],
 ["Tremlett's Bitter", "Crisp & dry", "Sharp and dry without too much acidity. A butterscotch aftertaste.", "apple"],
 ["Port Wine of Glastonbury", "Light & easy", "From orchards below Glastonbury Tor. A session cider with lemony tones.", "apple"],
 ["Yarlington Mill", "Rich & rounded", "Full bodied with a rich, fruity sweetness.", "apple"],
 ["Slack-ma-Girdle", "Wine-like", "Fruity on the nose with an intriguing walnut aftertaste.", "apple"],
 ["Dunkerton's Late Sweet", "Sweet", "From Baltonsborough. Honeyed, fruity and smooth.", "apple"],
 ["Dabinett", "Rich & rounded", "Found by William Dabinett of Somerset. Rounded, with a sweet fruity astringency.", "apple"],
 ["Kingston Black", "Rich & rounded", "Somerset, late 19th century. Copper coloured and almost velvety.", "apple"],
 ["Morgan Sweet", "Light & easy", "An early 18th-century Somerset apple. Refreshing and light.", "apple"],
 ["Porter's Perfection", "Wine-like", "From East Lambrook. A pinky hue and a very crisp, wine-like taste.", "apple"],
 ["Vilberie", "Crisp & dry", "From Brittany via Hereford. Dry and drinkable with an interesting finish.", "apple"],
]
CATS = ["All", "Crisp & dry", "Light & easy", "Rich & rounded", "Bittersweet", "Wine-like", "Sweet"]
COLORS = {"Crisp & dry": "#4e6a35", "Light & easy": "#8c5f0c", "Rich & rounded": "#5a3a22", "Bittersweet": "#8a5a9c", "Wine-like": "#b3312a", "Sweet": "#8f530d"}

HOURS = [
 ["Summer", [["Weekdays", "9.00am - 5.00pm"], ["Saturdays", "9.00am - 5.00pm"], ["Sundays", "10.00am - 12.30pm"]]],
 ["Winter", [["Weekdays", "9.00am - 5.00pm"], ["Saturdays", "9.00am - 4.30pm"], ["Sundays", "10.00am - 12.30pm"]]],
 ["Bank holidays", [["Spring and summer bank holidays", "10.00am - 12.30pm"]]],
]

SHOP = [["Kingston Black", "Bag in box", "&pound;39 - &pound;63"], ["Vintage Dry", "Bag in box", "&pound;37 - &pound;60"], ["Slack-ma-Girdle", "Bag in box", "&pound;39 - &pound;63"],
        ["Glastonbury Gold", "Bag in box", "&pound;39 - &pound;63"], ["Vintage Medium", "Bag in box", "&pound;37 - &pound;60"], ["Blended Farmhouse Perry", "Bag in box", "&pound;42 - &pound;70"]]
shop_html = "".join(f'<div class="pc"><div class="bx"><i></i></div><div class="b"><b>{n}</b><span>{t} &middot; {p}</span><div class="sz"><em class="on">Small</em><em>Large</em></div></div></div>' for n, t, p in SHOP)

BODY = """
<section class="lp" id="top" aria-label="Introduction">
 <div class="stagep">
  <div class="full" id="full" aria-hidden="true"></div>
  <div class="inner">
   <p class="eb" id="eb">Farmhouse cider from Street, Somerset &middot; since 1841</p>
   <h1 class="sr">Hecks Cider, farmhouse cider made in Somerset since 1841</h1>
   <span class="word" id="word" aria-hidden="true">Hecks</span>
   <div class="below" id="below"><p>Six generations of the Hecks family, blending apples from local orchards and fermenting in oak barrels. Sold draught from the wood.</p>
    <div class="cta"><a class="btn" href="#varieties">Find your cider <span class="ar" aria-hidden="true">&rarr;</span></a><a class="btn sec" href="#farmshop">Visit the farm shop</a></div></div>
  </div>
  <div class="over" id="over"><h2>Five orchards. <span class="m">One way of making cider.</span></h2><p>Unsprayed, unfertilised, and kept short by sheep. They supply about 70 to 80 percent of the fruit.</p></div>
 </div>
</section>

<section class="logos" aria-label="Single varieties"><div class="wrap">
 <span>Kingston Black</span><span>Dabinett</span><span>Yarlington Mill</span><span>Slack-ma-Girdle</span><span>Port Wine of Glastonbury</span><span>Tremlett's Bitter</span><span>Morgan Sweet</span><span>Vilberie</span>
</div></section>

<section class="band"><div class="wrap">
 <h2 class="rv">Made the farmhouse way <span class="m">since 1841.</span></h2>
 <div class="bento">
  <div class="cell tint rv" style="--c:var(--c2)"><div class="ph">__IMG1__<span class="fignum">FIG 0.1</span></div><h3>From the wood</h3><p>Sweet, medium or dry. All fermented in oak barrels and sold draught from the wood.</p></div>
  <div class="cell tint rv" style="--c:var(--c3)"><div class="ph">__IMG2__<span class="fignum">FIG 0.2</span></div><h3>Our own orchards</h3><p>Apples and pears from local Somerset orchards, including five of the family's own.</p></div>
  <div class="cell tint rv" style="--c:var(--c1)"><div class="ph">__IMG3__<span class="fignum">FIG 0.3</span></div><h3>The farm shop</h3><p>Selling cider from the farm shop in Street since 1896, alongside home-made pickles, jams and more.</p></div>
 </div>
 <div class="stats rv"><div><strong>1841</strong><span>Making cider since</span></div><div><strong>6th</strong><span>Generation of Hecks</span></div><div><strong>5</strong><span>Family orchards</span></div><div><strong>70&ndash;80%</strong><span>Of the fruit from their own trees</span></div></div>
</div></section>

<section class="band" id="varieties" style="padding-top:0"><div class="wrap">
 <div class="head rv"><div><h2>Single varieties, <span class="m">by taste.</span></h2><p>Pick a style or search an apple. Each line would show what is on the barrel this week.</p></div></div>
 <label for="q" class="sr">Search varieties</label>
 <div class="tools rv"><div class="chips" id="chips" role="group" aria-label="Filter by taste"></div>
  <label class="search">__SEARCH__<input id="q" type="search" placeholder="Search Kingston, Dabinett, sweet" aria-label="Search varieties" autocomplete="off"></label></div>
 <div class="list" id="grid" data-grid></div>
 <p class="empty" id="empty">No match. Try "dry" or "Somerset".</p>
 <p class="fine rv">Taste groups are based on the tasting notes on the current site. The single-variety list changes most weeks.</p>
</div></section>

<section class="band" id="shop" style="padding-top:0"><div class="wrap">
 <div class="head rv"><div><h2>Order cider <span class="m">without the clutter.</span></h2><p>A clean shop with every bag in box and bottle in its proper place.</p></div></div>
 <div class="window rv"><div class="bar"><span class="dots"><i></i><i></i><i></i></span><span class="url">heckscider.com/shop/bag-in-box</span></div>
  <div class="shopg">__SHOP__</div></div>
 <p class="samp">Sample shop screen using prices from the current online shop. Not live.</p>
</div></section>

<section class="band oak" id="farmshop"><div class="wrap split">
 <div class="rv"><span class="kicker">THE FARM SHOP, STREET</span>
  <h2>Cider, chutney <span class="m">and Cheddar.</span></h2>
  <p style="margin-top:16px;max-width:46ch">Home-made and locally produced goods sold alongside the cider. Pick a season for opening times.</p>
  <div class="goods"><span>Apple cider vinegar</span><span>Pickles</span><span>Chutneys</span><span>Eggs</span><span>Mustards</span><span>Jams</span><span>Marmalades</span><span>Honey</span><span>Cheddar cheese</span><span>Fruit and veg</span></div>
  <div class="seg" data-toggle role="group" aria-label="Season" style="margin-top:22px"><button type="button" aria-pressed="true">Summer</button><button type="button" aria-pressed="false">Winter</button><button type="button" aria-pressed="false">Bank holidays</button></div></div>
 <div class="hours rv" id="hours" data-toggle-target aria-live="polite"></div>
</div></section>

<section class="band" id="orchards"><div class="wrap split">
 <div class="pic rv">__IMG4__</div>
 <div class="rv"><span class="kicker">THE ORCHARDS</span>
  <h2>Below <span class="m">Glastonbury Tor.</span></h2>
  <p style="color:var(--mute);margin-top:16px;max-width:48ch">The family's five orchards are unsprayed, not fertilised, and usually have sheep in to keep the grass short. A standard perry pear orchard went in in 2000. Pear trees grow far larger than apple trees and take nearly fifty years to reach full size.</p>
  <p style="color:var(--mute);margin-top:12px;max-width:48ch">The non-alcoholic apple juices are pressed from their own dessert apples, grown in orchards overlooked by the Tor.</p></div>
</div></section>

<section class="band" id="contact" style="padding-top:0"><div class="wrap">
 <h2 class="rv">Come to Street, <span class="m">or call ahead.</span></h2>
 <div class="cards3">
  <div class="panel rv"><span class="kicker">FARM SHOP</span><p><strong>Hecks Farmhouse Cider</strong></p><p>9-11 Middle Leigh, Street, Somerset, BA16 0LB</p></div>
  <div class="panel rv"><span class="kicker">PHONE</span><p>01458 442367</p></div>
  <div class="panel rv"><span class="kicker">EMAIL</span><p>andrew@heckscider.com</p></div>
 </div>
 <div class="note rv"><h3>What this concept changes</h3><ul>
  <li>The footer still reads "Copyright &copy; 2018 Cider" with the free theme's credit, "Kale by LyraThemes.com".</li>
  <li>Every page shows a "Recent posts: No posts found" box and an empty basket in the sidebar.</li>
  <li>The shop shows an "Uncategorised" category with a placeholder image, and the bottled cider category link returns "Page not found".</li>
  <li>The tasting notes are one long page. Here the varieties are searchable by taste.</li></ul></div>
 <p class="age rv">Hecks cider is for adults aged 18 and over. The final site would keep an age check, designed to match.</p>
</div></section>

<section class="band final"><div class="wrap">
 <h2 class="rv" style="max-width:18ch">Draught from the wood. <span class="m">Since 1841.</span></h2>
 <div class="rv" style="display:flex;gap:10px;flex-wrap:wrap"><a class="btn" href="#varieties">Find your cider <span class="ar" aria-hidden="true">&rarr;</span></a><a class="btn sec" href="#contact">Visit</a></div>
</div></section>

<footer><div class="wrap">
 <div><a class="logo" href="#top" style="margin-bottom:10px">__LOGO__<span>Hecks Cider</span></a><p style="max-width:32ch">Traditional farmhouse cider, perry and apple juice from Street, Somerset.</p></div>
 <div><h4>Cider</h4><a href="#varieties">Single varieties</a><a href="#shop">Bag in box</a><a href="#orchards">Apple juice</a></div>
 <div><h4>Visit</h4><a href="#farmshop">Farm shop hours</a><a href="#orchards">Orchards</a></div>
 <div><h4>Contact</h4><a href="#contact">01458 442367</a><a href="#contact">andrew@heckscider.com</a></div>
 <div class="legal"><span>Prototype by Sandeep Ravindran. Not affiliated with Hecks Cider.</span><span class="credit">Photos: Michael &amp; Diane Weidner, Olivia Bauso, Emmalee Couturier, Clay Banks (Unsplash).</span></div>
</div></footer>
"""

PORTAL_JS = r"""
(function(){
const sec=$('#top'),word=$('#word'),full=$('#full'),eb=$('#eb'),below=$('#below'),over=$('#over');if(!word)return;
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;if(reduce)return;
const cl=x=>Math.min(1,Math.max(0,x));let cur=0,raf=0;
function prog(){const r=sec.getBoundingClientRect(),s=r.height-innerHeight;return s>0?cl(-r.top/s):0;}
function set(p){const z=cl(p/.7),e=z*z*z;word.style.transform=`scale(${1+e*28})`;
 const fade=String(1-cl(p/.18));eb.style.opacity=fade;below.style.opacity=fade;below.style.visibility=p>.2?'hidden':'visible';
 full.style.opacity=String(cl((p-.28)/.2));over.style.opacity=String(cl((p-.68)/.15));word.style.opacity=String(1-cl((p-.45)/.1));}
function tick(){const t=prog();cur+=(t-cur)*.16;set(cur);raf=Math.abs(t-cur)>.0005?requestAnimationFrame(tick):0;}
set(0);addEventListener('scroll',()=>{if(!raf)raf=requestAnimationFrame(tick);},{passive:true});
})();
"""

SCRIPT = f"""
catalogue({json.dumps(ITEMS)},{json.dumps(CATS)},{json.dumps(ICONS)},"#shop",{json.dumps(COLORS)});
{{const A={json.dumps(HOURS)},box=$('#hours');
toggle('[data-toggle]',(i)=>{{const a=A[i];box.innerHTML='<h3>'+a[0]+' opening times</h3><dl>'+a[1].map(r=>'<dt>'+r[0]+'</dt><dd>'+r[1]+'</dd>').join('')+'</dl>';}});}}
""" + PORTAL_JS

PROTO = '<b>Prototype concept.</b> Not the official Hecks Cider website. Unofficial redesign by Sandeep Ravindran, independent IT consultant, built from public information on heckscider.com. Demo only.'

def build():
    orch, _, _ = photo("c-orchard1", 1600, 72)
    body = (BODY.replace("__SEARCH__", SEARCH_ICON).replace("__LOGO__", LOGO).replace("__SHOP__", shop_html)
            .replace("__IMG1__", img("c-glass", "A glass of golden cider held up beside an old timber barn", 900))
            .replace("__IMG2__", img("c-tree", "An apple tree heavy with red apples in an orchard", 900))
            .replace("__IMG3__", img("c-basket", "A bushel basket full of red and green apples", 900))
            .replace("__IMG4__", img("c-ground", "Windfall apples lying in the grass of an orchard", 1000)))
    html = page(title="Hecks Cider Concept", theme_css=THEME, extra_css=CSS.replace("__ORCH__", orch), proto_html=PROTO, logo_svg=LOGO,
                name="Hecks Cider", sub_name="", links=[("Varieties", "varieties"), ("Shop", "shop"), ("Farm shop", "farmshop"), ("Contact", "contact")],
                cta=("Find your cider", "varieties"), body=body, script=SCRIPT)
    return finish(html, FONT)

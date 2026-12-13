from pro import *

GF = "https://fonts.googleapis.com/css2?family="

STEPS_CSS = """
.hero-full .btn.line{color:#fff;border-color:rgba(255,255,255,.65)}.hero-full .btn.line:hover{background:rgba(255,255,255,.12);color:#fff}
.steps{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:28px;counter-reset:st;list-style:none;padding:0;margin:0}
.steps li{counter-increment:st;border-top:1px solid var(--line2);padding-top:20px}
.steps li:before{content:counter(st,decimal-leading-zero);display:block;font:500 13px var(--body);letter-spacing:.12em;color:var(--accent);margin-bottom:12px}
.steps h3{font:600 17px/1.35 var(--body);color:var(--ink);margin-bottom:8px}.steps p{color:var(--mute);font-size:15.5px}
.dark .steps li{border-color:rgba(255,255,255,.2)}.dark .steps h3{color:#fff}.dark .steps p{color:var(--dark-mute)}
@media(max-width:900px){.steps{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:560px){.steps{grid-template-columns:1fr}}
.gal{display:grid;grid-template-columns:1.4fr 1fr 1fr;gap:16px}
.gal figure{margin:0;border-radius:var(--r-img,6px);overflow:hidden;aspect-ratio:4/5}
.gal figure:first-child{aspect-ratio:auto}
.gal img{width:100%;height:100%;object-fit:cover}
@media(max-width:760px){.gal{grid-template-columns:1fr 1fr}.gal figure:first-child{grid-column:1/-1;aspect-ratio:16/10}}
"""

# ---------------------------------------------------------------- Canberra Native Nursery
PRICE = {"70mm": 11, "90mm": 14, "125mm": 16, "140mm": 18}
PLANTS = [
    ("grassy", "Anigozanthos 'Yellow Gem'", "Grassy plant", "1m x 1m", "Yellow", "Summer, spring", "140mm"),
    ("grassy", "Anigozanthos 'Pink Beauty'", "Grassy plant", "70cm x 70cm", "Pink", "Summer, spring", "140mm"),
    ("grassy", "Bulbine glauca", "Grassy plant", "50-80cm x 50-80cm", "Yellow", "Summer, spring", "90mm"),
    ("grassy", "Lomandra 'Tanika'", "Grassy plant", "50-60cm x 60cm", "Yellow", "Autumn, winter", "125mm"),
    ("grassy", "Themeda australis (local form)", "Grassy plant", "40-60cm x 40-60cm", "Grass spike", "Spring, summer", "70mm"),
    ("ground", "Correa 'Mini Marian'", "Groundcover", "30cm x 60cm", "Pink and light yellow", "Autumn, winter, spring", "90mm"),
    ("ground", "Grevillea 'Goldfever'", "Groundcover", "30cm x 1.5m", "Gold", "All year", "90mm"),
    ("ground", "Grevillea lanigera 'Mt Tamboritha'", "Groundcover", "10-30cm x 1-1.5m", "Pink", "Autumn, winter, spring", "90mm"),
    ("ground", "Hardenbergia violacea (local form)", "Groundcover", "10-30cm x 1.5m", "Purple", "Winter, spring", "90mm"),
    ("ground", "Kunzea 'Badja Carpet'", "Groundcover", "30-50cm x 2m", "White", "Summer, spring", "90mm"),
    ("ground", "Leptospermum 'Julie Ann'", "Groundcover", "30cm x 1-1.5m", "Mauve-pink", "Summer, spring", "125mm"),
    ("ground", "Scaevola albida (white form)", "Groundcover", "30cm x 1m", "White", "Summer, autumn, spring", "125mm"),
    ("small", "Banksia spinulosa 'Honeyeater Delight'", "Small shrub", "60cm-1m x 1-1.2m", "Yellow", "Autumn, winter", "140mm"),
    ("small", "Callistemon 'Better John'", "Small shrub", "60cm-1.2m x 60-90cm", "Red", "Spring, summer", "140mm"),
    ("small", "Calytrix tetragona (compact pink)", "Small shrub", "1m x 60cm", "Pink", "Spring", "90mm"),
    ("medium", "Banksia marginata 'Bright Flowers'", "Medium shrub", "2m x 2m", "Yellow", "Summer, autumn", "90mm"),
    ("medium", "Correa glabra (red flowers)", "Medium shrub", "1.5m x 1.5m", "Red and yellow", "Autumn, winter, spring", "140mm"),
    ("medium", "Eremophila maculata 'Pink Profusion'", "Medium shrub", "1.5m x 1.5m", "Pink", "Autumn, winter, spring", "90mm"),
    ("medium", "Grevillea semperflorens", "Medium shrub", "2-2.5m x 2-2.5m", "Apricot and pink", "All year", "90mm"),
    ("medium", "Prostanthera crocodyloides", "Medium shrub", "1.5m x 75cm", "Purple", "Spring", "90mm"),
    ("large", "Callistemon 'Kings Park Special'", "Large shrub", "3-4m x 3m", "Red", "Summer, autumn, spring", "140mm"),
    ("large", "Callistemon 'Pink Champagne'", "Large shrub", "2-3m x 2m", "Pink", "Summer, autumn, spring", "90mm"),
    ("large", "Correa 'Marian's Marvel'", "Large shrub", "2m x 3m", "Pink and light yellow", "Autumn, winter, spring", "90mm"),
]

CNN_CSS = STEPS_CSS + """
.pl-wrap{display:grid;grid-template-columns:minmax(0,1fr) 340px;gap:40px;align-items:start}
.pl{border-top:1px solid var(--line2)}
.prow{display:grid;grid-template-columns:minmax(0,1.6fr) minmax(0,1.3fr) 92px 118px;gap:16px;align-items:center;padding:16px 0;border-bottom:1px solid var(--line)}
.prow[hidden]{display:none}
.prow h3{font:600 16px/1.35 var(--body);color:var(--ink)}.prow .ty{font-size:13.5px;color:var(--mute);margin-top:2px}
.prow .sp{font-size:14.5px;color:var(--mute);line-height:1.45}.prow .sp b{color:var(--ink);font-weight:500}
.prow .pr{font-size:14.5px;text-align:right}.prow .pr b{display:block;font-size:16px;color:var(--ink)}
.qty{display:flex;align-items:center;justify-content:flex-end;gap:6px}
.qty button{width:44px;height:44px;border-radius:999px;border:1px solid var(--line2);background:#fff;font:500 18px var(--body);color:var(--ink);cursor:pointer}
.qty button:hover{border-color:var(--accent);color:var(--accent)}
.qty output{min-width:22px;text-align:center;font-weight:600}
.ord{position:sticky;top:96px;background:#fff;border:1px solid var(--line);border-radius:10px;padding:26px}
.ord h3{font:600 13px var(--body);letter-spacing:.14em;text-transform:uppercase;color:var(--accent);margin-bottom:14px}
.ord ul{list-style:none;padding:0;margin:0 0 14px;font-size:15px}.ord li{display:flex;justify-content:space-between;gap:12px;padding:6px 0;border-bottom:1px solid var(--line)}
.ord .empty{color:var(--mute);font-size:15px;margin-bottom:14px}
.ord .tot{display:flex;justify-content:space-between;font-weight:600;font-size:17px;margin:10px 0 18px}
.ord .btn{width:100%;justify-content:center}.ord small{display:block;margin-top:12px;color:var(--mute);font-size:13.5px;line-height:1.5}
.pnote{margin-top:18px;font-size:14px;color:var(--mute)}
@media(max-width:980px){.pl-wrap{grid-template-columns:1fr}.ord{position:static}}
@media(max-width:640px){.prow{grid-template-columns:minmax(0,1fr) auto;row-gap:10px;column-gap:12px}.prow>div:first-child{grid-area:1/1}.prow .pr{grid-area:1/2}.prow .sp{grid-area:2/1}.prow .qty{grid-area:2/2}}
"""

CNN_JS = """<script>(function(){
var rows=[].slice.call(document.querySelectorAll('.prow')),chips=[].slice.call(document.querySelectorAll('#pchips button'));
chips.forEach(function(c){c.addEventListener('click',function(){chips.forEach(function(x){x.setAttribute('aria-pressed',x===c?'true':'false')});var t=c.dataset.t;rows.forEach(function(r){r.hidden=!(t==='all'||r.dataset.t===t)})})});
var q={};function draw(){var ul=document.getElementById('olist'),tot=0,n=0,h='';Object.keys(q).forEach(function(k){if(!q[k].n)return;n+=q[k].n;tot+=q[k].n*q[k].p;h+='<li><span>'+q[k].n+' x '+k+'</span><span>$'+(q[k].n*q[k].p)+'</span></li>'});ul.innerHTML=h;document.getElementById('oempty').hidden=n>0;document.getElementById('otot').textContent='$'+tot;document.getElementById('ocount').textContent=n+(n===1?' plant':' plants')}
rows.forEach(function(r){var o=r.querySelector('output'),k=r.dataset.name,p=+r.dataset.price;r.querySelectorAll('.qty button').forEach(function(b){b.addEventListener('click',function(){q[k]=q[k]||{n:0,p:p};q[k].n=Math.max(0,q[k].n+(+b.dataset.d));o.value=q[k].n;draw()})})});
var s=document.getElementById('osend');s&&s.addEventListener('click',function(){document.getElementById('omsg').textContent="Prototype: this doesn't send anything."});draw();
})();</script>"""

def canberra():
    U = "img/"
    cats = [("all", "All"), ("grassy", "Grassy plants"), ("ground", "Groundcovers"), ("small", "Small shrubs"), ("medium", "Medium shrubs"), ("large", "Large shrubs")]
    chips = '<div class="chips" id="pchips" role="group" aria-label="Filter by plant type">' + "".join(
        f'<button type="button" data-t="{k}" aria-pressed="{"true" if i == 0 else "false"}">{n}</button>' for i, (k, n) in enumerate(cats)) + "</div>"
    rows = "".join(
        f'<div class="prow" data-t="{t}" data-name="{e(n)}" data-price="{PRICE[pot]}"><div><h3>{e(n)}</h3><div class="ty">{ty} &middot; {e(sz)}</div></div>'
        f'<div class="sp"><b>{e(fl)}</b><br>{e(se)}</div><div class="pr">{pot}<b>${PRICE[pot]}</b></div>'
        f'<div class="qty"><button type="button" data-d="-1" aria-label="Remove one {e(n)}">&minus;</button><output aria-live="polite">0</output><button type="button" data-d="1" aria-label="Add one {e(n)}">+</button></div></div>'
        for t, n, ty, sz, fl, se, pot in PLANTS)
    body = f"""
<section class="hero hero-full"><div class="bg">{img(U+'hero.jpg','Yellow and green kangaroo paw flowers',True)}</div>
<div class="wrap"><span class="eyebrow">Local growers &middot; Canberra</span>
<h1>&lsquo;Canberra tough&rsquo; native plants, grown on site.</h1>
<p class="lead">Australian native plants for Canberra gardens. Order from our plant list and collect at the farmers market on Saturday morning.</p>
<div class="cta"><a class="btn" href="#plants">Browse the plant list</a><a class="btn line" href="#how">How ordering works</a></div>
<div class="hero-meta"><span><b>Saturdays</b> Capital Region Farmers Market</span><span><b>0418 533 646</b></span></div></div></section>

<section class="s tight"><div class="wrap">{facts([("Grown on site","Every plant is raised at our nursery, in batches through the season"),("Every Saturday","At the Capital Region Farmers Market, except July"),("From $11","70mm $11 &middot; 90mm $14 &middot; 125mm $16 &middot; 140mm $18".replace('&middot;','·'))])}</div></section>

<section class="s alt" id="plants"><div class="wrap">
<div class="head"><div><span class="eyebrow">Spring / Summer 2026</span><h2>The plant list, made easy to browse.</h2><p class="lead">Filter by type, add what you need, and send one order request. Prices are by pot size.</p></div></div>
{chips}
<div class="pl-wrap"><div><div class="pl">{rows}</div><p class="pnote">A selection from the Spring/Summer 2026 list. Plants are available from 12 September; stock changes as new batches come through.</p></div>
<aside class="ord" aria-label="Your order"><h3>Your order</h3><p class="empty" id="oempty">Use + to add plants.</p><ul id="olist"></ul>
<div class="tot"><span id="ocount">0 plants</span><span id="otot">$0</span></div>
<button class="btn" type="button" id="osend">Send order request</button><small id="omsg" aria-live="polite">We invoice you and you pay online. Collect at the Saturday market (order by COB Thursday) or by appointment at the nursery.</small></aside></div>
</div></section>

<section class="s" id="how"><div class="wrap">
<div class="head"><div><span class="eyebrow">How ordering works</span><h2>Order by Thursday, collect on Saturday.</h2></div></div>
<ol class="steps rv"><li><h3>Choose your plants</h3><p>Pick from the current plant list and note the quantities.</p></li>
<li><h3>Send your request</h3><p>By email, text or direct message, with your name, email and phone.</p></li>
<li><h3>Pay online</h3><p>We send you an invoice to pay online.</p></li>
<li><h3>Collect</h3><p>At the EPIC farmers market on Saturday morning, or contactless pickup at the nursery by appointment. Delivery for orders over 30 plants.</p></li></ol>
</div></section>

<section class="s dark"><div class="wrap">
<div class="head"><div><span class="eyebrow" style="color:#c9d8a6">In the garden</span><h2>Tough enough for Canberra.</h2><p class="lead">Grevilleas, kangaroo paws, correas and callistemons, chosen to cope with frosty winters and hot, dry summers.</p></div></div>
<div class="gal"><figure class="rv">{img(U+'paw-yellow.jpg','Yellow kangaroo paw among grasses')}</figure><figure class="rv">{img(U+'grev-pink.jpg','Pink grevillea flower')}</figure><figure class="rv">{img(U+'grev-orange.jpg','Orange grevillea flowers')}</figure></div>
</div></section>

<section class="s alt" id="contact"><div class="wrap">
<div class="head"><div><span class="eyebrow">Find us</span><h2>Markets and pickup.</h2></div></div>
{visit([("Markets","<ul><li><span>Capital Region Farmers Market</span><span>Saturdays</span></li><li><span>Queanbeyan Markets</span><span>3rd Sunday</span></li></ul><p class='mute' style='margin-top:12px;font-size:14.5px'>No Saturday market in July; Queanbeyan not in winter.</p>"),("Nursery pickup","<p>Contactless pickup by appointment. Delivery is available for orders over 30 plants.</p>"),("Contact",'<p><a href="#contact">0418 533 646</a><br><a href="#contact">info@canberranativenursery.com.au</a><br>@CanberraNativeNursery</p>')])}
</div></section>{CNN_JS}"""
    return dict(name="Canberra Native Nursery", legal="Canberra Native Nursery", domain="canberranativenursery.com.au",
        logo="https://canberranativenursery.com.au/logo2-clean-200px.svg", brand_text="Canberra Native Nursery",
        fonts=GF+"Bricolage+Grotesque:opsz,wght@12..96,500;12..96,600&family=Source+Sans+3:wght@400;500;600&display=swap",
        theme={"bg":"#f7f6f1","ink":"#1f2a22","head":"#1f2a22","mute":"#5b655d","accent":"#3d6b4f","accent-d":"#2f5640","soft":"#eceee5","line":"rgba(31,42,34,.12)","line2":"rgba(31,42,34,.26)","dark":"#1f2a22","dark-ink":"#e7ece3","dark-mute":"#b9c4b8",
               "display":'"Bricolage Grotesque",system-ui,sans-serif',"dw":"600","body":'"Source Sans 3",system-ui,sans-serif',"brand-font":'600 18px "Bricolage Grotesque",system-ui,sans-serif',"fact-font":'600 30px "Bricolage Grotesque",system-ui,sans-serif',"hdr":"rgba(247,246,241,.94)","foot":"#172019",
               "shade":"linear-gradient(90deg,rgba(15,22,17,.78) 0%,rgba(15,22,17,.45) 55%,rgba(15,22,17,.2) 100%)"},
        nav=[("Plant list","plants"),("How to order","how"),("Find us","contact")], cta=("Order","plants"), body=body, css=CNN_CSS,
        footer=dict(about="Local growers of 'Canberra tough' Australian native plants, at the Capital Region Farmers Market every Saturday.",
            cols=[("Plants",[flink("Plant list","#plants"),flink("How to order","#how")]),("Visit",[flink("Markets","#contact"),flink("Nursery pickup","#contact")]),("Contact",[flink("0418 533 646","#contact"),flink("info@canberranativenursery.com.au","#contact")])],
            credit="Plant photos are Unsplash stock images (Jo Szczepanska, Anthony Rae, Amber BC) for this concept."))

# ---------------------------------------------------------------- Drumturk Cheeses
D = "https://drumturkcheeses.weebly.com/uploads/1/4/6/4/146404859/"
DT_CSS = """
.team{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:28px}
.team figure{margin:0 0 16px;border-radius:var(--r-img,6px);overflow:hidden;aspect-ratio:4/5;background:var(--soft)}
.team img{width:100%;height:100%;object-fit:cover}
.team h3{font:600 17px var(--body);color:var(--ink)}.team p{color:var(--mute);font-size:15.5px;margin-top:4px}
.award{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,.9fr);gap:56px;align-items:center}
.award figure{margin:0;border-radius:var(--r-img,6px);overflow:hidden;aspect-ratio:4/3}.award img{width:100%;height:100%;object-fit:cover}
.badge-line{display:inline-flex;align-items:center;gap:10px;border:1px solid var(--line2);border-radius:999px;padding:8px 16px;font-size:14px;margin-bottom:22px}
.badge-line b{color:var(--accent)}
@media(max-width:860px){.team{grid-template-columns:1fr 1fr}.award{grid-template-columns:1fr;gap:32px}}
@media(max-width:520px){.team{grid-template-columns:1fr}}
"""

def drumturk():
    body = f"""
<section class="hero hero-split"><div class="wrap">
<div class="rv"><span class="eyebrow">Shieldrum, Bridge of Cally &middot; Highland Perthshire</span>
<h1>Artisan cheese from our own Toggenburg goats.</h1>
<p class="lead">Denise Ferguson makes small quantities of unique cheese from the milk of our pure Swiss Toggenburg goats. Three generations, one farm.</p>
<div class="cta"><a class="btn" href="#visit">Visit the farm shop</a><a class="btn line" href="#reserve">Reserve cheese</a></div>
<div class="hero-meta"><span><b>Farm shop</b> 11am to 4pm, 7 days</span><span><b>07962 226469</b></span></div></div>
<figure class="rv" style="--hero-ar:4/5">{img(D+'img-8002-2_orig.jpeg','Toggenburg goats in a field of buttercups',True)}</figure></div></section>

<section class="s tight"><div class="wrap">{facts([("50 goats","A herd of pedigree Toggenburg goats in North Perthshire"),("Reserve Champion","Our Ptarmigan, Royal Highland Show 2023"),("Vegetarian","Every cheese made with pasteurised milk and vegetarian rennet")])}</div></section>

<section class="s alt" id="cheese"><div class="wrap award">
<figure class="rv">{img(D+'img-2452-2_orig.jpg','Drumturk cheeses on a board')}</figure>
<div class="rv"><span class="badge-line"><b>Award winning</b> Royal Highland Show 2023</span>
<span class="eyebrow">Our cheese</span><h2>Ptarmigan, and whatever the herd is giving.</h2>
<p class="lead">Our Ptarmigan won Reserve Champion at the Royal Highland Show in 2023.</p>
<p class="mute">We make cheese in small batches from our own goats&rsquo; milk, so what&rsquo;s on the counter changes through the year. Call ahead and we&rsquo;ll tell you what&rsquo;s ready.</p>
<div class="cta" style="margin-top:26px"><a class="btn" href="#reserve">Reserve cheese for collection</a></div></div>
</div></section>

<section class="s" id="herd"><div class="wrap story">
<figure class="rv" style="--story-ar:4/3">{img(D+'img-2271_orig.jpg','Toggenburg goats looking at the camera')}</figure>
<div class="rv"><span class="eyebrow">The herd</span><h2>Pure Swiss Toggenburgs.</h2>
<p class="lead">Every cheese starts with the milk of our own pedigree Toggenburg goats, kept on the farm at Shieldrum.</p>
<div class="duo" style="margin-top:28px"><figure>{img(D+'img-6627_orig.jpeg','A goat beside a Drumturk cheese')}</figure><figure>{img(D+'untitled-design-11_orig.png','Drumturk cheeses cut open')}</figure></div></div>
</div></section>

<section class="s alt" id="team"><div class="wrap">
<div class="head"><div><span class="eyebrow">Meet the team</span><h2>Three generations.</h2></div></div>
<div class="team"><div class="rv"><figure>{img(D+'img-0321_orig.jpg','Denise Ferguson')}</figure><h3>Denise</h3><p>Cheesemaker, goat lady and all round boss.</p></div>
<div class="rv"><figure>{img(D+'img-0146_orig.jpg','Rachael')}</figure><h3>Rachael</h3><p>Cheesemaking assistant, rich tea feeder and top conversationalist.</p></div>
<div class="rv"><figure>{img(D+'img-3572_orig.jpeg','Gabrielle with one of the goats')}</figure><h3>Gabrielle</h3><p>Social media guru, chief cheese tester and animal lover.</p></div></div>
</div></section>

<section class="s" id="reserve"><div class="wrap formwrap">
<div class="rv"><span class="eyebrow">Reserve</span><h2>Put some cheese aside.</h2><p class="lead" style="margin-top:16px">Tell us what you&rsquo;re after and when you&rsquo;re coming. We&rsquo;ll confirm what&rsquo;s ready.</p></div>
{form([("text","Name"),("tel","Phone"),("email","Email","full"),("select","Collection day","",["Today","Tomorrow","This weekend","Another day"]),("textarea","What would you like?")],"Send request")}
</div></section>

<section class="s dark" id="visit"><div class="wrap">
<div class="head"><div><span class="eyebrow" style="color:#d9b7c6">Visit</span><h2>The farm shop at Shieldrum.</h2></div></div>
{visit([("Opening times",hours([("Every day","11am to 4pm")])+"<p style='margin-top:12px;font-size:14.5px;opacity:.8'>Closures are posted here first.</p>"),("Address","<p>Shieldrum, Bridge of Cally<br>Blairgowrie PH10 7JX</p>"),("Contact",'<p>Denise Ferguson<br><a href="#visit">07962 226469</a><br><a href="#visit">info@drumturkcheeses.com</a></p>')])}
</div></section>"""
    return dict(name="Drumturk Cheeses", legal="Drumturk Cheeses", domain="drumturkcheeses.weebly.com", logo=None, brand_text="Drumturk Cheeses",
        fonts=GF+"Cormorant+Garamond:wght@500;600&family=Figtree:wght@400;500;600&display=swap",
        theme={"bg":"#faf7f2","ink":"#2a2326","head":"#2a2326","mute":"#665c60","accent":"#6e3a52","accent-d":"#572c40","soft":"#f1ebe4","line":"rgba(42,35,38,.12)","line2":"rgba(42,35,38,.26)","dark":"#2b2227","dark-ink":"#f0e9ec","dark-mute":"#cdbfc5",
               "display":'"Cormorant Garamond",Georgia,serif',"dw":"600","body":'Figtree,system-ui,sans-serif',"brand-font":'600 23px "Cormorant Garamond",Georgia,serif',"fact-font":'600 34px "Cormorant Garamond",Georgia,serif',"hdr":"rgba(250,247,242,.94)","foot":"#211a1e"},
        nav=[("Cheese","cheese"),("The herd","herd"),("Team","team"),("Visit","visit")], cta=("Reserve","reserve"), body=body, css=DT_CSS,
        footer=dict(about="Award-winning artisan cheese from our pedigree Toggenburg goats, made in Highland Perthshire.",
            cols=[("Farm",[flink("Our cheese","#cheese"),flink("The herd","#herd"),flink("Meet the team","#team")]),("Visit",[flink("Farm shop","#visit"),flink("Reserve cheese","#reserve")]),("Contact",[flink("07962 226469","#visit"),flink("info@drumturkcheeses.com","#visit")])],
            credit="Photos from drumturkcheeses.weebly.com."))

# ---------------------------------------------------------------- R n' Bees
RB_CSS = STEPS_CSS + """
.board{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
.bcard{background:#fff;border:1px solid var(--line);border-radius:10px;padding:24px}
.bcard h3{font:600 18px var(--body);color:var(--ink)}
.bcard .st{display:inline-flex;align-items:center;gap:8px;margin-top:12px;font-size:14.5px;font-weight:600}
.bcard .st:before{content:"";width:9px;height:9px;border-radius:50%;background:currentColor}
.st.on{color:#2f7d4a}.st.ask{color:#a5651b}
.bcard p{margin-top:10px;color:var(--mute);font-size:15px}
.updated{margin-top:18px;font-size:14px;color:var(--mute)}
.sell{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px}
.sell figure{margin:0 0 16px;border-radius:var(--r-img,6px);overflow:hidden;aspect-ratio:4/3}.sell img{width:100%;height:100%;object-fit:cover}
.sell h3{font:600 17px var(--body);color:var(--ink)}.sell p{color:var(--mute);font-size:15.5px;margin-top:4px}
@media(max-width:860px){.board,.sell{grid-template-columns:1fr 1fr}}
@media(max-width:560px){.board,.sell{grid-template-columns:1fr}}
"""

def rnbees():
    U = "img/"
    body = f"""
<section class="hero hero-full"><div class="bg">{img(U+'hero.jpg','Picking ripe strawberries into a punnet',True)}</div>
<div class="wrap"><span class="eyebrow">132 Thornton Road &middot; Whakatane</span>
<h1>Pick your own berries, straight from the patch.</h1>
<p class="lead">Strawberries, boysenberries and blackberries in season, honey from the hives on our farm, plus ice creams and coffee.</p>
<div class="cta"><a class="btn" href="#today">What&rsquo;s picking today</a><a class="btn line" href="#visit">Plan your visit</a></div>
<div class="hero-meta"><span><b>Berry season</b> October to January, 10am to 5pm</span><span><b>021 184 8222</b></span></div></div></section>

<section class="s" id="today"><div class="wrap">
<div class="head"><div><span class="eyebrow">Today at the patch</span><h2>Check before you drive out.</h2><p class="lead">One place to see what&rsquo;s picking, updated from your phone in a minute. No Facebook account needed to read it.</p></div></div>
<div class="board"><div class="bcard rv"><h3>Strawberries</h3><span class="st on">PYO open</span><p>Pick your own, or grab some at the shop.</p></div>
<div class="bcard rv"><h3>Boysenberries</h3><span class="st ask">Ask us</span><p>In season through the summer.</p></div>
<div class="bcard rv"><h3>Ice creams and coffee</h3><span class="st on">Open</span><p>Outdoor seating at the farm.</p></div></div>
<p class="updated">Example board for this concept. Strawberry PYO status taken from your post of 28 November.</p>
</div></section>

<section class="s alt" id="shop"><div class="wrap">
<div class="head"><div><span class="eyebrow">At the farm</span><h2>Berries, honey and a cold ice cream.</h2></div></div>
<div class="sell"><div class="rv"><figure>{img(U+'basket.jpg','Basket of fresh strawberries')}</figure><h3>Berries</h3><p>Strawberries, boysenberries and blackberries, pick your own or from the shop.</p></div>
<div class="rv"><figure>{img(U+'comb.jpg','Honeycomb')}</figure><h3>Honey</h3><p>From the hives on our farm. The R n&rsquo; Bees in the name.</p></div>
<div class="rv"><figure>{img(U+'picking.jpg','Picking strawberries from the plants')}</figure><h3>Ice creams and coffee</h3><p>Something cold after picking, with outdoor seating.</p></div></div>
</div></section>

<section class="s" id="how"><div class="wrap">
<div class="head"><div><span class="eyebrow">Pick your own</span><h2>How a visit works.</h2></div></div>
<ol class="steps rv"><li><h3>Check today&rsquo;s board</h3><p>See what&rsquo;s picking before you leave home.</p></li>
<li><h3>Come out to Thornton Road</h3><p>Open 10am to 5pm through berry season.</p></li>
<li><h3>Pick your berries</h3><p>Head into the patch and fill your container.</p></li>
<li><h3>Weigh, pay, relax</h3><p>Pay at the shop and stay for an ice cream.</p></li></ol>
</div></section>

<section class="s alt" id="order"><div class="wrap formwrap">
<div class="rv"><span class="eyebrow">Collection</span><h2>Too busy to pick?</h2><p class="lead" style="margin-top:16px">Ask us to set some aside and collect from the shop.</p></div>
{form([("text","Name"),("tel","Phone"),("select","I'd like","",["Strawberries","Boysenberries","Blackberries","Honey"]),("select","Collection day","",["Today","Tomorrow","This weekend"]),("textarea","Quantity and notes")],"Send request")}
</div></section>

<section class="s dark" id="visit"><div class="wrap">
<div class="head"><div><span class="eyebrow" style="color:#f0b9a8">Visit</span><h2>132 Thornton Road, Whakatane.</h2></div></div>
{visit([("Berry season",hours([("October to January","10am to 5pm")])),("Find us","<p>132 Thornton Road<br>Whakatane</p>"),("Contact",'<p><a href="#visit">021 184 8222</a><br><a href="#visit">graham@rnbees.co.nz</a></p>')])}
</div></section>"""
    return dict(name="R n' Bees", legal="R n' Bees", domain="rnbees.co.nz and the R n' Bees Facebook page", logo=None, brand_text="R n' Bees",
        fonts=GF+"Young+Serif&family=Outfit:wght@400;500;600&display=swap",
        theme={"bg":"#fbf8f3","ink":"#2b2220","head":"#2b2220","mute":"#675b56","accent":"#b2312d","accent-d":"#922724","soft":"#f5ede3","line":"rgba(43,34,32,.12)","line2":"rgba(43,34,32,.26)","dark":"#2d2220","dark-ink":"#f3ebe6","dark-mute":"#d2c3bc",
               "display":'"Young Serif",Georgia,serif',"dw":"400","body":'Outfit,system-ui,sans-serif',"brand-font":'400 21px "Young Serif",Georgia,serif',"fact-font":'400 30px "Young Serif",Georgia,serif',"hdr":"rgba(251,248,243,.94)","foot":"#231a19",
               "shade":"linear-gradient(90deg,rgba(25,14,12,.74) 0%,rgba(25,14,12,.42) 55%,rgba(25,14,12,.15) 100%)"},
        nav=[("Today","today"),("At the farm","shop"),("Visit","visit")], cta=("Plan a visit","visit"), body=body, css=RB_CSS,
        footer=dict(about="Pick your own berries, honey from our hives, ice creams and coffee, on Thornton Road in Whakatane.",
            cols=[("Farm",[flink("What's picking","#today"),flink("Berries and honey","#shop"),flink("Collection","#order")]),("Visit",[flink("Opening hours","#visit"),flink("Find us","#visit")]),("Contact",[flink("021 184 8222","#visit"),flink("graham@rnbees.co.nz","#visit")])],
            credit="Photos are Unsplash stock images (Hailey Tong, Lee Milo, Jonas Hensel) for this concept."))

# ---------------------------------------------------------------- Curworthy Cheese
C = "https://www.curworthycheese.co.uk/data/uploads/"
CW_CSS = """
.bk{position:fixed;right:20px;bottom:70px;z-index:40;background:var(--ink);color:var(--bg);border-radius:999px;padding:12px 18px;font:600 14.5px var(--body);box-shadow:0 8px 24px rgba(0,0,0,.18)}
.bk[hidden]{display:none}
.card .add{margin-top:12px;min-height:44px;padding:0 16px;border-radius:999px;border:1px solid var(--line2);background:transparent;font:600 14px var(--body);color:var(--ink);cursor:pointer}
.card .add:hover{border-color:var(--accent);color:var(--accent)}
.card .desc{font-size:14.5px;color:var(--mute);margin-top:6px;line-height:1.5}
.stock{columns:3;column-gap:40px;list-style:none;padding:0;margin:0}
.stock li{break-inside:avoid;padding:10px 0;border-bottom:1px solid var(--line);font-size:15.5px}.stock li span{display:block;color:var(--mute);font-size:14px}
@media(max-width:860px){.stock{columns:2}}@media(max-width:520px){.stock{columns:1}}
"""
CW_JS = """<script>(function(){var n=0,b=document.getElementById('bk');document.querySelectorAll('.card .add').forEach(function(x){x.addEventListener('click',function(){n++;b.hidden=false;b.textContent='Basket: '+n+(n===1?' item':' items')+' (prototype)';x.textContent='Added'})})})();</script>"""

def curworthy():
    items = [("wax","Curworthy","Black waxed truckle, 400-500g","Mild and creamy with a buttery taste.","£20",C+"36.jpg"),
             ("wedge","Devon Oke","Wedge, 450g","Our most popular cheese: creamy texture, mature aftertaste.","£20",C+"32.jpg"),
             ("wax","Meldon","Yellow waxed truckle, 400-500g","Curworthy with Chiltern Ale mustard, spices and a hint of garlic.","£20",C+"40.jpg"),
             ("wax","Chipple","Green waxed truckle, 400-500g","Curworthy with fresh spring onion. Chipple is the old Devon name.","£20",C+"105.jpg"),
             ("wedge","Haytor","Wedge, 450g","Gruyère style with a sweet finish. Best at room temperature.","£21",C+"103.jpg"),
             ("wax","Dartmoor Chilli","Waxed truckle, 400-500g","Fresh chillies from the Dartmoor Chilli Farm. Cheese first, then the kick.","£20",C+"96.jpg"),
             ("box","Variety Box","Five cheeses, 1kg","A mix from our range, each with at least 30 days' shelf life.","£34",C+"102.jpg"),
             ("box","Selection Box","Five cheeses and chutney, 1.2kg","Devon Oke, Vintage Oke, Meldon, Chipple, Devon Smoake and Ottervale chutney.","£45.50",C+"64.jpg")]
    cats = [("all","All"),("wax","Waxed truckles"),("wedge","Wedges"),("box","Gift boxes")]
    chips = '<div class="chips" id="chips" role="group" aria-label="Filter">' + "".join(f'<button type="button" data-cat="{k}" aria-pressed="{"true" if i==0 else "false"}">{v}</button>' for i,(k,v) in enumerate(cats)) + "</div>"
    cards = "".join(f'<article class="card rv" data-cat="{c}"><div class="ph">{img(u,n)}</div><h3>{e(n)}</h3><p class="price">{e(fmt)} &middot; <b style="color:var(--ink)">{p}</b></p><p class="desc">{e(d)}</p><button class="add" type="button">Add to basket</button></article>' for c,n,fmt,d,p,u in items)
    stock = [("Country Cheeses","Tavistock, Totnes and Topsham"),("Moorland Dairy","Chagford"),("The Fine Cheese Co.","Walcot Street, Bath"),("The Cheese Shed","Bovey Tracey"),("Kitchen@25","Crediton"),("The Farm Shop","Copplestone"),("Thorne Farm Shop","Stockleigh Pomeroy"),("Oinkers at Drakes Farm","Cheriton Bishop"),("Mount Boon Farm","Milk vending machine, Dunsford Road")]
    body = f"""
<section class="hero hero-split"><div class="wrap">
<div class="rv"><span class="eyebrow">Stockbeare Farm, Jacobstowe &middot; Mid Devon</span>
<h1>Farmhouse cheese, made under the shadow of Dartmoor.</h1>
<p class="lead">For 30 years we have made Curworthy at Stockbeare Farm: a full fat hard cheese, creamy and buttery when young, full and mellow with age.</p>
<div class="cta"><a class="btn" href="#shop">Order by post</a><a class="btn line" href="#stockists">Where to buy</a></div>
<div class="hero-meta"><span><b>UK delivery</b> postage included</span><span><b>01837 810587</b></span></div></div>
<figure class="rv" style="--hero-ar:3/2">{img(C+'pic78.jpg','Checking cheeses in the maturing room',True)}</figure></div></section>

<section class="s tight"><div class="wrap">{facts([("30 years","Made at Stockbeare Farm in mid Devon"),("One herd","Milk from Dunstaple Farm, Holsworthy, grazed outside in summer"),("Nothing added","No colouring or preservatives, only salt")])}</div></section>

<section class="s alt" id="shop"><div class="wrap">
<div class="head"><div><span class="eyebrow">Cheese by post</span><h2>Order online, pay securely.</h2><p class="lead">Every price includes UK postage. Pay by card at checkout, no phone call needed.</p></div></div>
{chips}<div class="grid g4" data-grid style="--card-ar:1/1">{cards}</div>
</div></section>

<section class="s" id="making"><div class="wrap story">
<figure class="rv" style="--story-ar:3/2">{img(C+'pic71.jpg','Cutting the curd by hand')}</figure>
<div class="rv"><span class="eyebrow">How it&rsquo;s made</span><h2>From the morning&rsquo;s milk to the ripening room.</h2>
{timeline([("Morning","Milk arrives from Dunstaple Farm after milking and is pasteurised."),("Day one","The curd is cut, salted and pressed overnight in traditional presses."),("Months","Cheeses mature in temperature-controlled ripening rooms.")])}
<p class="mute" style="margin-top:20px">Sizes range from small, mild truckles to the 4.5kg Devon Oke. We now also make Devon Maid, a soft brie and camembert style cheese.</p></div>
</div></section>

<section class="s dark"><div class="wrap"><div class="gal"><figure class="rv">{img(C+'pic77.jpg','Truckles of Curworthy on the shelves')}</figure><figure class="rv">{img(C+'pic75.jpg','Turning a cheese by hand')}</figure><figure class="rv">{img(C+'pic73.jpg','Making cheese in the dairy')}</figure></div></div></section>

<section class="s" id="stockists"><div class="wrap">
<div class="head"><div><span class="eyebrow">Where to buy</span><h2>Shops, delis and farmers markets.</h2><p class="lead">You&rsquo;ll also find us at country shows, fairs and farmers markets across the South West.</p></div></div>
<ul class="stock rv">{''.join(f'<li>{e(a)}<span>{e(b)}</span></li>' for a,b in stock)}</ul>
</div></section>

<section class="s alt" id="contact"><div class="wrap">
<div class="head"><div><span class="eyebrow">Contact</span><h2>Stockbeare Farm.</h2></div></div>
{visit([("Address","<p>Stockbeare Farm, Jacobstowe<br>Okehampton, Devon<br>EX20 3PZ</p>"),("Phone",'<p><a href="#contact">01837 810587</a><br>Mobile <a href="#contact">07817 271877</a></p>'),("Email",'<p><a href="#contact">enquiries@curworthycheese.co.uk</a></p>')])}
</div></section>
<div class="bk" id="bk" hidden aria-live="polite"></div>{CW_JS}"""
    return dict(name="Curworthy Cheese", legal="Curworthy Cheese", domain="curworthycheese.co.uk", logo=None, brand_text="Curworthy Cheese",
        fonts=GF+"Crimson+Pro:wght@500;600&family=Mulish:wght@400;500;600&display=swap",
        theme={"bg":"#fbf9f4","ink":"#22261f","head":"#22261f","mute":"#5f6458","accent":"#2f6a3a","accent-d":"#24532d","soft":"#f1efe6","line":"rgba(34,38,31,.12)","line2":"rgba(34,38,31,.26)","dark":"#232720","dark-ink":"#ecefe6","dark-mute":"#c4cabd",
               "display":'"Crimson Pro",Georgia,serif',"dw":"600","body":'Mulish,system-ui,sans-serif',"brand-font":'600 23px "Crimson Pro",Georgia,serif',"fact-font":'600 32px "Crimson Pro",Georgia,serif',"hdr":"rgba(251,249,244,.94)","foot":"#1b1e18"},
        nav=[("Shop","shop"),("How it's made","making"),("Where to buy","stockists")], cta=("Order","shop"), body=body, css=CW_CSS,
        footer=dict(about="Traditional farmhouse cheese, made at Stockbeare Farm in mid Devon for 30 years.",
            cols=[("Cheese",[flink("Shop","#shop"),flink("How it's made","#making")]),("Buy",[flink("Where to buy","#stockists"),flink("Gift boxes","#shop")]),("Contact",[flink("01837 810587","#contact"),flink("enquiries@curworthycheese.co.uk","#contact")])],
            credit="Photos from curworthycheese.co.uk, including photographs by Paul Glendell."))

SITES = {"canberra-native-nursery": canberra, "drumturk-cheeses": drumturk, "rn-bees": rnbees, "curworthy-cheese": curworthy}

if __name__ == "__main__":
    import sys, os
    out = "/home/claude/treta-concepts/public"
    for slug in (sys.argv[1:] or SITES):
        os.makedirs(f"{out}/{slug}", exist_ok=True)
        h = page(SITES[slug]())
        open(f"{out}/{slug}/index.html", "w").write(h)
        print(slug, len(h) // 1024, "KB")

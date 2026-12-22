"""Batch from 22 Dec 2026. Same pattern as sites2.py."""
from pro import *
GF = "https://fonts.googleapis.com/css2?family="

# ---------------------------------------------------------------- Blue Tree Honey Farm
U = "https://www.fishersbeekeeping.com/uploads/6/8/3/4/6834423/"
P = U + "s732126989467731100_"
BT_CSS = """
.hero-full .bg img{object-position:50% 30%}
.board{display:grid;grid-template-columns:minmax(0,1.1fr) repeat(2,minmax(0,1fr));border:1px solid var(--line2);border-radius:6px;background:var(--card);overflow:hidden}
.board>div{padding:30px 32px}.board>div+div{border-left:1px solid var(--line)}
.board .now{background:var(--dark);color:#fff}.board .now h2{color:#fff;font-size:30px;line-height:1.15}.board .now p{color:var(--dark-mute);margin-top:10px}
.board h3{font:600 13px var(--body);letter-spacing:.12em;text-transform:uppercase;color:var(--accent);margin-bottom:12px}
.board .now h3{color:var(--honey)}
.card[data-cat=honey] .ph img,.card[data-cat=honey]:hover .ph img{transform:scale(1.22);transform-origin:52% 92%}
.shopwrap{display:grid;grid-template-columns:minmax(0,1fr) 340px;gap:44px;align-items:start}
.card .add{margin-top:12px;min-height:44px;width:100%;padding:0 14px;border-radius:4px;border:1px solid var(--line2);background:transparent;font:600 14.5px var(--body);color:var(--ink);cursor:pointer}
.card .add:hover{border-color:var(--ink)}.card .add[aria-pressed=true]{background:var(--dark);border-color:var(--dark);color:#fff}
.hamper{position:sticky;top:100px;background:var(--dark);color:#fff;border-radius:6px;padding:28px}
.hamper h3{color:#fff;font-size:25px}.hamper .hint{color:var(--dark-mute);font-size:15px;margin-top:8px}
.hamper ul{list-style:none;margin:20px 0 0;padding:0}.hamper li{display:flex;justify-content:space-between;gap:12px;padding:9px 0;border-bottom:1px solid rgba(255,255,255,.16);font-size:15px}
.hamper .tot{display:flex;justify-content:space-between;margin-top:18px;font:600 19px var(--body)}
.hamper .btn{width:100%;margin-top:20px;background:var(--honey);border-color:var(--honey);color:#1b2140}.hamper .btn:hover{background:#f3bd52;border-color:#f3bd52}
.hamper .btn[disabled]{background:transparent;border-color:rgba(255,255,255,.35);color:#d5d9e8;cursor:not-allowed}
.hamper .msg{font-size:14px;color:var(--honey);margin-top:12px;min-height:22px}
.later{margin-top:44px;padding-top:24px;border-top:1px solid var(--line);font-size:15.5px;color:var(--mute)}.later b{color:var(--ink)}
.stock{columns:3;column-gap:40px;list-style:none;padding:0;margin:0}
.stock li{break-inside:avoid;padding:10px 0;border-bottom:1px solid var(--line);font-size:16px}.stock li span{display:block;color:var(--mute);font-size:14px}
@media(max-width:1020px){.shopwrap{grid-template-columns:minmax(0,1fr)}.hamper{position:static}}
@media(max-width:860px){.board{grid-template-columns:minmax(0,1fr)}.board>div{padding:24px}.board>div+div{border-left:0;border-top:1px solid var(--line)}.stock{columns:2}}
@media(max-width:520px){.stock{columns:1}}
"""
BT_JS = """<script>(function(){
var d=document,sel=[],ul=d.getElementById('hl'),tot=d.getElementById('ht'),btn=d.getElementById('hb'),hint=d.getElementById('hh'),msg=d.getElementById('hm');
function draw(){ul.textContent='';var t=0;sel.forEach(function(s){t+=s.p;var li=d.createElement('li'),a=d.createElement('span'),b=d.createElement('span');a.textContent=s.n;b.textContent='$'+s.p.toFixed(2);li.append(a,b);ul.append(li)});
tot.textContent='$'+t.toFixed(2);var left=4-sel.length;btn.disabled=left>0;hint.textContent=left>0?(sel.length?'Choose '+left+' more to make a gift box.':'Choose four or more things from the shelf.'):'That makes a gift box. Add more if you like.';msg.textContent=''}
d.querySelectorAll('.add').forEach(function(x){x.addEventListener('click',function(){var n=x.dataset.n,i=sel.findIndex(function(s){return s.n===n});if(i<0){sel.push({n:n,p:+x.dataset.p});x.textContent='In your hamper';x.setAttribute('aria-pressed','true')}else{sel.splice(i,1);x.textContent='Add to hamper';x.setAttribute('aria-pressed','false')}draw()})});
btn.addEventListener('click',function(){msg.textContent="Prototype: this doesn't send anything."});draw()})();</script>"""

def bluetree():
    items = [("honey","Tea Tree Honey","500g",17.0,P+"p20_i1_w228.png"),
             ("honey","Yellow Box Honey","500g",15.0,P+"p5_i1_w228.png"),
             ("honey","Red Stringy Bark Honey","500g",15.0,P+"p3_i2_w228.png"),
             ("jam","Blackberry Jam","",9.5,P+"p22_i1_w1280.jpeg"),
             ("jam","Raspberry Jam","",9.5,P+"p23_i1_w1280.jpeg"),
             ("jam","Strawberry Jam","",9.5,P+"p24_i1_w1280.jpeg"),
             ("jam","Dark Plum Jam","",9.5,P+"p35_i1_w1280.jpeg"),
             ("jam","Pinot Noir Jelly","",10.0,P+"p25_i1_w250.jpeg"),
             ("relish","Tomato Relish","280g, gluten free",9.5,P+"p36_i1_w250.jpeg"),
             ("gift","Honey Oatmeal Scrub Soap","",6.5,P+"p26_i1_w1280.jpeg")]
    cats = [("all","Everything"),("honey","Honey"),("jam","Jams and jellies"),("relish","Relish"),("gift","Soap")]
    chips = '<div class="chips" id="chips" role="group" aria-label="Filter">' + "".join(f'<button type="button" data-cat="{k}" aria-pressed="{"true" if i==0 else "false"}">{v}</button>' for i,(k,v) in enumerate(cats)) + "</div>"
    cards = "".join(f'<article class="card rv" data-cat="{c}"><div class="ph">{img(u,n)}</div><h3>{e(n)}</h3><p class="price">{(e(s)+" &middot; ") if s else ""}<b style="color:var(--ink)">${p:.2f}</b></p><button class="add" type="button" aria-pressed="false" data-n="{e(n)}" data-p="{p}">Add to hamper</button></article>' for c,n,s,p,u in items)
    stock = [("Fish Creek General Store","Fish Creek"),("Grow Lightly Hub","Korumburra"),("Meeniyan IGA","Meeniyan"),("Leongatha Health Foods","Leongatha"),("Leongatha Fresh Meats & Fish","Leongatha"),("Penguin Parade","Phillip Island"),("Churchill Island Farm Store","Churchill Island"),("Aherns Fruit & Veg","Foster"),("Sherwood Park Orchard","Bunyip"),("The Spud Shed","Trafalgar"),("Goshen Country","Cape Paterson"),("The Olive Branch Prom Country","Welshpool"),("Tarwin Lower IGA","Tarwin Lower")]
    body = f"""
<section class="hero hero-full on-dark"><div class="bg">{img(U+'background-images/1515216074.jpg','A beekeeper holding up a frame of bees and honeycomb against the sun',True)}</div><div class="wrap">
<span class="eyebrow">Dumbalk, South Gippsland</span>
<h1>Honey, jam and a cup of tea in the hills.</h1>
<p class="lead">Local honeys, small batch preserves and a farm cafe, overlooking the Tarwin River.</p>
<div class="cta"><a class="btn" href="#shop">Build a gift hamper</a><a class="btn line" href="#visit">Plan a visit</a></div>
</div></section>

<section class="s tight" id="open"><div class="wrap"><div class="board rv">
<div class="now"><h3>Open now?</h3><h2>The cafe re-opens on 2 January.</h2><p>Closed over Christmas, then back to usual weekend hours.</p></div>
<div><h3>Usual hours</h3><p><b>Saturday and Sunday</b><br>10am to 3.30pm</p><p class="mute" style="margin-top:8px">Cafe and farm store</p></div>
<div><h3>Before you drive</h3><p>Call Sharon on <a href="#visit">0418&nbsp;502&nbsp;396</a> or Rob on <a href="#visit">0437&nbsp;501&nbsp;133</a>.</p></div>
</div></div></section>

<section class="s alt" id="shop"><div class="wrap">
<div class="head"><div><span class="eyebrow">On the shelf now</span><h2>Choose four, and it&rsquo;s a gift.</h2><p class="lead">Everything shown is in stock and ready to pack.</p></div></div>
<div class="shopwrap"><div>{chips}<div class="grid g3" data-grid style="--card-ar:1/1">{cards}</div>
<p class="later"><b>We make these too, sold out for now:</b> Red Gum, Orange Blossom and Grey Box honey, quince jelly, lemon butter, bread and butter pickles, and marmalades.</p></div>
<aside class="hamper" aria-label="Your hamper"><h3>Your hamper</h3><p class="hint" id="hh" aria-live="polite">Choose four or more things from the shelf.</p><ul id="hl"></ul><div class="tot"><span>Total</span><span id="ht">$0.00</span></div><button class="btn" id="hb" type="button" disabled>Request this hamper</button><p class="msg" id="hm" aria-live="polite"></p></aside></div>
</div></section>

<section class="s" id="farm"><div class="wrap story">
<figure class="rv" style="--story-ar:1/1">{img(U+'9625779_orig.jpg','Gift box with honey, honeycomb-shaped candle, soap and a beeswax tealight')}</figure>
<div class="rv"><span class="eyebrow">The farm</span><h2>Rob and Sharon Fisher&rsquo;s working farm.</h2>
<p class="lead">The bees live on the farm and in the towns nearby, and we bring in honeys from around the region for more flavours.</p>
<p>The jams, jellies, preserves and sauces are made from fruit and vegetables grown here or bought from other local farms. No chemicals or pesticides go on the garden, and nothing we make has added colour, gluten or preservatives.</p>
<p>We keep beekeeping supplies at the farm too. Get in touch to arrange a time.</p></div>
</div></section>

<section class="s dark" id="weddings"><div class="wrap story">
<div class="rv"><h2>Honey for weddings and parties.</h2><p class="lead" style="margin-bottom:0">Small jars with your own label, for guests to take home. Tell us the date and how many you need.</p><div class="cta on-dark"><a class="btn line" href="#visit">Ask about bonbonnieres</a></div></div>
<figure class="rv" style="--story-ar:4/3">{img(U+'published/bonbonnieres.jpg','Rows of small honey and jam jars set out for a wedding')}</figure>
</div></section>

<section class="s" id="stockists"><div class="wrap">
<div class="head"><div><h2>Find us around Gippsland.</h2><p class="lead">Some of our range is stocked at these shops and farm stores.</p></div></div>
<ul class="stock rv">{''.join(f'<li>{e(a)}<span>{e(b)}</span></li>' for a,b in stock)}</ul>
</div></section>

<section class="s alt" id="visit"><div class="wrap">
<div class="head"><div><h2>Come and see us.</h2></div></div>
{visit([("Farm","<p>Dumbalk, South Gippsland<br>Victoria</p>"),("Phone",'<p>Sharon <a href="#visit">0418 502 396</a><br>Rob <a href="#visit">0437 501 133</a></p>'),("Email",'<p><a href="#visit">fishersbeekeepingsupplies@gmail.com</a></p>')])}
</div></section>{BT_JS}"""
    return dict(name="Blue Tree Honey Farm", legal="Blue Tree Honey Farm", domain="fishersbeekeeping.com", logo=None, brand_text="Blue Tree Honey Farm", lang="en-AU",
        fonts=GF+"Zilla+Slab:wght@500;600&family=Figtree:wght@400;500;600&display=swap",
        theme={"bg":"#fdfcf8","ink":"#1b2140","head":"#1b2140","mute":"#565b73","accent":"#94590a","accent-d":"#774605","honey":"#eeb03c","soft":"#f4f1e6","card":"#fff","line":"rgba(27,33,64,.13)","line2":"rgba(27,33,64,.3)","dark":"#1b2140","dark-ink":"#e9ebf4","dark-mute":"#c3c8dc",
               "display":'"Zilla Slab",Georgia,serif',"dw":"600","body":'Figtree,system-ui,sans-serif',"brand-font":'600 23px "Zilla Slab",Georgia,serif',"fact-font":'600 30px "Zilla Slab",Georgia,serif',"hdr":"rgba(253,252,248,.95)","foot":"#12162c","hero-eyebrow":"#f3c263",
               "shade":"linear-gradient(180deg,rgba(18,22,44,.1) 0%,rgba(18,22,44,.3) 45%,rgba(18,22,44,.85) 100%)"},
        nav=[("Shop","shop"),("The farm","farm"),("Weddings","weddings"),("Stockists","stockists")], cta=("Visit us","visit"), body=body, css=BT_CSS,
        footer=dict(about="Honey, jams, preserves and a farm cafe at Dumbalk, South Gippsland.",
            cols=[("Farm",[flink("Open now?","#open"),flink("The farm","#farm")]),("Buy",[flink("Gift hampers","#shop"),flink("Weddings","#weddings"),flink("Stockists","#stockists")]),("Contact",[flink("0418 502 396","#visit"),flink("fishersbeekeepingsupplies@gmail.com","#visit")])],
            credit="Photos from fishersbeekeeping.com. Stock and prices as listed there on 22 December 2026."))


# ---------------------------------------------------------------- Otway Blueberries
O = "https://www.otwayblueberries.com.au/resources/"
OT_CSS = """
.hero-full h1{max-width:12ch}.hero-full .bg picture{display:block;height:100%}
.season{background:var(--sun);color:#14213f}.season .wrap{display:flex;flex-wrap:wrap;gap:8px 40px;justify-content:space-between;padding-top:20px;padding-bottom:20px;font-weight:600;font-size:17px}
.calc{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:0;border-radius:14px;overflow:hidden;border:1px solid var(--line2)}
.calc>div{padding:44px}.calc .in{background:var(--card)}.calc .out{background:var(--ink);color:#fff;display:flex;flex-direction:column;justify-content:center}
.calc label{display:block;font-weight:600;margin-bottom:10px}.calc label+input{margin-bottom:26px}
.calc input[type=range]{width:100%;height:44px;accent-color:var(--accent)}
.calc output{font-weight:600;color:var(--accent)}
.calc .big{font:700 clamp(52px,7vw,84px)/1 var(--display);color:var(--sun)}.calc .out p{color:#d5dcf0;margin-top:14px;max-width:34ch}
.know{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:0 56px;list-style:none;margin:0;padding:0}
.know li{padding:20px 0;border-bottom:1px solid var(--line)}.know b{display:block;font-size:18px;color:var(--head)}.know span{color:var(--mute)}
.reg{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:36px}.reg h3{margin-bottom:12px}.reg ul{list-style:none;margin:0;padding:0}.reg li{padding:8px 0;border-bottom:1px solid var(--line);font-size:15.5px}
@media(max-width:860px){.calc,.know{grid-template-columns:minmax(0,1fr)}.calc>div{padding:28px}.reg{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:520px){.reg{grid-template-columns:minmax(0,1fr)}}
"""
OT_JS = """<script>(function(){var d=document,k=d.getElementById('kg'),a=d.getElementById('ad'),o=d.getElementById('tot'),n=d.getElementById('note'),ko=d.getElementById('kgo'),ao=d.getElementById('ado');
function f(){var kg=+k.value,ad=+a.value;if(kg<ad){kg=ad;k.value=kg}var r=kg>5?15:18;ko.textContent=kg+' kg';ao.textContent=ad;o.textContent='$'+(kg*r);n.textContent='$'+r+' a kilo'+(kg>5?', because you are picking more than 5 kg.':'. Pick more than 5 kg and it drops to $15.')+' No entry fee. At least 1 kg per adult.'}
k.addEventListener('input',f);a.addEventListener('input',f);f()})();</script>"""

def otway():
    regions = [("Otways and Colac",["Otway Blueberries farm gate, Gellibrand","Garden of Eden, Colac","Barlings Fruit Market, Colac"]),
               ("Geelong and Bellarine",["Geelong Fresh Foods, Geelong West","East Fruit Market, East Geelong","Farmers Harvest, Marcus Hill"]),
               ("Surf Coast and Ballarat",["Peachs, Torquay","Anglesea IGA","Anglesea Fruitz","Wilsons Fruit and Vegetables, Ballarat"]),
               ("Melbourne",["The Leaf: Elwood, Armadale, Hawthorn","Colonial Fresh: Chadstone, Malvern, Forest Hill, Doncaster, The Glen","The Happy Apple: Ascot Vale, Seddon, Newport, Essendon","Fruits on Coventry, South Melbourne Market"])]
    know = [("Just turn up","No booking needed. Follow the yellow signs."),("Bring your own containers","It keeps plastic waste down."),("Cash or card","Cash, eftpos, Visa and Mastercard."),("Eat them straight away","Nothing is sprayed on the fruit."),
            ("Just passing through?","Ask about the traveller package: a $20 container to pick into and take for the drive."),("Coming by bus?","Groups are welcome. Please book at least two weeks ahead.")]
    body = f"""
<section class="hero hero-full on-dark"><div class="bg"><picture><source media="(max-width:860px)" srcset="{O}FB_IMG_1552011572330.jpg">{img(O+'pick%20your%20own.jpg','Long rows of blueberry bushes under bird netting at the farm',True)}</picture></div><div class="wrap">
<h1>Pick your own blueberries in the Otways.</h1>
<p class="lead">Seven hectares of pesticide free berries at Gellibrand, less than 30 minutes from the Otway Fly.</p>
<div class="cta"><a class="btn" href="#price">See what it costs</a><a class="btn line" href="#visit">Get directions</a></div>
</div></section>
<div class="season"><div class="wrap"><span>Picking re-opens January 2027</span><span>9am to 5pm, every day in season</span><span>Until 28 February</span></div></div>

<section class="s" id="price"><div class="wrap">
<div class="head"><div><h2>What will it cost?</h2><p class="lead">There&rsquo;s no entry fee. You pay for what you pick.</p></div></div>
<div class="calc rv"><div class="in"><label for="ad">Adults picking: <output id="ado">2</output></label><input type="range" id="ad" min="1" max="8" value="2"><label for="kg">Blueberries: <output id="kgo">3 kg</output></label><input type="range" id="kg" min="1" max="15" value="3" style="margin-bottom:0"></div>
<div class="out" aria-live="polite"><div class="big" id="tot">$54</div><p id="note"></p></div></div>
</div></section>

<section class="s alt" id="know"><div class="wrap story" style="align-items:start">
<figure class="rv" style="--story-ar:4/5">{img(O+'20190123_133117%20%281%29.jpg','A hand holding a heavy bunch of ripe blueberries on the bush')}</figure>
<div class="rv"><h2 style="margin-bottom:20px">Before you come.</h2><ul class="know" style="grid-template-columns:minmax(0,1fr)">{''.join(f'<li><b>{e(a)}</b><span>{e(b)}</span></li>' for a,b in know)}</ul></div>
</div></section>

<section class="s" id="shops"><div class="wrap">
<div class="head"><div><h2>Can&rsquo;t get to the farm?</h2><p class="lead">Look for the yellow sticker. Fresh berries are back in shops from January 2027.</p></div></div>
<div class="reg rv">{''.join(f'<div><h3>{e(r)}</h3><ul>'+''.join(f'<li>{e(x)}</li>' for x in xs)+'</ul></div>' for r,xs in regions)}</div>
</div></section>

<section class="s dark" id="farm"><div class="wrap story">
<div class="rv"><h2>Growing blueberries since 1994.</h2><p class="lead">Fresh berries are picked daily through summer, then sold at the farm gate and to fruit shops from Apollo Bay to Melbourne.</p><p class="mute">Victorian blueberries are a summer fruit, so the gate only opens when they&rsquo;re ripe. Pickers and packers are needed from late December to April. Email us if you&rsquo;d like to join in.</p></div>
<figure class="rv" style="--story-ar:4/3">{img(O+'FB_IMG_1548472916172.jpg','Freshly picked blueberries filling the frame')}</figure>
</div></section>

<section class="s" id="visit"><div class="wrap story">
<figure class="rv" style="--story-ar:4/3">{img(O+'20201220_111534.jpg','The yellow and blue Otway Blueberries welcome sign at the farm gate')}</figure>
<div class="rv"><h2 style="margin-bottom:26px">Follow the yellow signs.</h2><p><b>155 Gellibrand-Carlisle Road, Gellibrand</b><br>About an hour from Apollo Bay</p><p>Phone <a href="#visit">03 5235 8185</a><br>Email <a href="#visit">otwayblueberries@gmail.com</a></p></div>
</div></section>{OT_JS}"""
    return dict(name="Otway Blueberries", legal="Otway Blueberries", domain="otwayblueberries.com.au", logo=None, brand_text="Otway Blueberries", lang="en-AU",
        fonts=GF+"Bricolage+Grotesque:wght@600;700;800&family=Instrument+Sans:wght@400;500;600&display=swap",
        theme={"bg":"#ffffff","ink":"#1c2b57","head":"#1c2b57","mute":"#55607f","accent":"#2f4fb0","accent-d":"#233c8a","sun":"#ffe03d","soft":"#eef2fb","card":"#fff","line":"rgba(28,43,87,.14)","line2":"rgba(28,43,87,.28)","dark":"#1c2b57","dark-ink":"#e8edfa","dark-mute":"#c3cdea",
               "display":'"Bricolage Grotesque",system-ui,sans-serif',"dw":"700","dls":"-.025em","body":'"Instrument Sans",system-ui,sans-serif',"brand-font":'700 23px "Bricolage Grotesque",sans-serif',"fact-font":'700 30px "Bricolage Grotesque",sans-serif',"r-btn":"999px","r-img":"14px","foot":"#121c3b",
               "shade":"linear-gradient(180deg,rgba(14,24,54,.12) 0%,rgba(14,24,54,.35) 45%,rgba(14,24,54,.86) 100%)"},
        nav=[("Prices","price"),("Before you come","know"),("In shops","shops"),("The farm","farm")], cta=("Find us","visit"), body=body, css=OT_CSS,
        footer=dict(about="Pesticide free, pick your own blueberries at Gellibrand in the Otway Ranges.",
            cols=[("Pick",[flink("Prices","#price"),flink("Before you come","#know")]),("Buy",[flink("In shops","#shops"),flink("The farm","#farm")]),("Contact",[flink("03 5235 8185","#visit"),flink("otwayblueberries@gmail.com","#visit")])],
            credit="Photos from otwayblueberries.com.au. Prices and dates as listed there on 22 December 2026."))

# ---------------------------------------------------------------- Sunny Creek Organic
Q = "https://images.squarespace-cdn.com/content/v1/5490266ce4b06ab6fc163746/"
SC_CSS = """
.hero-split{background:#fff}.hero-split figure{background:#fff}.hero-split figure img{object-fit:contain}.hero-split picture{display:block;height:100%}
.today{display:grid;grid-template-columns:minmax(0,.8fr) repeat(3,minmax(0,1fr));gap:0;border-top:3px solid var(--accent);background:var(--card)}
.today>div{padding:30px 28px;border-right:1px solid var(--line)}.today>div:last-child{border-right:0}
.today h2{font-size:27px;line-height:1.15}.today h3{font-size:18px;margin-bottom:12px}.today ul{list-style:none;margin:0;padding:0}.today li{padding:6px 0}
.dot{display:inline-block;width:11px;height:11px;border-radius:50%;margin-right:10px}
.months{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:30px}.months button{min-height:46px;padding:0 20px;border:1px solid var(--line2);background:#fff;border-radius:3px;font:600 15px var(--body);color:var(--ink);cursor:pointer}
.months button[aria-pressed=true]{background:var(--accent);border-color:var(--accent);color:#fff}
.ripe{list-style:none;margin:0;padding:0;columns:3;column-gap:40px;min-height:200px}.ripe li{break-inside:avoid;padding:13px 0;border-bottom:1px solid var(--line);font-size:18px;font-weight:600;color:var(--head)}.ripe li span{display:block;font-weight:400;font-size:14.5px;color:var(--mute)}
.price{list-style:none;margin:26px 0 0;padding:0}.prices li{display:flex;justify-content:space-between;gap:20px;padding:16px 0;border-bottom:1px solid var(--line);font-size:18px}.prices li b{color:var(--accent)}
.prices{list-style:none;margin:26px 0 0;padding:0}
@media(max-width:1020px){.today{grid-template-columns:repeat(2,minmax(0,1fr))}.today>div{border-bottom:1px solid var(--line)}}
@media(max-width:860px){.ripe{columns:2}}@media(max-width:560px){.today{grid-template-columns:minmax(0,1fr)}.today>div{border-right:0}.ripe{columns:1}}
"""
SC_JS = """<script>(function(){var d=document,D=[["Red raspberries","Dec","Jan","Feb"],["Golden raspberries","Dec","Jan","Feb"],["Black raspberries","Dec","Jan"],["Blackberries","Dec","Jan","Feb","Mar"],["Gooseberries","Dec","Jan"],["Marionberries","Dec"],["Silvanberries","Dec"],["Youngberries","Dec"],["Boysenberries","Jan"],["Nashi fruit","Mar","Apr","May"],["Heritage apples","Mar","Apr","May"],["Chestnuts","Apr","May","Jun"],["Walnuts","Apr","May","Jun"],["Hazelnuts","Apr","May","Jun"],["Feijoas","May","Jun"]],T={Youngberries:"Late December",Boysenberries:"Early January"},u=d.getElementById('ripe'),b=d.querySelectorAll('.months button');
function s(m){u.textContent='';D.filter(function(r){return r.indexOf(m)>0}).forEach(function(r){var l=d.createElement('li'),p=d.createElement('span');l.textContent=r[0];p.textContent=T[r[0]]||(r.length>2?r[1]+' to '+r[r.length-1]:r[1]+' only');l.append(p);u.append(l)});b.forEach(function(x){x.setAttribute('aria-pressed',x.dataset.m===m)})}
b.forEach(function(x){x.addEventListener('click',function(){s(x.dataset.m)})});s('Dec')})();</script>"""

def sunnycreek():
    def bl(xs, col): return "<ul>" + "".join(f'<li><span class="dot" style="background:{col}"></span>{e(x)}</li>' for x in xs) + "</ul>"
    months = [("Dec","December"),("Jan","January"),("Feb","February"),("Mar","March"),("Apr","April"),("May","May"),("Jun","June")]
    body = f"""
<section class="hero hero-split"><div class="wrap">
<div class="rv"><h1>Over a hundred kinds of berry. Come and pick.</h1>
<p class="lead">A certified organic berry farm in the Strzelecki Ranges, an hour and a half from Melbourne.</p>
<div class="cta"><a class="btn" href="#today">What&rsquo;s ripe today</a><a class="btn line" href="#prices">Entry and prices</a></div></div>
<figure class="rv" style="--hero-ar:4/3"><picture><source media="(max-width:860px)" srcset="{Q}1449489149385-61BOOWOH3D7T7AKQEWQ5/wbg_cocktail05.jpg?format=750w">{img(Q+'1449489149385-61BOOWOH3D7T7AKQEWQ5/wbg_cocktail05.jpg?format=1000w','Raspberries, blackberries, currants, gooseberries and strawberries piled together',True)}</picture></figure></div></section>

<section class="s alt tight" id="today"><div class="wrap"><div class="today rv">
<div><h2>At the farm</h2><p class="mute" style="margin-top:10px">Updated Wednesday 23 December. Open every day except Christmas Day and New Year&rsquo;s Day.</p></div>
<div><h3>Plenty to pick</h3>{bl(["Red raspberries","Purple raspberries","Black raspberries","Youngberries","Red and white currants"],"#3f8a3a")}</div>
<div><h3>A lighter crop</h3>{bl(["Blackberries","Golden raspberries"],"#e0a21b")}</div>
<div><h3>Not for picking</h3>{bl(["Blueberries, in the shop only","Strawberries, between crops"],"#a7a3a0")}</div>
</div></div></section>

<section class="s" id="season"><div class="wrap">
<div class="head"><div><h2>When are you coming?</h2><p class="lead">Choose a month to see what we usually have. The weather has the last word, so check the board above before you leave.</p></div></div>
<div class="months" role="group" aria-label="Month">{''.join(f'<button type="button" data-m="{k}" aria-pressed="{"true" if i==0 else "false"}">{v}</button>' for i,(k,v) in enumerate(months))}</div>
<ul class="ripe" id="ripe" aria-live="polite"></ul>
</div></section>

<section class="s alt" id="prices"><div class="wrap story">
<div class="rv"><h2>A day at the farm.</h2>
<ul class="prices"><li><span>Adult</span><b>$12</b></li><li><span>Child, 2 to 12 years</span><b>$8</b></li><li><span>Family, 2 adults and 2 children</span><b>$35</b></li><li><span>Berries you pick</span><b>$21 a kilo</b></li></ul>
<p style="margin-top:26px">Wear sturdy shoes: no bare feet or thongs in the berry patch. Bring containers and a picnic. Eftpos is available.</p></div>
<figure class="rv" style="--story-ar:4/3">{img(Q+'1449662186458-D1H3R6T2X31V8DKH9VFG/DSC_0293.JPG?format=1000w','Picking berries along a tall row under netting')}</figure>
</div></section>

<section class="s" id="shop"><div class="wrap story">
<figure class="rv" style="--story-ar:1/1">{img(Q+'1449661898180-1G8PMUHMWZUI12A0ZGK0/DSC_2926.jpg?format=1000w','Sunny Creek Organic raspberry jam spread on toast')}</figure>
<div class="rv"><h2>Jam, cordial and frozen berries, all year.</h2><p class="lead">Made the old fashioned way in our own kitchen, with fruit and sugar and nothing artificial.</p><p>Raspberry, marionberry, loganberry, gooseberry, quince jelly, red currant jelly and more. From April to November, call first so someone is there to meet you.</p></div>
</div></section>

<section class="s dark" id="family"><div class="wrap story">
<div class="rv"><h2>Phil and Cathie&rsquo;s farm since 1980.</h2><p class="lead">What began as a small hobby farm is now 10 hectares of orchards and native forest, certified organic since 1988.</p><p class="mute">Phil Rowe and Cathie Taylor grow around 40 kinds of raspberry alone, in red, black, gold, pink and purple. The family still comes home every year for berry season.</p></div>
<figure class="rv" style="--story-ar:3/2">{img(Q+'1449658891586-ZORGO0YNF21UMKMCRUBD/DSC_0032.JPG?format=1000w','Working among the berry rows in a straw hat')}</figure>
</div></section>

<section class="s" id="visit"><div class="wrap"><div class="head"><div><h2>Find us.</h2></div></div>
{visit([("Farm gate","<p>69 Tudor Road, Trafalgar South<br>Victoria</p>"),("Open","<p>9am to 5pm every day in the December and January school holidays. Call first at other times.</p>"),("Contact",'<p><a href="#visit">0428 626 932</a><br><a href="#visit">(03) 5634 7526</a><br><a href="#visit">info@sunnycreekorganic.com</a></p>')])}
</div></section>{SC_JS}"""
    return dict(name="Sunny Creek Organic", legal="Sunny Creek Organic", domain="sunnycreekorganic.com", logo=None, brand_text="SUNNY CREEK ORGANIC", lang="en-AU",
        fonts=GF+"Josefin+Sans:wght@500;600;700&family=Nunito+Sans:opsz,wght@6..12,400;6..12,600&display=swap",
        theme={"bg":"#ffffff","ink":"#2c2524","head":"#2c2524","mute":"#6a5f5d","accent":"#c01c34","accent-d":"#981428","soft":"#faf5f1","card":"#fff","line":"rgba(44,37,36,.13)","line2":"rgba(44,37,36,.3)","dark":"#7d1326","dark-ink":"#fbeef0","dark-mute":"#f0ccd2",
               "display":'"Josefin Sans",system-ui,sans-serif',"dw":"600","dls":"-.02em","body":'"Nunito Sans",system-ui,sans-serif',"brand-font":'600 21px "Josefin Sans",sans-serif',"brand-ls":".06em","fact-font":'600 30px "Josefin Sans",sans-serif',"r-img":"3px","r-btn":"3px","foot":"#2b1115"},
        nav=[("Today","today"),("Season","season"),("Prices","prices"),("Jams","shop"),("Family","family")], cta=("Visit","visit"), body=body, css=SC_CSS,
        footer=dict(about="Certified organic berries, fruit and jam from Trafalgar South in West Gippsland.",
            cols=[("Pick",[flink("What's ripe today","#today"),flink("Season guide","#season"),flink("Prices","#prices")]),("Farm",[flink("Jams and frozen berries","#shop"),flink("The family","#family")]),("Contact",[flink("0428 626 932","#visit"),flink("info@sunnycreekorganic.com","#visit")])],
            credit="Photos from sunnycreekorganic.com. Berries and prices as listed there on 22 December 2026."))

# ---------------------------------------------------------------- The Bramble Farm
R = "https://www.bramblefarm.com.au/__static/"
BR_CSS = """
.brand span{font-style:normal}
.patch{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:0 30px}.patch li{font:400 clamp(27px,3.8vw,48px)/1.4 var(--display);color:var(--head)}.patch li.f{color:var(--mute)}
.patch li:not(:last-child):after{content:"/";margin-left:30px;color:var(--leaf);font-size:.7em}
.pack{background:var(--leaf);color:#fff;border-radius:6px;padding:44px;display:grid;grid-template-columns:minmax(0,1fr) auto;gap:30px;align-items:center}.pack h2{color:#fff;font-size:clamp(28px,3vw,38px)}.pack p{color:#eef5e8;margin-top:10px}.pack .p{font:400 clamp(48px,6vw,72px)/1 var(--display)}
.pack .p small{display:block;font:600 14.5px var(--body);margin-top:8px}
.big3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px}.big3 figure{margin:0;border-radius:6px;overflow:hidden;aspect-ratio:3/4;background:var(--soft)}.big3 img{width:100%;height:100%;object-fit:cover}
@media(max-width:860px){.pack{grid-template-columns:minmax(0,1fr);padding:30px}}
@media(max-width:520px){.big3{grid-template-columns:repeat(2,minmax(0,1fr))}.big3 figure:last-child{display:none}}
"""
def bramble():
    fruit = ["Raspberries","Blackberries","Youngberries","Jostaberries","Tayberries","Mulberries","Boysenberries","Red currants"]
    body = f"""
<section class="hero hero-split"><div class="wrap">
<div class="rv"><h1>Berries straight off the vine since 1985.</h1>
<p class="lead">Pick your own at Mark and Di Benson&rsquo;s farm in Langwarrin, then take home a jar of Di&rsquo;s conserve.</p>
<div class="cta"><a class="btn" href="#visit">Plan your visit</a><a class="btn line" href="#patch">What we grow</a></div>
<div class="hero-meta"><span><b>Farm shop</b> 9am to 5pm daily</span><span><b>Picking</b> 10am to 4pm daily</span></div></div>
<figure class="rv" style="--hero-ar:5/6">{img(R+'7b0cffb80c897328693eefbf42b71354/2921071-note_-097-w1024.jpg','Raspberries ripening on tall canes against the sky',True)}</figure></div></section>

<section class="s alt" id="patch"><div class="wrap">
<div class="head"><div><h2>In the patch</h2><p class="lead">The season runs from November to April. Favourites sell out, so give us a call before you drive over.</p></div></div>
<ul class="patch rv">{''.join(f'<li>{e(x)}</li>' for x in fruit)}<li class="f">Blueberries, frozen</li></ul>
</div></section>

<section class="s" id="farm"><div class="wrap">
<div class="story" style="margin-bottom:64px"><div class="rv"><h2>From 60 vines to 10,000.</h2></div><div class="rv"><p class="lead" style="margin:0">We started with 60 blackberry vines. Today there are about 10,000 vines of summer brambleberries, and about 28,000 raspberry canes that crop in summer and again in autumn.</p><p style="margin-top:16px">The playground is open every day, so there&rsquo;s something for the small ones when their buckets are full.</p></div></div>
<div class="big3 rv"><figure>{img(R+'29296107329b0f00b7995ae2b26be199/2921077-note_292(2).jpg','Two ripe blackberries on the vine')}</figure><figure>{img(R+'b52080c096bd52717f100a7fb09e016c/2929852-note_301.jpg','A cluster of blackberries ready to pick')}</figure><figure>{img(R+'96ebfdc19abf198536007200e7c8c245/352630-4589110146-_197x225.jpg','The Bramble Farm sign on a tree trunk')}</figure></div>
</div></section>

<section class="s dark" id="shop"><div class="wrap story">
<figure class="rv" style="--story-ar:4/3">{img(R+'3fac1b8dff6ce207e6df2de3df634323/352810-4589179173-copiar(2).jpg','Di holding up a jar at a stall stacked with conserves')}</figure>
<div class="rv"><h2>Di&rsquo;s conserves.</h2><p class="lead">Made here on the farm with more fruit and less sugar.</p><p class="mute">No preservatives, artificial colours or flavours. You&rsquo;ll also find juices, cold pressed honey and frozen berries in the farm shop.</p></div>
</div></section>

<section class="s tight"><div class="wrap"><div class="pack rv"><div><h2>The family value pack</h2><p>A kilo each of raspberries and blackberries, plus a kilo of frozen blueberries.</p></div><div class="p">$75<small>You save $15</small></div></div></div></section>

<section class="s alt" id="visit"><div class="wrap"><div class="head"><div><h2>Come and pick.</h2></div></div>
{visit([("Farm","<p>25 Lyppards Road<br>Langwarrin, Victoria 3910</p>"),("Hours",hours([("Farm shop","9am to 5pm"),("Picking","10am to 4pm"),("Open","7 days")])),("Contact",'<p><a href="#visit">(03) 9776 7018</a><br><a href="#visit">brambleb@bigpond.com</a></p><p style="margin-top:10px">Most major cards accepted.</p>')])}
</div></section>"""
    return dict(name="The Bramble Farm", legal="The Bramble Farm", domain="bramblefarm.com.au", logo=None, brand_text="The Bramble Farm", lang="en-AU",
        fonts=GF+"Young+Serif&family=Work+Sans:wght@400;500;600&display=swap",
        theme={"bg":"#fcfbf5","ink":"#2a1b2e","head":"#3c1539","mute":"#65586a","accent":"#8a1f52","accent-d":"#6b153e","leaf":"#48692f","soft":"#f1efe0","card":"#fff","line":"rgba(42,27,46,.14)","line2":"rgba(42,27,46,.3)","dark":"#3c1539","dark-ink":"#f6ecf4","dark-mute":"#dfc9db",
               "display":'"Young Serif",Georgia,serif',"dw":"400","body":'"Work Sans",system-ui,sans-serif',"brand-font":'400 24px "Young Serif",Georgia,serif',"fact-font":'400 30px "Young Serif",Georgia,serif',"hdr":"rgba(252,251,245,.95)","foot":"#200c1f"},
        nav=[("What we grow","patch"),("The farm","farm"),("Conserves","shop")], cta=("Visit","visit"), body=body, css=BR_CSS,
        footer=dict(about="Pick your own berries, conserves and honey at Langwarrin since 1985.",
            cols=[("Farm",[flink("What we grow","#patch"),flink("The farm","#farm")]),("Shop",[flink("Di's conserves","#shop"),flink("Hours","#visit")]),("Contact",[flink("(03) 9776 7018","#visit"),flink("brambleb@bigpond.com","#visit")])],
            credit="Photos from bramblefarm.com.au."))

SITES = {"blue-tree-honey-farm": bluetree, "otway-blueberries": otway, "sunny-creek-organic": sunnycreek, "bramble-farm": bramble}

if __name__ == "__main__":
    import sys, os
    out = "/home/claude/treta-concepts/public"
    for slug in (sys.argv[1:] or SITES):
        os.makedirs(f"{out}/{slug}", exist_ok=True)
        h = page(SITES[slug]())
        open(f"{out}/{slug}/index.html", "w").write(h)
        print(slug, len(h) // 1024, "KB")

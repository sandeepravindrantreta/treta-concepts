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

SITES = {"blue-tree-honey-farm": bluetree}

if __name__ == "__main__":
    import sys, os
    out = "/home/claude/treta-concepts/public"
    for slug in (sys.argv[1:] or SITES):
        os.makedirs(f"{out}/{slug}", exist_ok=True)
        h = page(SITES[slug]())
        open(f"{out}/{slug}/index.html", "w").write(h)
        print(slug, len(h) // 1024, "KB")

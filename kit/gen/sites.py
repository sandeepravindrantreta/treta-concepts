from pro import *

GF = "https://fonts.googleapis.com/css2?family="

# ---------------------------------------------------------------- Paradis Honey
P = "https://paradishoney.com/wp-content/uploads/"
def paradis():
    items = [
        ("6 x 1 lb containers of raw honey", "honey", "CAD $60.00", P+"2019/09/honey-1lb.jpg"),
        ("3 kg pail of raw honey", "honey", "CAD $60.00", P+"2019/10/IMG_9183.jpg"),
        ("7 kg pail of raw honey", "honey", "CAD $131.25", P+"2019/09/IMG_9184-e1568244382795.jpg"),
        ("15 kg pail of raw honey", "honey", "CAD $280.50", P+"2019/09/IMG_9185-e1568241806361.jpg"),
        ("Case of 24 containers of raw honey", "honey", "CAD $222.00", P+"2019/11/IMG_9520.jpg"),
        ("Six 1 lb containers of pollen", "pollen", "CAD $180.00", P+"2019/09/IMG_9187-e1568241839125.jpg"),
        ("50 lb box of pollen", "pollen", "CAD $1,250.00", P+"2019/09/IMG_9183-1.jpg"),
        ("Coloured beeswax", "wax", "From CAD $247.50", P+"2021/07/wax-black-and-teal.jpg"),
        ("Yellow beeswax", "wax", "From CAD $573.00", P+"2019/09/yellow-wax.jpg"),
        ("White beeswax", "wax", "From CAD $744.00", P+"2019/09/white-wax.jpg"),
        ("Packaged bees, 1 kg", "bees", "CAD $265.00 · minimum 50 packages", P+"2019/09/packaged-bees.jpg"),
        ("Packaged bees, 1.5 kg", "bees", "CAD $305.00 · minimum 50 packages", P+"2019/09/packaged-bees.jpg"),
    ]
    items = [dict(name=a, cat=b, price=c, img=d) for a, b, c, d in items]
    body = f"""
<section class="hero hero-full"><div class="bg">{img(P+'2019/10/slides_1.jpg','Honey dipper with clover flowers',True)}</div>
<div class="wrap"><span class="eyebrow">Girouxville, Alberta · Est. 1974</span>
<h1>Raw Alberta honey, from our family's hives.</h1>
<p class="lead">Seven generations of beekeeping. Raw, unpasteurized honey, pollen, beeswax and packaged bees, sold direct from the Paradis family.</p>
<div class="cta"><a class="btn" href="#shop">Shop honey</a><a class="btn line" href="#wholesale">Wholesale and bees</a></div></div></section>

<section class="s tight"><div class="wrap">{facts([("7th generation","of beekeepers in the Paradis family"),("3,500 colonies","kept across the Peace Country"),("Since 1974","Paradis Honey Ltd., Girouxville")])}</div></section>

<section class="s alt" id="shop"><div class="wrap">
<div class="head"><div><span class="eyebrow">The shop</span><h2>Honey, pollen and beeswax.</h2><p class="lead">Every product and price in one place, instead of spread across pages.</p></div></div>
{product_grid(items,[("all","All"),("honey","Honey"),("pollen","Pollen"),("wax","Beeswax"),("bees","Packaged bees")],4,"1/1")}
</div></section>

<section class="s" id="story"><div class="wrap story">
<figure class="rv">{img(P+'2022/07/1965-bees-fly-to-Canada-cropped-1536x1007.jpg','Packaged bees being loaded from a truck, from the Paradis family archive')}<figcaption>From the family archive: packaged bees arriving for the season.</figcaption></figure>
<div class="rv"><span class="eyebrow">Our story</span><h2>A family that follows the bees.</h2>
<p class="lead">The Paradis story in Alberta starts with Charles Paradis, who came west from St. Hughes de Bagot, Quebec.</p>
{timeline([("1954","Charles Paradis begins keeping bees in Alberta's Peace Country."),("1960s","The family starts flying in packaged bees from Chico, California."),("1974","Jean Luc Paradis founds Paradis Honey Ltd. in Girouxville."),("Today","Michael and Lise run the business with Tyler, the next generation.")])}
</div></div></section>

<section class="s dark" id="sponsor"><div class="wrap">
<div class="head"><div><span class="eyebrow" style="color:#f3c25a">Sponsor a hive</span><h2>Help keep a colony buzzing.</h2><p class="lead" style="color:#d9cbb4">Choose a level and support the work behind every jar.</p></div></div>
<div class="trio quad">
<div class="tile rv"><h3>Queen</h3><p>CAD $400</p></div><div class="tile rv"><h3>Drone</h3><p>CAD $200</p></div><div class="tile rv"><h3>Worker</h3><p>CAD $100</p></div><div class="tile rv"><h3>Supporter</h3><p>CAD $50</p></div></div>
</div></section>

<section class="s" id="wholesale"><div class="wrap formwrap">
<div class="rv"><span class="eyebrow">Wholesale and packaged bees</span><h2>Order in bulk.</h2><p class="lead" style="margin-top:16px">Pails, cases, pollen, beeswax and packaged bees for beekeepers. Send a request and the family confirms availability and delivery.</p>
<div class="duo" style="margin-top:32px"><figure>{img(P+'2019/08/shop-picture.jpg','The Paradis Honey facility in Girouxville')}</figure><figure>{img('img/frame.jpg','A frame of capped honeycomb')}</figure></div></div>
{form([("text","Name"),("email","Email"),("select","Product","",["Raw honey pails","Cases of 1 lb containers","Pollen","Beeswax","Packaged bees (1 kg)","Packaged bees (1.5 kg)"]),("text","Quantity"),("textarea","Delivery location and notes")],"Send request")}
</div></section>

<section class="s alt" id="contact"><div class="wrap">
<div class="head"><div><span class="eyebrow">Contact</span><h2>Visit or get in touch.</h2></div></div>
{visit([("Address","<p>Paradis Honey Ltd.<br>Girouxville, Alberta, Canada</p>"),("Hours",hours([("Monday to Friday","8:30 am to 5 pm"),("Saturday and Sunday","Closed")])),("Contact",'<p><a href="#contact">(780) 323-4183</a><br><a href="#contact">info@paradishoney.com</a></p>')])}
</div></section>"""
    return dict(name="Paradis Honey", legal="Paradis Honey Ltd.", domain="paradishoney.com", logo=P+"2019/09/455454_ParadisHoneyLogo1_091019.png", brand_text="Paradis Honey",
        fonts=GF+"Fraunces:opsz,wght@9..144,500;9..144,600&family=Source+Sans+3:wght@400;500;600&display=swap",
        theme={"bg":"#fbf7ef","ink":"#2a1e14","head":"#2a1e14","mute":"#6b5a48","accent":"#b7700f","accent-d":"#955a09","soft":"#f3ead9","line":"rgba(42,30,20,.12)","line2":"rgba(42,30,20,.28)","dark":"#2a1e14","dark-ink":"#efe4d2","dark-mute":"#d9cbb4",
               "display":"Fraunces,Georgia,serif","body":'"Source Sans 3",system-ui,sans-serif',"brand-font":"600 21px Fraunces,Georgia,serif","fact-font":"600 30px Fraunces,Georgia,serif","logo-h":"48px","hdr":"rgba(251,247,239,.94)","foot":"#1f160f"},
        nav=[("Shop","shop"),("Our story","story"),("Sponsor a hive","sponsor"),("Contact","contact")], cta=("Wholesale","wholesale"), body=body,
        footer=dict(about="Raw, unpasteurized Alberta honey, pollen, beeswax and packaged bees from the Paradis family.",
            cols=[("Shop",[flink("Honey","#shop"),flink("Pollen","#shop"),flink("Beeswax","#shop"),flink("Packaged bees","#wholesale")]),("Family",[flink("Our story","#story"),flink("Sponsor a hive","#sponsor")]),("Contact",[flink("(780) 323-4183","#contact"),flink("info@paradishoney.com","#contact")])],
            credit="Product photos from paradishoney.com. Honeycomb photo: Unsplash."))

# ---------------------------------------------------------------- Aussie Whip Maker
A = "https://www.aussiewhipmaker.com/wp-content/"
def whip():
    kb, rb, ks, rs = A+"uploads/2015/06/8PKangaroo-Hide-Bull-Whip-400x221.jpg", A+"uploads/2015/05/whip3-1.jpg", A+"uploads/2015/05/IMG_1576-edited-big.jpg", A+"uploads/2015/05/whips-1.jpg"
    rows = [("4 ft x 8 plait kangaroo hide bullwhip","kb","AUD $397.60",kb),("6 ft x 8 plait kangaroo hide bullwhip","kb","AUD $461.44",kb),("6 ft x 12 plait kangaroo hide bullwhip","kb","AUD $589.12",kb),("8 ft x 12 plait kangaroo hide bullwhip","kb","AUD $644.00",kb),("12 ft x 12 plait kangaroo hide bullwhip","kb","AUD $926.24",kb),
            ("7 ft x 12 plait red hide bullwhip","rb","AUD $511.84",rb),("9 ft x 12 plait red hide bullwhip","rb","AUD $576.80",rb),
            ("5 ft x 4 plait kangaroo hide stockwhip","ks","AUD $292.32",ks),("6 ft x 8 plait kangaroo hide stockwhip","ks","AUD $584.64",ks),("7 ft x 12 plait kangaroo hide stockwhip","ks","AUD $645.12",ks),("8 ft x 12 plait kangaroo hide stockwhip","ks","AUD $672.00",ks),
            ("4 ft x 4 plait red hide yard whip","rs","AUD $182.56",rs),("6 ft x 4 plait red hide stockwhip","rs","AUD $232.96",rs),("3 ft x 4 plait red hide kids whip","rs","AUD $151.20",rs)]
    tags = {"7 ft x 12 plait red hide bullwhip":"Chosen by cattlemen working on foot","7 ft x 12 plait kangaroo hide stockwhip":"The usual pick for use from the saddle","8 ft x 12 plait kangaroo hide stockwhip":"Keeps wild cattle at a distance"}
    items = [dict(name=a, cat=b, price=c, img=d, tag=tags.get(a, "")) for a, b, c, d in rows]
    body = f"""
<section class="hero hero-split"><div class="wrap">
<div class="rv"><span class="eyebrow">Macleay Island, Queensland</span>
<h1>Australian whips, plaited by hand since 1846.</h1>
<p class="lead">Stockwhips and bullwhips in kangaroo hide and red hide, made by Gayle Nemeth, fifth generation of the Nemeth whipmaking family.</p>
<div class="cta"><a class="btn" href="#range">See the whips</a><a class="btn line" href="#order">Order a whip</a></div>
<div class="hero-meta"><span><b>7 days</b> 8 am to 8 pm</span><span><b>(07) 3409 4019</b></span><span>Prices in AUD</span></div></div>
<figure class="rv">{img('img/ride.jpg','A rider driving cattle across open country at sunset',True)}</figure></div></section>

<section class="s alt" id="range"><div class="wrap">
<div class="head"><div><span class="eyebrow">The range</span><h2>Bullwhips and stockwhips.</h2><p class="lead">Every whip is made to order. Filter by type to compare lengths, plaits and prices.</p></div></div>
{product_grid(items,[("all","All whips"),("kb","Kangaroo bullwhips"),("rb","Red hide bullwhips"),("ks","Kangaroo stockwhips"),("rs","Red hide stockwhips")],4,"4/3")}
</div></section>

<section class="s" id="story"><div class="wrap story">
<figure class="rv" style="--story-ar:7/8">{img(A+'themes/aussewhipmaker/images/gayle-nameth-whips.jpg','Gayle Nemeth with her whips')}<figcaption>Gayle Nemeth, whipmaker.</figcaption></figure>
<div class="rv"><span class="eyebrow">The family</span><h2>Five generations of whipmaking.</h2>
<p class="lead">The craft came to Australia with Joseph Nemeth in 1846 and has been handed down ever since.</p>
<p class="mute">Gayle makes the real Australian stockwhip, the kind made famous at the Sydney 2000 Olympic Games Opening Ceremony, and the workshop supplies the Australian Stockman's Hall of Fame.</p>
<div class="duo" style="margin-top:30px"><figure>{img(A+'uploads/2015/05/bullwhip-slide1.jpg','A finished bullwhip')}</figure><figure>{img(A+'uploads/2015/05/whip-kit-slide1.jpg','Whip kit components laid out')}</figure></div></div></div></section>

<section class="s dark"><div class="wrap">
<div class="head"><div><span class="eyebrow" style="color:#e2b36b">Which whip?</span><h2>Matched to the work.</h2></div></div>
<div class="trio quad">
<div class="tile rv"><h3>On foot</h3><p>7 ft x 12 plait red hide bullwhip. AUD $511.84</p></div>
<div class="tile rv"><h3>From the saddle</h3><p>7 ft x 12 plait kangaroo hide stockwhip. AUD $645.12</p></div>
<div class="tile rv"><h3>Wild cattle</h3><p>8 ft x 12 plait kangaroo hide stockwhip. AUD $672.00</p></div>
<div class="tile rv"><h3>First whip</h3><p>3 ft x 4 plait red hide kids whip. AUD $151.20</p></div></div></div></section>

<section class="s" id="order"><div class="wrap formwrap">
<div class="rv"><span class="eyebrow">Order</span><h2>Request your whip.</h2><p class="lead" style="margin-top:16px">Choose the type, length and plait. Gayle confirms the details and the price before she starts.</p>
<figure style="margin:32px 0 0;border-radius:6px;overflow:hidden;aspect-ratio:16/10">{img('img/cattle.jpg','Cattle in a dusty stockyard')}</figure></div>
{form([("text","Name"),("email","Email"),("select","Whip","",["Kangaroo hide bullwhip","Red hide bullwhip","Kangaroo hide stockwhip","Red hide stockwhip","Kids whip"]),("select","Length","",["3 ft","4 ft","5 ft","6 ft","7 ft","8 ft","9 ft","12 ft"]),("select","Plait","",["4 plait","8 plait","12 plait"]),("select","Payment","",["PayPal","Direct deposit","Visa","MasterCard"]),("textarea","Notes, colours or engraving")],"Send request")}
</div></section>

<section class="s alt" id="contact"><div class="wrap">
<div class="head"><div><span class="eyebrow">Contact</span><h2>Talk to the whipmaker.</h2></div></div>
{visit([("Workshop","<p>20 Wake Street<br>Macleay Island QLD 4184<br>Australia</p>"),("Hours",hours([("Every day","8 am to 8 pm")])),("Contact",'<p><a href="#contact">(07) 3409 4019</a><br><a href="#contact">+61 7 3409 4019</a><br><a href="#contact">whipmaker@aussiewhipmaker.com</a></p>')])}
</div></section>"""
    return dict(name="Aussie Whip Maker", legal="Aussie Whip Maker or G. J. Nemeth", domain="aussiewhipmaker.com", logo=None, brand_text="Aussie Whip Maker",
        fonts=GF+"DM+Serif+Display&family=Work+Sans:wght@400;500;600&display=swap",
        theme={"bg":"#f6f1ea","ink":"#231a13","head":"#231a13","mute":"#6e5f51","accent":"#9b3b22","accent-d":"#7e2f1a","soft":"#ece3d6","line":"rgba(35,26,19,.12)","line2":"rgba(35,26,19,.28)","dark":"#2b2018","dark-ink":"#efe6da","dark-mute":"#cdbfae",
               "display":'"DM Serif Display",Georgia,serif',"dw":"400","body":'"Work Sans",system-ui,sans-serif',"brand-font":'400 24px "DM Serif Display",Georgia,serif',"fact-font":'400 30px "DM Serif Display",Georgia,serif',"hero-ar":"5/6","hdr":"rgba(246,241,234,.94)","foot":"#1d1610"},
        nav=[("Whips","range"),("The family","story"),("Contact","contact")], cta=("Order a whip","order"), body=body,
        footer=dict(about="Hand-plaited Australian stockwhips and bullwhips by Gayle Nemeth, Macleay Island, Queensland.",
            cols=[("Whips",[flink("Bullwhips","#range"),flink("Stockwhips","#range"),flink("Kids whips","#range")]),("Order",[flink("Request a whip","#order"),flink("PayPal, deposit, Visa, MasterCard","#order")]),("Contact",[flink("(07) 3409 4019","#contact"),flink("whipmaker@aussiewhipmaker.com","#contact")])],
            credit="Whip photos from aussiewhipmaker.com. Landscape photos: Unsplash."))

# ---------------------------------------------------------------- Walkley Clogs
W = "https://www.clogs.co.uk/index_htm_files/"
def walkley():
    rows = [("Men's slip-ons","From £85.00","New style £90, with buckle £85, hand-dyed and tooled £112",W+"43940@2x.jpg"),("Safety and boot clogs","Safety Derby £180.00","Internal toecap, tested to EN345, rubber or iron soling",W+"43939@2x.jpg"),
            ("Women's clogs","Made to order","Slip-ons and more, in a range of leathers and colours",W+"43949@2x.jpg"),("Children's clogs","Made to order","Made to size for growing feet",W+"43943@2x.jpg"),
            ("Dance and shoe clogs","Made to order","Gibson, bar style and dance clogs, made individually",W+"43942@2x.jpg"),("Clog purses, belts and gifts","Gift sets","Small leather gifts and gift baskets",W+"43952@2x.jpg")]
    items = [dict(name=a, price=b, tag=c, img=d) for a, b, c, d in rows]
    body = f"""
<section class="hero hero-split"><div class="wrap">
<div class="rv"><span class="eyebrow">Clog makers · Mytholmroyd, West Yorkshire</span>
<h1>The great British clog, made by hand.</h1>
<p class="lead">Leather uppers on wooden soles, made in our shop near Hebden Bridge. Call in, watch your clogs being made and talk to the clog makers.</p>
<div class="cta"><a class="btn" href="#styles">See the styles</a><a class="btn line" href="#visit">Visit the shop</a></div>
<div class="hero-meta"><span><b>Tue to Sat</b> open from 10 am</span><span><b>01422 885757</b></span></div></div>
<figure class="rv crop" style="--hero-ar:592/680">{img(W+'43937@2x.jpg','Shelves of colourful handmade clogs in the Walkley shop',True)}</figure></div></section>

<section class="s tight"><div class="wrap">{facts([("Any size","Every clog can be made to your size"),("Five leathers","Black, red, blue, pink and orange"),("EN345","Safety clogs tested to the standard")])}</div></section>

<section class="s alt" id="styles"><div class="wrap">
<div class="head"><div><span class="eyebrow">Styles</span><h2>Clogs for work, dance and every day.</h2><p class="lead">Prices from the current site where listed. If you don't see what you want, just ask.</p></div></div>
{product_grid(items,None,3,"5/4")}
</div></section>

<section class="s" id="makers"><div class="wrap story">
<figure class="rv">{img(W+'43938@2x.jpg','A clog maker at work in the shop')}</figure>
<div class="rv"><span class="eyebrow">The clog makers</span><h2>Made the way clogs have always been made.</h2>
<p class="lead">Alan, master clog maker, and Nigel, clog maker, make the clogs. Sue manages the shop and does the stitching.</p>
<p class="mute">Natural leather and wood keep feet cool in summer and warm in winter. Safety clogs have an internal toecap, with rubber or iron soling.</p>
<div class="duo" style="margin-top:30px"><figure>{img(W+'43946@2x.jpg','The mill building that houses the clog shop')}</figure><figure>{img(W+'43951@2x.jpg','A customer with flowers wearing clogs')}</figure></div></div></div></section>

<section class="s alt" id="order"><div class="wrap formwrap">
<div class="rv"><span class="eyebrow">Order a pair</span><h2>Choose your style, size and leather.</h2><p class="lead" style="margin-top:16px">Send a request and the clog makers confirm your pair before they start.</p></div>
{form([("text","Name"),("email","Email"),("select","Style","",["Men's slip-on with buckle","Men's new style slip-on","Hand-dyed tooled slip-on","Safety Derby clog","Boot clog","Women's clog","Children's clog","Dance clog"]),("select","Size (EU)","",[str(s) for s in range(30,47)]),("select","Leather","",["Black","Red","Blue","Pink","Orange"]),("select","Soling","",["Rubber","Irons"]),("textarea","Anything else")],"Send request")}
</div></section>

<section class="s dark" id="visit"><div class="wrap">
<div class="head"><div><span class="eyebrow" style="color:#ff8a80">Visit</span><h2>See clogs being made in Mytholmroyd.</h2></div></div>
{visit([("Opening times",hours([("Monday","Closed"),("Tuesday to Thursday","10 am to 4 pm"),("Friday","10 am to 2 pm"),("Saturday","10 am to 4 pm")])),("Finding us","<p>On the A646 Burnley Road, follow the brown signs for the clog factory. Less than 10 minutes' walk from Mytholmroyd station, with buses between Burnley and Halifax about every 30 minutes.</p>"),("Address","<p>Unit 10, Mount Pleasant Mills<br>Midgley Road, Mytholmroyd<br>Hebden Bridge, West Yorkshire HX7 5LR</p><p style=\"margin-top:12px\"><a href=\"#visit\">01422 885757</a><br><a href=\"#visit\">walkclogs@aol.com</a></p>")])}
</div></section>"""
    return dict(name="Walkley Clogs", legal="Walkley Clogs", domain="clogs.co.uk", logo=None, brand_text="Walkley Clogs",
        fonts=GF+"Archivo:wght@600;700;800&family=Source+Sans+3:wght@400;500;600&display=swap",
        theme={"bg":"#faf7f1","ink":"#1b2340","head":"#1b2340","mute":"#555c74","accent":"#b32626","accent-d":"#922020","soft":"#efe9dc","line":"rgba(27,35,64,.12)","line2":"rgba(27,35,64,.26)","dark":"#1b2a63","dark-ink":"#e6e9f5","dark-mute":"#cfd5ea",
               "display":"Archivo,system-ui,sans-serif","dw":"800","dls":"-.02em","body":'"Source Sans 3",system-ui,sans-serif',"brand-font":"800 20px Archivo,sans-serif","brand-ls":".08em","fact-font":"800 28px Archivo,sans-serif","hdr":"rgba(250,247,241,.94)","foot":"#141c3a"},
        css=".brand span{text-transform:uppercase}.hero-split figure.crop img,.loaded .hero-split figure.crop img{transform:scale(1.2)}",
        nav=[("Styles","styles"),("The makers","makers"),("Visit","visit")], cta=("Order a pair","order"), body=body,
        footer=dict(about="Traditional hand-made clogs from Mytholmroyd, near Hebden Bridge.",
            cols=[("Clogs",[flink("All styles","#styles"),flink("Order a pair","#order")]),("Visit",[flink("Opening times","#visit"),flink("Finding us","#visit")]),("Contact",[flink("01422 885757","#visit"),flink("walkclogs@aol.com","#visit")])],
            credit="Photos from clogs.co.uk."))

# ---------------------------------------------------------------- Ahinsa Tea
H = "https://ahinsatea.com/wp-content/uploads/"
def ahinsa():
    body = f"""
<section class="hero hero-full"><div class="bg">{img('img/hills.jpg','Rows of tea bushes on rolling hills in Sri Lanka',True)}</div>
<div class="wrap"><span class="eyebrow">Nilmini Estates · Morawaka, Sri Lanka</span>
<h1>Organic Ceylon tea, grown with kindness.</h1>
<p class="lead">Ahinsa means non-violent. Since 1999 our certified organic tea has been made with respect for people, animals, plants and the land beside the Dellawa forest.</p>
<div class="cta"><a class="btn" href="#buyers">Buyer enquiries</a><a class="btn line" href="#teas">Our teas</a></div></div></section>

<section class="s tight"><div class="wrap">{facts([("1999","The first Ahinsa organic black tea"),("186 farmers","Supply leaf from certified organic land"),("5 certificates","EU, NOP/USDA, JAS, Fairtrade, Rainforest Alliance")])}</div></section>

<section class="s" id="teas"><div class="wrap">
<div class="head"><div><span class="eyebrow">Our teas</span><h2>Three lines from one estate.</h2><p class="lead">Black, green, white and herbal teas, made to buyers' requirements.</p></div></div>
<div class="grid" style="--gcols:3;--card-ar:4/3">
<article class="card rv"><div class="ph">{img(H+'2021/04/freshness.jpg','A cup of Ahinsa black tea')}</div><h3>Ahinsa Organic Tea</h3><p class="price">Fully certified organic, to NOP/USDA, EU and JAS standards through Control Union.</p></article>
<article class="card rv"><div class="ph">{img(H+'2021/04/farming.jpg','Tea pluckers working in the field')}</div><h3>Millawa Tea</h3><p class="price">Leaf from about 100 neighbouring farmers converting to organic, processed and sold with our support.</p></article>
<article class="card rv"><div class="ph">{img('img/leaves.jpg','Close-up of fresh tea leaves')}</div><h3>Shanaka Tea</h3><p class="price">The estate's conventional, non-organic line.</p></article></div>
</div></section>

<section class="s alt" id="estate"><div class="wrap story">
<figure class="rv" style="--story-ar:1/1">{img(H+'2021/04/f6-510x520.jpg','The Nilmini Estate sign at the organic tea plantation')}</figure>
<div class="rv"><span class="eyebrow">The estate</span><h2>One of the most bio-diverse tea gardens in Sri Lanka.</h2>
<p class="lead">Ahinsa began in 1999 as a hand-made organic black tea from the small Nilmini Estate in the south of the island.</p>
<p class="mute">Today Nilmini Estates (Pvt) Ltd also grows black pepper, cinnamon, ginger, lemongrass, vanilla and medicinal herbs. Every supplying farm is inspected by our internal control system and audited each year.</p>
<div class="duo" style="margin-top:30px"><figure>{img(H+'2021/04/organic.jpg','Pluckers in the organic tea garden')}</figure><figure>{img(H+'2021/04/e12-510x520.jpg','The Ahinsa Tea factory team')}</figure></div></div></div></section>

<section class="s dark"><div class="wrap">
<div class="head"><div><span class="eyebrow" style="color:#c9dfa8">Certified</span><h2>Organic integrity you can check.</h2><p class="lead">Certificates available on request for every shipment.</p></div></div>
<div class="trio quad">
<div class="tile rv"><h3>EU organic</h3><p>Control Union</p></div><div class="tile rv"><h3>NOP / USDA</h3><p>Control Union</p></div><div class="tile rv"><h3>JAS</h3><p>Japan organic</p></div><div class="tile rv"><h3>Fairtrade</h3><p>Fairtrade certified</p></div>
<div class="tile rv"><h3>Rainforest Alliance</h3><p>Certified</p></div><div class="tile rv"><h3>SriCert</h3><p>Sri Lanka</p></div><div class="tile rv"><h3>GHG</h3><p>Greenhouse gas certificate</p></div></div></div></section>

<section class="s" id="buyers"><div class="wrap formwrap">
<div class="rv"><span class="eyebrow">For buyers</span><h2>Ask for samples and prices.</h2><p class="lead" style="margin-top:16px">Tell us what you need and the sales team replies with availability, grades and certificates. We work weekends too.</p>
<figure style="margin:32px 0 0;border-radius:6px;overflow:hidden;aspect-ratio:16/10">{img('img/estate.jpg','Tea estate with trees and mountains')}</figure></div>
{form([("text","Name"),("text","Company"),("email","Email"),("text","Country"),("select","Tea","",["Organic black tea","Green tea","White tea","Herbal tea","Spices"]),("text","Quantity (kg)"),("textarea","Grades, packing or certificates needed")],"Send enquiry")}
</div></section>

<section class="s alt" id="contact"><div class="wrap">
<div class="head"><div><span class="eyebrow">Contact</span><h2>Visit the estate.</h2></div></div>
{visit([("Address","<p>Nilmini Estates (Pvt) Ltd<br>Ihala Millawa, Morawaka<br>Sri Lanka</p>"),("Sales",'<p><a href="#contact">sales@ahinsatea.com</a><br><a href="#contact">+94 72 825 1384</a></p>'),("Hours","<p>Enquiries answered every day, including weekends.</p>")])}
</div></section>"""
    return dict(name="Ahinsa Tea", legal="Nilmini Estates (Pvt) Ltd or Ahinsa Tea", domain="ahinsatea.com", logo=H+"2021/04/ahinsa-tea-logo.jpg", brand_text="Ahinsa Tea",
        fonts=GF+"Lora:wght@500;600&family=Nunito+Sans:wght@400;600;700&display=swap",
        theme={"bg":"#f7f6f0","ink":"#1f2a1c","head":"#1f2a1c","mute":"#5d6a57","accent":"#3d6b2f","accent-d":"#2f5524","soft":"#ecefe2","line":"rgba(31,42,28,.12)","line2":"rgba(31,42,28,.26)","dark":"#1f2f1b","dark-ink":"#e7eee0","dark-mute":"#c3d1b9",
               "display":"Lora,Georgia,serif","dw":"600","body":'"Nunito Sans",system-ui,sans-serif',"brand-font":"600 21px Lora,Georgia,serif","fact-font":"600 30px Lora,Georgia,serif","logo-h":"46px","hdr":"rgba(247,246,240,.94)","foot":"#172314","hero-eyebrow":"#d9ecc4","shade":"linear-gradient(90deg,rgba(12,22,10,.82) 0%,rgba(12,22,10,.55) 42%,rgba(12,22,10,.12) 75%),linear-gradient(180deg,rgba(0,0,0,0) 55%,rgba(0,0,0,.35) 100%)"},
        nav=[("Our teas","teas"),("The estate","estate"),("Contact","contact")], cta=("Buyer enquiries","buyers"), body=body,
        footer=dict(about="Certified organic Ceylon tea from Nilmini Estates, Ihala Millawa, Morawaka, Sri Lanka.",
            cols=[("Teas",[flink("Ahinsa Organic","#teas"),flink("Millawa","#teas"),flink("Shanaka","#teas")]),("Estate",[flink("Our estate","#estate"),flink("Buyer enquiries","#buyers")]),("Contact",[flink("sales@ahinsatea.com","#contact"),flink("+94 72 825 1384","#contact")])],
            credit="Estate photos from ahinsatea.com. Landscape photos: Jerry Kavan, Steffen Bertram, Agnieszka Stankiewicz (Unsplash)."))

# ---------------------------------------------------------------- Rossa Pottery
R = "https://cdn.prod.website-files.com/5f7210da54ebef01ebfca916/"
R2 = "https://cdn.prod.website-files.com/5f7210db57a274d473139c9d/"
def rossa():
    rows = [("Round Mug","mugs","€26.00","5f72355691ac909b9adda297_round-mug-001-p-500.jpeg"),("Straight Mug","mugs","€26.00","5f72332b4165e2938aed6178_straight-mug-001-p-500.jpeg"),("Beer Mug","mugs","€34.00","5f72275da4e4f5c5e3b1e20b_beer-mug-001-p-500.jpeg"),
            ("Small Jug","jugs","€28.00","5f73d19991399aa11e8a3c5b_small-jug-p-500.jpeg"),("Medium Jug","jugs","€56.00","5f73d55d3b28e561bbe2c1e4_medium-jug-p-500.jpeg"),("Large Jug","jugs","€69.00","5f73d54d99bcb770042cc35c_large-jug22-p-500.jpeg"),("Medium Pitcher Jug","jugs","€54.00","5f73d1b8b8876303fd7dfc08_medium-pitcher-p-500.jpeg"),("Large Pitcher Jug","jugs","€69.00","5f73d1d17f7b0c3c9b4793d9_large-pitcher-jug-p-500.jpeg"),
            ("Sugar Bowl","bowls","€28.00","5f73d16a7d31c92749416eaf_sugar-bowl-p-500.jpeg"),("Small Serving Bowl","bowls","€39.00","5f73cf85b0cb1561b870c543_small-serving-bowl-p-500.jpeg"),("Medium Serving Bowl","bowls","€43.00","5f73cf430d157c54cff62728_medium-serving-bowl-p-500.jpeg"),("Large Serving Bowl","bowls","€69.00","5f73ce97c61b86c416ee57cb_large-serving-bowl-p-500.jpeg"),("Large Bowl","bowls","€99.00","5f73ce350d157c8466f62149_large-bowl-p-500.jpeg"),("Oval Bowl","bowls","€69.00","5f73cb334937c8c146e54b1a_ovel-bowl-p-500.jpeg"),("Small Fluted Bowl","bowls","€40.00","5f73cb06a9b8210fb85281c2_small-flutted-bowl-p-500.jpeg"),("Medium Fluted Bowl","bowls","€69.00","5f73c94f91399ac6568a275c_medium-flutted-bowl-p-500.jpeg"),("Medium Pinched Bowl","bowls","€69.00","5f73cf960157fada06136e6b_medium-pinched-bowl-p-500.jpeg"),
            ("Square Biscuit Plate","plates","€42.00","5f73d15966e83013e71b4e4f_square-biscuit-plate-p-500.jpeg"),("Large Plate","plates","€90.00","5f73ca89f131047a1e5265fe_large-plate-p-500.jpeg"),("Mini Celtic Platter","plates","€69.00","5f73cfad91399aae548a3b2e_medium-celtic-platter-p-500.jpeg"),
            ("Lily Vase","vases","€92.00","5f73d2f6ecfbb83221794abd_lilly-vase-p-800.jpeg"),("Large Rose Vase","vases","€54.00","5f73d57af13104d475527a01_large-rose-vase-p-800.jpeg")]
    items = [dict(name=a, cat=b, price=c, img=R2+d, tag=("Sold out" if a == "Mini Celtic Platter" else "")) for a, b, c, d in rows]
    body = f"""
<section class="hero hero-split"><div class="wrap">
<div class="rv"><span class="eyebrow">Cashel, Co. Tipperary · Since 1962</span>
<h1>Ireland's oldest handmade pottery.</h1>
<p class="lead">Every piece is thrown by hand on the wheel and finished in Ned Walsh's original glazes. No machines, no moulds.</p>
<div class="cta"><a class="btn" href="#shop">Shop the pottery</a><a class="btn line" href="#visit">Visit us in Cashel</a></div>
<div class="hero-meta"><span><b>Dishwasher safe</b></span><span><b>Oven safe</b> for warming</span><span>Shipped in Ireland and abroad</span></div></div>
<figure class="rv">{img(R+'5f722144291d030da3f15dd1_making-pottery-003.jpg','Hands shaping clay on the potter\'s wheel',True)}</figure></div></section>

<section class="s alt" id="shop"><div class="wrap">
<div class="head"><div><span class="eyebrow">The shop</span><h2>Made to be used every day.</h2><p class="lead">Mugs, jugs, bowls, plates and vases in Rossa's blue and earth glazes.</p></div></div>
{product_grid(items,[("all","All"),("mugs","Mugs"),("jugs","Jugs"),("bowls","Bowls"),("plates","Plates"),("vases","Vases")],4,"4/5")}
</div></section>

<section class="s" id="story"><div class="wrap story">
<figure class="rv">{img(R+'5f7360af36fc0bc32e80953d_rossa-pottery-shop-p-800.jpeg','Alan and Sarah Walsh outside the Rossa Pottery shop on Main Street, Cashel')}<figcaption>Alan and Sarah Walsh at the shop on Main Street.</figcaption></figure>
<div class="rv"><span class="eyebrow">Our story</span><h2>From a stable yard to the world.</h2>
<p class="lead">Ned Walsh worked as a wages clerk at Pinewood Studios in London until the set designers told him to go to art college.</p>
{timeline([("1950s","Ned studies pottery and sculpture and creates the secret formula for Rossa's glazes."),("1962","He opens Rossa Pottery in a stable yard behind a pub on Main Street, Cashel, and exports all over the world."),("Later","Alan joins his father and together they create Rossa's blue range."),("1997","Sarah joins. The three perfect the range made today, from Ned's original glaze notebook.")])}
</div></div></section>

<section class="s tight alt"><div class="wrap"><div class="duo">
<figure class="rv">{img(R+'5f72557f420100244fe2cd91_mugs-002.jpg','Rossa mugs and jug on a table')}</figure>
<figure class="rv">{img(R+'5f7334b04b7bce0344effb02_making-pottery-002.jpg','Pottery drying on shelves in the workshop')}</figure></div></div></section>

<section class="s dark" id="visit"><div class="wrap">
<div class="head"><div><span class="eyebrow" style="color:#9cc3e6">Visit</span><h2>Under the Rock of Cashel.</h2><p class="lead">Call into the shop and workshop on Main Street.</p></div></div>
{visit([("Address","<p>Rossa Pottery<br>77 Main Street, Cashel<br>Co. Tipperary E25 TV79, Ireland</p>"),("Phone","<p>Workshop and shop<br><a href=\"#visit\">+353 (0)62 65899</a></p>"),("Email",'<p><a href="#visit">sarah@rossapottery.ie</a></p>')])}
</div></section>"""
    return dict(name="Rossa Pottery", legal="Rossa Pottery", domain="rossapottery.ie", logo=R+"5f7349ab9adf7a00423e3ed8_rossa-pottery-logo-bigger-blue-p-500.png", brand_text=None,
        fonts=GF+"Newsreader:opsz,wght@6..72,500;6..72,600&family=Karla:wght@400;500;600&display=swap",
        theme={"bg":"#fbf9f5","ink":"#1d2733","head":"#1d2733","mute":"#5c6672","accent":"#2b5f8f","accent-d":"#214b72","soft":"#f0ece4","line":"rgba(29,39,51,.12)","line2":"rgba(29,39,51,.26)","dark":"#1a2e44","dark-ink":"#e4ecf5","dark-mute":"#c2d0df",
               "display":"Newsreader,Georgia,serif","dw":"500","body":"Karla,system-ui,sans-serif","brand-font":"600 21px Newsreader,Georgia,serif","fact-font":"600 30px Newsreader,Georgia,serif","logo-h":"54px","hdr":"rgba(251,249,245,.94)","foot":"#13202f"},
        nav=[("Shop","shop"),("Our story","story"),("Visit","visit")], cta=("Shop now","shop"), body=body,
        footer=dict(about="Handmade pottery from Cashel, Co. Tipperary, since 1962.",
            cols=[("Shop",[flink("Mugs","#shop"),flink("Jugs","#shop"),flink("Bowls","#shop"),flink("Vases","#shop")]),("About",[flink("Our story","#story"),flink("Visit","#visit")]),("Contact",[flink("+353 (0)62 65899","#visit"),flink("sarah@rossapottery.ie","#visit")])],
            credit="Photos from rossapottery.ie."))

# ---------------------------------------------------------------- James O'Connell
J = "https://static.wixstatic.com/media/8b4be4_"
def joc():
    rows = [("Leather belts","Handmade belts, cut and stitched in our workshop","c0c3378bd29d47b1b198d6bed6f2d1d6~mv2.jpg"),("Leather wallets","Wallets and card holders","0e5c42de957343389ccaa741233954b3~mv2.jpg"),("Leather purses","Purses in genuine leather","6af74fc1315a4cb388add0fe6d603a92~mv2.jpg"),
            ("Saddles","Saddlery and equine equipment","de52013b898d42b8ae776bcffa6944ea~mv2.jpg"),("Dog collars","Collars, leads and dog equipment","ed94f6c15527475da5a65f643902384c~mv2.jpg"),("Walking sticks","A wide choice of walking sticks","32ccbb19c7a24f02bbd6e95ea7317d39~mv2.jpg"),
            ("Leather coverings","Leather coverings and craft leather","03f37ba7b64e45e2a4cfdc16cf4204e8~mv2.jpg"),("Brass giftware","Brass gifts and horse brasses","03a2c6cc79f84bc6a49b1fb3cff26a69~mv2.jpg")]
    items = [dict(name=a, price=b, img=J+c) for a, b, c in rows]
    body = f"""
<section class="hero hero-full"><div class="bg">{img(J+'c635c009fe7e4ccb8adcbca8dc7ecdf5~mv2.jpg','Leatherworking tools on the workshop bench',True)}</div>
<div class="wrap"><span class="eyebrow">46 William Street, Limerick</span>
<h1>Leather goods and saddlery, handmade in Limerick.</h1>
<p class="lead">A family-run leather shop for more than 75 years. Most of what we sell is made by hand in our own workshop.</p>
<div class="cta"><a class="btn" href="#shop">Browse the shop</a><a class="btn line" href="#visit">Opening hours</a></div>
<div class="hero-meta"><span><b>Click and collect</b></span><span><b>Nationwide delivery</b></span><span><b>061 410 225</b></span></div></div></section>

<section class="s" id="shop"><div class="wrap">
<div class="head"><div><span class="eyebrow">The shop</span><h2>Genuine leather, made to last.</h2><p class="lead">Belts, wallets and purses to saddles, dog collars and walking sticks.</p></div></div>
{product_grid(items,None,4,"4/3")}
</div></section>

<section class="s alt" id="workshop"><div class="wrap story">
<figure class="rv" style="--story-ar:4/3">{img(J+'2cd71688cd73427a87a00ce0f36bad90~mv2.jpg','Inside the James O\'Connell shop')}</figure>
<div class="rv"><span class="eyebrow">The workshop</span><h2>Saddler and harness maker.</h2>
<p class="lead">An old billhead in the Limerick Museum collection lists James O'Connell, 46 William Street, as saddler and harness maker. The shop is still at the same address.</p>
<div class="trio" style="grid-template-columns:repeat(2,minmax(0,1fr));margin-top:30px">
<div class="tile"><h3>Alterations</h3><p>Leather alterations and repairs.</p></div><div class="tile"><h3>Made to order</h3><p>Customised leather goods on request.</p></div></div></div></div></section>

<section class="s" id="faq"><div class="wrap story" style="align-items:start">
<div class="rv"><span class="eyebrow">Questions</span><h2>Good to know.</h2></div>
<div class="faq rv">
<details open><summary>Do you deliver?</summary><p>Yes, nationwide on all products. You can also click and collect from the shop in Limerick City.</p></details>
<details><summary>Are your leather goods handmade?</summary><p>Some items are made with machinery, but most are handmade using traditional leather techniques.</p></details>
<details><summary>Do you use genuine leather?</summary><p>Yes, all our goods are made with 100% genuine leather.</p></details>
<details><summary>How can I pay?</summary><p>All major debit and credit cards online. Cards and cash in the shop.</p></details></div></div></section>

<section class="s dark" id="visit"><div class="wrap">
<div class="head"><div><span class="eyebrow" style="color:#d8b07a">Visit</span><h2>In the heart of Limerick City.</h2></div></div>
{visit([("Address","<p>James O'Connell<br>46 William Street<br>Limerick City V94 XAOX</p>"),("Opening hours",hours([("Monday to Saturday","10:30 to 17:30"),("Sunday","Closed")])),("Contact",'<p><a href="#visit">061 410 225</a><br><a href="#visit">087 415 9061</a><br><a href="#visit">info@jamesoconnelllimerick.ie</a></p>')])}
</div></section>"""
    return dict(name="James O'Connell", legal="James O'Connell, Limerick", domain="the current James O'Connell website", logo=None, brand_text="James O'Connell",
        fonts=GF+"Playfair+Display:wght@500;600&family=Lato:wght@400;700&display=swap",
        theme={"bg":"#f7f3ec","ink":"#1f1a16","head":"#1f1a16","mute":"#665b50","accent":"#8a5a2b","accent-d":"#6f4720","soft":"#ede5d8","line":"rgba(31,26,22,.12)","line2":"rgba(31,26,22,.28)","dark":"#1f1a16","dark-ink":"#ece4d8","dark-mute":"#cbbfae",
               "display":'"Playfair Display",Georgia,serif',"dw":"500","body":"Lato,system-ui,sans-serif","brand-font":'600 22px "Playfair Display",Georgia,serif',"fact-font":'600 30px "Playfair Display",Georgia,serif',"hdr":"rgba(247,243,236,.94)","foot":"#161210","hero-eyebrow":"#e9c995"},
        nav=[("Shop","shop"),("Workshop","workshop"),("FAQ","faq")], cta=("Visit the shop","visit"), body=body,
        footer=dict(about="Family-run leather goods and saddlery shop at 46 William Street, Limerick, for more than 75 years.",
            cols=[("Shop",[flink("Leather goods","#shop"),flink("Saddlery","#shop"),flink("Dog equipment","#shop")]),("Help",[flink("Delivery","#faq"),flink("Payment","#faq")]),("Contact",[flink("061 410 225","#visit"),flink("info@jamesoconnelllimerick.ie","#visit")])],
            credit="Photos from the current James O'Connell website."))

# ---------------------------------------------------------------- Suffolk Farmhouse Cheeses
S = "https://www.suffolkcheese.co.uk/wp-content/uploads/"
def suffolk():
    body = f"""
<section class="hero hero-split"><div class="wrap">
<div class="rv"><span class="eyebrow">Whitegate Farm, Creeting St Mary · Since 2004</span>
<h1>Hand-made cheese from our own Guernsey herd.</h1>
<p class="lead">Jason and Katharine Salisbury make farmhouse cheese, by traditional methods, from the milk of their pedigree Guernsey and Jersey cows.</p>
<div class="cta"><a class="btn" href="#cheeses">Our cheeses</a><a class="btn line" href="#order">Order a hamper</a></div>
<div class="hero-meta"><span><b>Vending room</b> open 7 am to 9 pm</span><span><b>01449 710458</b></span></div></div>
<figure class="rv" style="--hero-ar:7/5">{img(S+'2019/06/home_photo1.jpg','Jason and Katharine Salisbury with one of their Guernsey cows',True)}</figure></div></section>

<section class="s tight"><div class="wrap">{facts([("80 cows","Pedigree Guernsey and Jersey, each known by name"),("4 cheeses","Made by Katharine with vegetarian rennet"),("Since 2004","Family-run at Whitegate Farm, Suffolk")])}</div></section>

<section class="s alt" id="cheeses"><div class="wrap">
<div class="head"><div><span class="eyebrow">Our cheeses</span><h2>Four cheeses, one herd.</h2><p class="lead">Pasteurised on the farm and made by hand, to recipes tried and tested over many years.</p></div></div>
<div class="grid" style="--gcols:4;--card-ar:3/4">
<article class="card rv"><div class="ph">{img(S+'2019/06/suffolkblue_600x-1.jpg','A wedge of Suffolk Blue')}</div><h3>Suffolk Blue</h3><p class="price">Creamy and lightly blue-veined. The veining is seasonal; the depth of flavour stays.</p></article>
<article class="card rv"><div class="ph">{img(S+'2019/06/Slate-Products35_69e8fb3b-cba2-46bc-8094-1f34435bbd0e_600x.jpg','Suffolk farmhouse cheese on slate')}</div><h3>Suffolk Gold</h3><p class="price">A creamy semi-hard cheese with a rich golden colour. Perfect with oatcakes or an apple.</p></article>
<article class="card rv"><div class="ph">{img(S+'2023/05/image2.jpeg','Suffolk farmhouse cheese on a board')}</div><h3>Suffolk Brie</h3><p class="price">Rich and full-flavoured, a white velvety rind around a golden centre.</p></article>
<article class="card rv"><div class="ph">{img(S+'2023/05/image1-1.jpeg','Wedges of Suffolk farmhouse cheese')}</div><h3>Suffolk Blue-Brie</h3><p class="price">Our Blue and Brie together: a creamy golden base with blue tones.</p></article></div>
</div></section>

<section class="s" id="farm"><div class="wrap story">
<figure class="rv">{img(S+'2023/05/image0-3.jpeg','Guernsey cows grazing at the farm')}</figure>
<div class="rv"><span class="eyebrow">The farm</span><h2>Every cow known by name.</h2>
<p class="lead">A small herd of award-winning pedigree Guernseys and Jerseys, about 50 in milk at a time, calving all year round for a steady supply.</p>
<p class="mute">Most of the milk becomes cheese. The rest is sold through the milk vending room, bottled, or made into cream and butter. We also rear our own Guernsey beef, whey-fed pork and lamb.</p>
{timeline([("2004","Jason and Katharine start Suffolk Farmhouse Cheeses at Whitegate Farm."),("2021","They set up a new dairy on the Isle of Sark to bring fresh milk back to the island."),("2025","They return to Suffolk to concentrate on the family business.")])}
</div></div></section>

<section class="s dark"><div class="wrap">
<div class="head"><div><span class="eyebrow" style="color:#e6b866">From the farm</span><h2>More than cheese.</h2></div></div>
<div class="trio"><div class="tile rv"><h3>Meat boxes</h3><p>Seasonal boxes of Guernsey beef, lamb and pork reared on the farm.</p></div>
<div class="tile rv"><h3>Christmas hampers</h3><p>Cheese and meat hampers to collect from the farm shop, or sent by courier for £15.</p></div>
<div class="tile rv"><h3>Milk vending room</h3><p>Fresh farm milk and local produce, open 7 am to 9 pm.</p></div></div></div></section>

<section class="s" id="order"><div class="wrap formwrap">
<div class="rv"><span class="eyebrow">Order</span><h2>Hampers, meat boxes and cheese.</h2><p class="lead" style="margin-top:16px">Send your order and we confirm collection or delivery. Local deliveries may be possible.</p></div>
{form([("text","Name"),("email","Email"),("select","I'd like","",["Christmas hamper","Beef box","Lamb box","Pork box","Cheese for collection"]),("select","Collection or delivery","",["Collect from the farm","Courier (£15)","Local delivery"]),("textarea","Details")],"Send order")}
</div></section>

<section class="s alt" id="contact"><div class="wrap">
<div class="head"><div><span class="eyebrow">Find us</span><h2>Whitegate Farm.</h2></div></div>
{visit([("Address","<p>Whitegate Farm, Norwich Road<br>Creeting St Mary<br>Suffolk IP6 8PG</p>"),("Phone",'<p><a href="#contact">01449 710458</a><br>Katharine <a href="#contact">07931 512790</a><br>Jason <a href="#contact">07787 584386</a></p>'),("Email",'<p><a href="#contact">enquiries@suffolkcheese.co.uk</a><br><a href="#contact">orders@suffolkcheese.co.uk</a></p>')])}
</div></section>"""
    return dict(name="Suffolk Farmhouse Cheeses", legal="Suffolk Farmhouse Cheeses", domain="suffolkcheese.co.uk", logo=None, brand_text="Suffolk Farmhouse Cheeses",
        fonts=GF+"Libre+Caslon+Display&family=Karla:wght@400;500;600&display=swap",
        theme={"bg":"#fbf8f2","ink":"#262421","head":"#262421","mute":"#625d55","accent":"#a8621b","accent-d":"#8a4f14","soft":"#f2ebdf","line":"rgba(38,36,33,.12)","line2":"rgba(38,36,33,.28)","dark":"#2a2723","dark-ink":"#efe9df","dark-mute":"#cfc6b8",
               "display":'"Libre Caslon Display",Georgia,serif',"dw":"400","body":"Karla,system-ui,sans-serif","brand-font":'400 22px "Libre Caslon Display",Georgia,serif',"fact-font":'400 32px "Libre Caslon Display",Georgia,serif',"hdr":"rgba(251,248,242,.94)","foot":"#1d1b18"},
        nav=[("Cheeses","cheeses"),("The farm","farm"),("Find us","contact")], cta=("Order","order"), body=body,
        footer=dict(about="Farmhouse cheese, meat and milk from our Guernsey and Jersey herd at Whitegate Farm, Suffolk.",
            cols=[("Farm",[flink("Our cheeses","#cheeses"),flink("The herd","#farm"),flink("Hampers and meat","#order")]),("Visit",[flink("Vending room","#contact"),flink("Find us","#contact")]),("Contact",[flink("01449 710458","#contact"),flink("enquiries@suffolkcheese.co.uk","#contact")])],
            credit="Photos from suffolkcheese.co.uk."))

SITES = {"paradis-honey": paradis, "aussie-whip-maker": whip, "walkley-clogs": walkley, "ahinsa-tea": ahinsa, "rossa-pottery": rossa, "james-oconnell": joc, "suffolk-cheese": suffolk}

if __name__ == "__main__":
    import sys, os
    out = "/home/claude/treta-concepts/public"
    for slug in (sys.argv[1:] or SITES):
        os.makedirs(f"{out}/{slug}", exist_ok=True)
        h = page(SITES[slug]())
        open(f"{out}/{slug}/index.html", "w").write(h)
        print(slug, len(h) // 1024, "KB")

import shutil,sys
from playwright.sync_api import sync_playwright
CH=shutil.which("google-chrome")
slug=sys.argv[1]; sel=sys.argv[2]
with sync_playwright() as p:
  b=p.chromium.launch(executable_path=CH,args=["--use-angle=swiftshader","--enable-unsafe-swiftshader"])
  for w,h in [(1440,900),(390,844)]:
    pg=b.new_page(viewport={"width":w,"height":h}); errs=[]
    pg.on("pageerror",lambda e: errs.append(str(e)[:150]))
    pg.goto(f"file:///home/claude/prototypes/{slug}/index.html"); pg.wait_for_timeout(1500)
    sec=pg.evaluate(f"document.querySelector('{sel}').offsetHeight")
    for f in (0,.5,.95):
      pg.evaluate(f"scrollTo(0,{int(40+max(0,sec-h)*f)})"); pg.wait_for_timeout(1500)
      pg.screenshot(path=f"/home/claude/shots/{slug}-hero-{w}-{int(f*100)}.png")
    print(w,errs[:3]); pg.close()
  b.close()
from PIL import Image
for w in (1440,390):
  ims=[Image.open(f"/home/claude/shots/{slug}-hero-{w}-{f}.png") for f in (0,50,95)]
  W=sum(i.width for i in ims)+20;H=max(i.height for i in ims);c=Image.new('RGB',(W,H),'white');x=0
  for i in ims: c.paste(i,(x,0));x+=i.width+10
  if w==1440: c=c.resize((W//2,H//2))
  c.save(f"/home/claude/shots/{slug}-hero-{w}.png")

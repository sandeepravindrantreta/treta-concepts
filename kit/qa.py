"""QA for prototype pages: errors, overflow, anchors, tap targets, interactions, screenshots."""
import sys, json
from playwright.sync_api import sync_playwright

names = sys.argv[1:] or ["burnt-ridge", "pyi", "woodcraft"]
WIDTHS = [360, 390, 768, 1024, 1440]

CHECK_JS = r"""
() => {
  const out = {};
  const W = document.documentElement.clientWidth;
  out.scrollWidth = document.documentElement.scrollWidth;
  out.viewport = W;
  // anchors
  out.badAnchors = [...document.querySelectorAll('a[href^="#"]')]
    .map(a => a.getAttribute('href')).filter(h => h.length > 1 && !document.getElementById(h.slice(1)));
  // elements sticking out sideways
  out.wide = [];
  for (const el of document.querySelectorAll('body *')) {
    const r = el.getBoundingClientRect();
    if (r.width && (r.right > W + 1 || r.left < -1)) {
      const cs = getComputedStyle(el);
      if (cs.position === 'fixed') continue;
      if (el.closest('.ticker') || el.closest('svg') || el.closest('.marquee') || el.closest('.mesh') || el.closest('.glow')) continue;
      out.wide.push(el.tagName + '.' + (el.className.baseVal ?? el.className) + ' ' + Math.round(r.left) + '..' + Math.round(r.right));
      if (out.wide.length > 8) break;
    }
  }
  // tap targets
  out.smallTargets = [...document.querySelectorAll('a.btn,button,input:not([type=radio]):not([type=checkbox]),.links a,.chips button')]
    .filter(e => { const r = e.getBoundingClientRect(); const cs = getComputedStyle(e);
      return r.width > 0 && cs.display !== 'none' && cs.visibility !== 'hidden' && r.height < 40; })
    .map(e => (e.textContent || e.placeholder || e.tagName).trim().slice(0, 30));
  // tiny text
  out.tinyText = [...document.querySelectorAll('body *')].filter(e => {
    if (!e.childNodes.length || ![...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim())) return false;
    if (e.closest('svg')) return false;
    const fs = parseFloat(getComputedStyle(e).fontSize); return fs < 12.5;
  }).map(e => e.textContent.trim().slice(0, 25)).slice(0, 6);
  // prototype banner present
  const ids=[...document.querySelectorAll('[id]')].map(e=>e.id); out.dupIds=ids.filter((x,i)=>ids.indexOf(x)!==i);
  out.banner = !!document.querySelector('.proto') && document.querySelector('.proto').textContent.includes('Prototype');
  out.noindex = !!document.querySelector('meta[name=robots][content*=noindex]');
  return out;
}
"""

problems = 0
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
    for name in names:
        url = f"file:///home/claude/treta-concepts/public/{name}/index.html"
        print(f"\n=== {name} ===")
        for scheme in ["light", "dark"]:
            for w in WIDTHS if scheme == "light" else [390, 1280]:
                ctx = b.new_context(viewport={"width": w, "height": 900}, color_scheme=scheme)
                pg = ctx.new_page()
                errs = []
                pg.on("pageerror", lambda e: errs.append("PAGEERROR " + str(e)))
                pg.on("console", lambda m: m.type == "error" and "fonts" not in m.text and "ERR_" not in m.text and errs.append("CONSOLE " + m.text))
                pg.route("**/fonts.*/**", lambda r: r.abort())
                pg.goto(url)
                pg.wait_for_timeout(400)
                # scroll through to trigger reveals / parallax
                h = pg.evaluate("document.body.scrollHeight")
                for y in range(0, h, 500):
                    pg.evaluate(f"scrollTo(0,{y})"); pg.wait_for_timeout(40)
                pg.evaluate("scrollTo(0,0)"); pg.wait_for_timeout(2700)
                res = pg.evaluate(CHECK_JS)
                issues = []
                if res["scrollWidth"] > res["viewport"]: issues.append(f"page wider than screen: {res['scrollWidth']}>{res['viewport']}")
                if res["badAnchors"]: issues.append(f"bad anchors {res['badAnchors']}")
                if res["wide"]: issues.append(f"sticking out {res['wide'][:4]}")
                if res["smallTargets"]: issues.append(f"small tap targets {res['smallTargets'][:5]}")
                if res["tinyText"]: issues.append(f"tiny text {res['tinyText']}")
                if res["dupIds"]: issues.append(f"duplicate ids {res['dupIds']}")
                if not res["banner"]: issues.append("NO PROTOTYPE BANNER")
                if not res["noindex"]: issues.append("NO NOINDEX")
                if errs: issues.append(f"errors {errs[:3]}")
                tag = f"{scheme}-{w}"
                print(f"{tag:>11}: " + ("OK" if not issues else " | ".join(issues)))
                problems += len(issues)
                if w in (390, 1280, 1440) :
                    pg.screenshot(path=f"/home/claude/shots/{name}-{tag}.png", full_page=True)
                pg.close(); ctx.close()
        # interaction tests at phone width
        ctx = b.new_context(viewport={"width": 390, "height": 844})
        pg = ctx.new_page(); errs = []
        pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.route("**/fonts.*/**", lambda r: r.abort())
        pg.goto(url); pg.wait_for_timeout(300)
        report = pg.evaluate(r"""
        async () => {
          const r = {}; const sleep = ms => new Promise(s => setTimeout(s, ms));
          const menu = document.querySelector('#menu');
          if (menu) { menu.click(); await sleep(50); r.menuOpens = getComputedStyle(document.querySelector('#links')).display !== 'none';
                      document.querySelector('#links a').click(); await sleep(50);
                      r.menuCloses = getComputedStyle(document.querySelector('#links')).display === 'none'; }
          const grid = document.querySelector('[data-grid]');
          if (grid) {
            r.gridStart = grid.children.length;
            const chips = [...document.querySelectorAll('#chips button')];
            r.chipCounts = [];
            for (const c of chips) { c.click(); await sleep(20); r.chipCounts.push(grid.querySelectorAll('.card:not([hidden])').length); }
            if (chips.length) { chips[0].click(); await sleep(20); }
            const q = document.querySelector('#q');
            if (q) { q.value = 'zzzz'; q.dispatchEvent(new Event('input')); await sleep(20);
              r.emptyShows = getComputedStyle(document.querySelector('#empty')).display !== 'none' && grid.children.length === 0;
              q.value = ''; q.dispatchEvent(new Event('input')); await sleep(20); r.gridBack = grid.children.length; }
          }
          const tg = [...document.querySelectorAll('[data-toggle] button')];
          if (tg.length) { const seen = new Set(); for (const b of tg) { b.click(); await sleep(20); seen.add(document.querySelector('[data-toggle-target]').textContent.slice(0, 40)); } r.toggleStates = seen.size + '/' + tg.length; }
          const form = document.querySelector('form');
          if (form) { const btn = form.querySelector('[type=submit]'); btn && btn.click(); await sleep(50); r.formStaysOnPage = location.href.startsWith('file:'); r.formMsg = (document.querySelector('[data-form-msg]')||{}).textContent || ''; }
          return r;
        }""")
        print("interactions:", json.dumps(report), "errors:", errs)
        pg.close(); ctx.close()
    b.close()
print("\nTOTAL ISSUES:", problems)

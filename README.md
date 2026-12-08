# dhruvasandeep-sites

- `public/` is what Cloudflare Pages serves at dhruvasandeep.com.
  - `public/_redirects`: the root redirects to tretaworld.com.
  - `public/<slug>/index.html`: one prototype per company, served at concepts.tretaworld.com.
- `kit/`: the build kit (not served). `gen/base.py` + `gen/b2common.py` are the shared page system; each company has its own generator; `qa.py` and `shots2.py` are the Playwright checks.

New prototype: add `public/<slug>/index.html`, commit, push. Cloudflare deploys in about a minute.

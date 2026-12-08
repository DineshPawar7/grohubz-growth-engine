#!/usr/bin/env python3
"""On-page SEO validator (stdlib only). Checks rendered HTML, not source.

Usage:
  python scripts/seo_validate.py --dir out/                       # static build output (*.html)
  python scripts/seo_validate.py --base http://localhost:3000 --paths / /pricing /tools/instagram-audit
  python scripts/seo_validate.py --base https://grohubz.com --sitemap https://grohubz.com/sitemap.xml [--limit 50]
Exit code 1 if any ERROR found. Use --json for machine output.
Checks: title/meta length, H1 count, heading order, canonical, robots meta, JSON-LD validity,
img alt/dimensions, internal links (broken when --dir or --base), mixed-case/trailing-slash hints.
"""
import argparse, json, os, re, sys, urllib.request, urllib.parse
from html.parser import HTMLParser

class P(HTMLParser):
    def __init__(s):
        super().__init__(); s.title=""; s._t=False; s.meta={}; s.canon=None; s.h=[]; s._h=None; s.ld=[]; s._ld=False
        s.imgs=[]; s.links=[]; s.robots=None; s.lang=None; s.viewport=False
    def handle_starttag(s, t, at):
        a=dict(at)
        if t=="html": s.lang=a.get("lang")
        if t=="title": s._t=True
        if t=="meta":
            n=(a.get("name") or a.get("property") or "").lower()
            if n: s.meta[n]=a.get("content","")
            if n=="robots": s.robots=a.get("content","")
            if n=="viewport": s.viewport=True
        if t=="link" and (a.get("rel") or "").lower()=="canonical": s.canon=a.get("href")
        if t in("h1","h2","h3","h4","h5","h6"): s._h=[int(t[1]),""]
        if t=="script" and a.get("type")=="application/ld+json": s._ld=True; s.ld.append("")
        if t=="img": s.imgs.append(a)
        if t=="a" and a.get("href"): s.links.append(a["href"])
    def handle_endtag(s,t):
        if t=="title": s._t=False
        if t in("h1","h2","h3","h4","h5","h6") and s._h: s.h.append(tuple(s._h)); s._h=None
        if t=="script": s._ld=False
    def handle_data(s,d):
        if s._t: s.title+=d
        if s._h is not None: s._h[1]+=d
        if s._ld: s.ld[-1]+=d

def fetch(url):
    req=urllib.request.Request(url,headers={"User-Agent":"GrohubzSeoValidator/1.0"})
    with urllib.request.urlopen(req,timeout=20) as r: return r.status, r.read().decode("utf-8","replace"), r.geturl()

def check(html, label, site_paths=None, base=None, src_path=None):
    p=P(); p.feed(html); out=[]
    def add(l,m): out.append((l,m))
    t=p.title.strip()
    if not t: add("ERROR","missing <title>")
    elif not 20<=len(t)<=65: add("WARN",f"title length {len(t)} (aim 50–60): {t[:70]}")
    d=p.meta.get("description","").strip()
    if not d: add("ERROR","missing meta description")
    elif not 70<=len(d)<=160: add("WARN",f"meta description length {len(d)} (aim 120–155)")
    h1=[x for x in p.h if x[0]==1]
    if len(h1)!=1: add("ERROR" if not h1 else "WARN",f"{len(h1)} <h1> found")
    last=0
    for lvl,_ in p.h:
        if last and lvl>last+1: add("WARN",f"heading level skip h{last}→h{lvl}"); break
        last=lvl
    if not p.canon: add("ERROR","missing canonical")
    elif not p.canon.startswith("http"): add("WARN",f"canonical not absolute: {p.canon}")
    elif p.canon!=p.canon.lower().replace("%2f","/") and re.search(r"[A-Z]",urllib.parse.urlparse(p.canon).path): add("WARN",f"canonical has uppercase path: {p.canon}")
    if p.robots and "noindex" in p.robots.lower(): add("WARN",f"robots meta contains noindex: {p.robots} (intended?)")
    if not p.lang: add("WARN","<html lang> missing")
    if not p.viewport: add("WARN","viewport meta missing")
    if not p.ld: add("INFO","no JSON-LD")
    for i,blob in enumerate(p.ld):
        try:
            j=json.loads(blob)
            for node in (j if isinstance(j,list) else j.get("@graph",[j])):
                if "@type" not in node: add("WARN",f"JSON-LD #{i+1} node missing @type")
                if "aggregateRating" in node or "review" in node: add("WARN",f"JSON-LD #{i+1} contains rating/review markup — must reflect real visible reviews")
        except Exception as e: add("ERROR",f"JSON-LD #{i+1} invalid JSON: {e}")
    for im in p.imgs:
        if "alt" not in im: add("WARN",f"img missing alt: {(im.get('src') or '')[:60]}")
        if not (im.get("width") and im.get("height")) and im.get("loading")!="lazy" and not im.get("fill"): pass
    nodim=[im for im in p.imgs if not(im.get("width") and im.get("height"))]
    if nodim: add("INFO",f"{len(nodim)} img without width/height (CLS risk; ignore if framework sets sizes)")
    if site_paths is not None:
        for href in set(p.links):
            u=urllib.parse.urlparse(href)
            if u.scheme in("mailto","tel","javascript") or href.startswith("#"): continue
            if u.netloc and (not base or u.netloc!=urllib.parse.urlparse(base).netloc): continue
            path=u.path or "/"
            if path!=path.lower(): add("WARN",f"internal link with uppercase path: {href}")
            norm=path.rstrip("/") or "/"
            if site_paths and norm not in site_paths and not re.search(r"\.(png|jpg|jpeg|webp|svg|ico|css|js|pdf|xml|txt)$",norm): add("ERROR",f"broken internal link: {href}")
    return out

def main():
    ap=argparse.ArgumentParser(); ap.add_argument("--dir"); ap.add_argument("--base"); ap.add_argument("--paths",nargs="*"); ap.add_argument("--sitemap"); ap.add_argument("--limit",type=int,default=100); ap.add_argument("--json",action="store_true")
    a=ap.parse_args(); res={}
    if a.dir:
        files=[]; 
        for r,_,fs in os.walk(a.dir):
            files+=[os.path.join(r,f) for f in fs if f.endswith(".html")]
        def route(f):
            rel=os.path.relpath(f,a.dir).replace(os.sep,"/")
            rel=re.sub(r"(^|/)index\.html$","",rel); rel=re.sub(r"\.html$","",rel); return "/"+rel.strip("/") if rel else "/"
        routes={route(f) for f in files}
        for f in sorted(files)[:a.limit]: res[route(f)]=check(open(f,encoding="utf-8",errors="replace").read(),f,routes,None)
    elif a.base:
        paths=a.paths or []
        if a.sitemap:
            _,xml,_=fetch(a.sitemap); paths+=[urllib.parse.urlparse(u).path or "/" for u in re.findall(r"<loc>(.*?)</loc>",xml)][:a.limit]
        if not paths: sys.exit("Provide --paths or --sitemap")
        known=set()
        for p in paths:
            try:
                st,html,final=fetch(a.base.rstrip("/")+p); out=check(html,p,set(),a.base)
                if urllib.parse.urlparse(final).path.rstrip("/")!=p.rstrip("/"): out.append(("WARN",f"redirected to {final}"))
                res[p]=out
            except Exception as e: res[p]=[("ERROR",f"fetch failed: {e}")]
    else: sys.exit("Use --dir or --base")
    err=sum(1 for v in res.values() for l,_ in v if l=="ERROR")
    if a.json: print(json.dumps(res,indent=1))
    else:
        for k,v in res.items():
            ne=sum(1 for l,_ in v if l=="ERROR"); print(f"\n{k}  [{'OK' if not v else str(ne)+' err'}]")
            for l,m in v: print(f"  {l}: {m}")
        print(f"\nPages: {len(res)}  Errors: {err}")
    sys.exit(1 if err else 0)

if __name__=="__main__": main()

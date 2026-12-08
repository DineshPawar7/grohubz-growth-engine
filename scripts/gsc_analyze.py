#!/usr/bin/env python3
"""Analyze Google Search Console CSV exports for Grohubz (stdlib only).

Usage:
  python scripts/gsc_analyze.py <exports_dir> [--out report.md] [--prev <older_exports_dir>] [--site https://grohubz.com]

Expected files (any missing is skipped and reported): Chart.csv, Queries.csv, Pages.csv,
Countries.csv, Devices.csv, Search_appearance.csv, Critical_issues.csv, Non-critical_issues.csv, Chart_1.csv
"""
import argparse, csv, os, re, sys
from collections import defaultdict
from datetime import datetime

CLASSES = [  # order matters: first match wins
    ("Junk", re.compile(r"(-site:|-filetype:|\\n|question:|about me:)|^.{160,}$", re.I | re.S)),
    ("Brand", re.compile(r"\bgrohubz\b|\bgroh?ubz\b", re.I)),
    ("Competitor/alternative", re.compile(r"manychat|alternative|competitor|\bvs\b|versus|linkdm|linktree|mobilemonkey|instachamp|socialpilot|superprofile|creator ?flow|upleap|instazood|vista social|gohighlevel|hublaagram", re.I)),
    ("Core product", re.compile(r"(auto ?dm|dm automation|automat\w* (instagram|dm|message|comment|reply)|instagram automation|auto[- ]?repl|chatbot|dm bot|instagram bot|comment[- ]to[- ]dm|comment automation|lead gen|dm marketing|marketing automation|auto respond|autodm)", re.I)),
    ("Educational", re.compile(r"^(how|can|why|what|is|does|should)\b|\bhow to\b|guide|tutorial|safe|ban\b|banned", re.I)),
    ("Free tool", re.compile(r"audit|calculator|analy[sz]|checker|health check|free instagram tools|instagram tools|score|ratio|emv|reel analy", re.I)),
]
BRAND_CONFUSION = re.compile(r"grow ?followers|follower grow|grow follower|livegrow|growup|growinghub|grow followers\.com", re.I)
COMM_CLASSES = {"Competitor/alternative", "Core product"}

def pnum(s):
    s = (s or "").strip().replace("%", "").replace(",", "")
    try: return float(s)
    except ValueError: return 0.0

def read(path):
    if not os.path.exists(path): return None
    with open(path, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))

def classify(q):
    for name, rx in CLASSES:
        if rx.search(q): return name
    return "Other"

def rows_std(rows):
    out = []
    for r in rows or []:
        keys = list(r.keys()); k0 = keys[0]
        out.append(dict(key=r[k0], clicks=pnum(r.get("Clicks")), imps=pnum(r.get("Impressions")),
                        ctr=pnum(r.get("CTR")), pos=pnum(r.get("Position"))))
    return out

def table(headers, rows):
    s = "| " + " | ".join(headers) + " |\n|" + "---|" * len(headers) + "\n"
    for r in rows: s += "| " + " | ".join(str(x).replace("|", "/").replace("\n", " ")[:110] for x in r) + " |\n"
    return s + "\n"

def trend(chart):
    by = defaultdict(lambda: dict(c=0, i=0, pw=0.0, d=0))
    for r in chart:
        m = r["Date"][:7]; i = pnum(r["Impressions"])
        by[m]["c"] += pnum(r["Clicks"]); by[m]["i"] += i; by[m]["pw"] += pnum(r["Position"]) * i; by[m]["d"] += 1
    return {m: (v["c"], v["i"], (v["pw"] / v["i"] if v["i"] else 0), v["d"]) for m, v in sorted(by.items())}

def load_dir(d):
    f = lambda n: read(os.path.join(d, n))
    return dict(chart=f("Chart.csv"), q=rows_std(f("Queries.csv")), p=rows_std(f("Pages.csv")),
                c=rows_std(f("Countries.csv")), dev=rows_std(f("Devices.csv")), sa=rows_std(f("Search_appearance.csv")),
                crit=f("Critical_issues.csv"), noncrit=f("Non-critical_issues.csv"), idx=f("Chart_1.csv"),
                missing=[n for n in ["Chart.csv","Queries.csv","Pages.csv","Countries.csv","Devices.csv","Search_appearance.csv","Critical_issues.csv","Chart_1.csv"] if not os.path.exists(os.path.join(d, n))])

def page_group(path):
    if path in ("", "/"): return "Home"
    if path.startswith("/tools"): return "Free tools"
    if path.startswith("/blog"): return "Blog"
    if re.search(r"vs|alternative|compar", path, re.I): return "Comparison (non-blog)"
    if re.search(r"pricing|features|transparency|founders|help|terms|privacy|affiliate", path): return "Trust/Info"
    return "Product/use-case/other"

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("dir"); ap.add_argument("--out"); ap.add_argument("--prev"); ap.add_argument("--site", default="https://grohubz.com")
    a = ap.parse_args()
    D = load_dir(a.dir); L = []
    w = L.append
    w(f"# GSC Analysis (auto-generated) — {datetime.now():%Y-%m-%d}\n")
    w(f"Source: `{a.dir}`. Missing files: {', '.join(D['missing']) or 'none'}.\n")
    # Totals
    if D["chart"]:
        ch = D["chart"]; clicks = sum(pnum(r["Clicks"]) for r in ch); imps = sum(pnum(r["Impressions"]) for r in ch)
        pos = sum(pnum(r["Position"]) * pnum(r["Impressions"]) for r in ch) / imps if imps else 0
        w(f"## Totals ({ch[0]['Date']} → {ch[-1]['Date']}, {len(ch)} days)\n")
        w(f"- Clicks **{clicks:.0f}**, impressions **{imps:.0f}**, CTR **{(clicks/imps*100 if imps else 0):.2f}%**, impression-weighted avg position **{pos:.1f}**\n")
        w("### Trend by month (partial months flagged by day count)\n")
        w(table(["Month","Days","Clicks","Impressions","CTR %","Wtd pos"], [[m,d,f"{c:.0f}",f"{i:.0f}",f"{(c/i*100 if i else 0):.2f}",f"{p:.1f}"] for m,(c,i,p,d) in trend(ch).items()]))
        last14 = ch[-14:]; prev14 = ch[-28:-14]
        if len(prev14) == 14:
            lc, li = sum(pnum(r["Clicks"]) for r in last14), sum(pnum(r["Impressions"]) for r in last14)
            pc, pi = sum(pnum(r["Clicks"]) for r in prev14), sum(pnum(r["Impressions"]) for r in prev14)
            w(f"- Last 14d vs prior 14d: clicks {lc:.0f} vs {pc:.0f}; impressions {li:.0f} vs {pi:.0f}\n")
    # Query classes
    Q = D["q"]
    if Q:
        agg = defaultdict(lambda: [0, 0, 0]); 
        for r in Q:
            k = classify(r["key"]); agg[k][0] += 1; agg[k][1] += r["clicks"]; agg[k][2] += r["imps"]
        ti = sum(v[2] for v in agg.values()) or 1; tc = sum(v[1] for v in agg.values()) or 1
        w("## Query intent classes (heuristic regex — review manually)\n")
        w(table(["Class","Queries","Clicks","% clicks","Impressions","% impr"], [[k,v[0],f"{v[1]:.0f}",f"{v[1]/tc*100:.0f}",f"{v[2]:.0f}",f"{v[2]/ti*100:.1f}"] for k,v in sorted(agg.items(), key=lambda x:-x[1][2])]))
        comm = sum(v[2] for k,v in agg.items() if k in COMM_CLASSES)
        w(f"**Commercial-intent impression share (core product + alternatives): {comm/ti*100:.1f}%** ← headline KPI for the identity problem.\n")
        bc = [r for r in Q if BRAND_CONFUSION.search(r["key"])]
        w(f"Possible brand-confusion queries (users seeking other follower-growth sites): {len(bc)} queries, {sum(r['clicks'] for r in bc):.0f} clicks, {sum(r['imps'] for r in bc):.0f} impressions.\n")
        w("## Top queries by impressions\n")
        w(table(["Query","Class","Clicks","Impr","CTR %","Pos"], [[r["key"][:80],classify(r["key"]),f"{r['clicks']:.0f}",f"{r['imps']:.0f}",f"{r['ctr']:.1f}",f"{r['pos']:.1f}"] for r in sorted(Q,key=lambda r:-r["imps"])[:20]]))
        w("## High impressions, low CTR (impr ≥ 40, CTR < 1%, pos ≤ 20) — check snippet/intent/SERP features\n")
        hl = [r for r in Q if r["imps"]>=40 and r["ctr"]<1 and r["pos"]<=20 and classify(r["key"])!="Junk"]
        w(table(["Query","Class","Impr","Pos"], [[r["key"][:80],classify(r["key"]),f"{r['imps']:.0f}",f"{r['pos']:.1f}"] for r in sorted(hl,key=lambda r:-r["imps"])[:25]]))
        w("## Commercial / product-adjacent queries at positions 5–20 (near-term wins)\n")
        pw = [r for r in Q if 5<=r["pos"]<=20 and classify(r["key"]) in COMM_CLASSES|{"Educational"} and r["imps"]>=5]
        w(table(["Query","Class","Impr","Pos","Clicks"], [[r["key"][:80],classify(r["key"]),f"{r['imps']:.0f}",f"{r['pos']:.1f}",f"{r['clicks']:.0f}"] for r in sorted(pw,key=lambda r:-r["imps"])[:30]]))
        w("## Commercial queries ranking > position 20 (weak coverage)\n")
        wk = [r for r in Q if r["pos"]>20 and classify(r["key"]) in COMM_CLASSES and r["imps"]>=5]
        w(table(["Query","Impr","Pos"], [[r["key"][:80],f"{r['imps']:.0f}",f"{r['pos']:.1f}"] for r in sorted(wk,key=lambda r:-r["imps"])[:20]]))
    # Pages
    P = D["p"]
    if P:
        for r in P: r["path"] = r["key"].replace(a.site, "") or "/"
        g = defaultdict(lambda: [0,0,0])
        for r in P: x = g[page_group(r["path"])]; x[0]+=1; x[1]+=r["clicks"]; x[2]+=r["imps"]
        w("## Pages by group\n"); w(table(["Group","Pages","Clicks","Impressions"], [[k,v[0],f"{v[1]:.0f}",f"{v[2]:.0f}"] for k,v in sorted(g.items(), key=lambda x:-x[1][2])]))
        w("## Top pages\n"); w(table(["Path","Clicks","Impr","CTR %","Pos"], [[r["path"][:90],f"{r['clicks']:.0f}",f"{r['imps']:.0f}",f"{r['ctr']:.1f}",f"{r['pos']:.1f}"] for r in sorted(P,key=lambda r:-r["imps"])[:20]]))
        w("## URL anomalies\n")
        an = [r["path"] for r in P if r["path"]!=r["path"].lower() or re.search(r"[?#]|//|\s",r["path"])]
        w("- Mixed-case / odd URLs: " + (", ".join(f"`{x}`" for x in an) or "none") + "\n")
        w("## Cannibalization hints (page-name clusters; confirm with page×query data)\n")
        clusters = {
            "ManyChat/competitor comparisons": r"manychat|-vs-|^/grohubz-vs|vs-groHubz|comparison",
            "Best/top/cheap tool lists": r"top-\d+|best-|cheapest|affordable|low-budget|top-indian|top-10|top-50",
            "How to automate DMs / auto-reply": r"how-to-(automate|send|auto)|auto-repl|automatic-messages",
            "Core DM automation landing pages": r"^/instagram-(dm-automation|auto-dm|dm-bot|auto-reply-tool|marketing-automation)|^/social-media-automation",
            "Ban/safety": r"ban|safe",
        }
        for name, rx in clusters.items():
            m = [r for r in P if re.search(rx, r["path"], re.I)]
            if len(m) > 1:
                w(f"### {name} — {len(m)} URLs, {sum(r['imps'] for r in m):.0f} impressions, {sum(r['clicks'] for r in m):.0f} clicks\n")
                w(table(["Path","Impr","Pos"], [[r["path"][:100],f"{r['imps']:.0f}",f"{r['pos']:.1f}"] for r in sorted(m,key=lambda r:-r["imps"])]))
        w("## Pages with impressions ≥100 but 0 clicks\n")
        w(table(["Path","Impr","Pos"], [[r["path"][:100],f"{r['imps']:.0f}",f"{r['pos']:.1f}"] for r in sorted([r for r in P if r["clicks"]==0 and r["imps"]>=100],key=lambda r:-r["imps"])[:20]]))
        w("## Free-tool pages (candidate contextual journeys)\n")
        w(table(["Path","Clicks","Impr","Pos"], [[r["path"],f"{r['clicks']:.0f}",f"{r['imps']:.0f}",f"{r['pos']:.1f}"] for r in P if r["path"].startswith("/tools")]))
    # Countries/devices
    if D["c"]:
        w("## Countries (top 8 by impressions)\n"); w(table(["Country","Clicks","Impr","CTR %","Pos"], [[r["key"],f"{r['clicks']:.0f}",f"{r['imps']:.0f}",f"{r['ctr']:.2f}",f"{r['pos']:.1f}"] for r in sorted(D['c'],key=lambda r:-r['imps'])[:8]]))
    if D["dev"]:
        w("## Devices\n"); w(table(["Device","Clicks","Impr","CTR %","Pos"], [[r["key"],f"{r['clicks']:.0f}",f"{r['imps']:.0f}",f"{r['ctr']:.2f}",f"{r['pos']:.1f}"] for r in D['dev']]))
    if D["sa"]:
        w("## Search appearance\n"); w(table(["Type","Clicks","Impr"], [[r["key"],f"{r['clicks']:.0f}",f"{r['imps']:.0f}"] for r in D['sa']]))
    # Indexing
    if D["crit"]:
        w("## Indexing issues (counts only — export page-level lists from GSC to map to URLs)\n")
        w(table(["Reason","Source","Validation","Pages"], [[r["Reason"],r["Source"],r["Validation"],r["Pages"]] for r in D["crit"]]))
    if D["idx"]:
        v = [r for r in D["idx"] if r.get("Indexed")]
        if v: w(f"- Indexed pages: {v[0]['Indexed']} → {v[-1]['Indexed']}; not indexed: {v[0]['Not indexed']} → {v[-1]['Not indexed']} ({v[0]['Date']} → {v[-1]['Date']})\n")
    # Previous snapshot compare
    if a.prev:
        Pp = load_dir(a.prev); w("## Comparison with previous snapshot\n")
        if Pp["p"] and P:
            old = {r["key"]: r for r in Pp["p"]}; rows=[]
            for r in P:
                o = old.get(r["key"])
                if o: rows.append((r["clicks"]-o["clicks"], r["imps"]-o["imps"], r["path"], o["pos"], r["pos"]))
            w("### Biggest impression losses\n"); w(table(["Path","ΔImpr","ΔClicks","Pos old→new"], [[x[2][:90],f"{x[1]:+.0f}",f"{x[0]:+.0f}",f"{x[3]:.1f}→{x[4]:.1f}"] for x in sorted(rows,key=lambda x:x[1])[:15]]))
            w("### Biggest impression gains\n"); w(table(["Path","ΔImpr","ΔClicks","Pos old→new"], [[x[2][:90],f"{x[1]:+.0f}",f"{x[0]:+.0f}",f"{x[3]:.1f}→{x[4]:.1f}"] for x in sorted(rows,key=lambda x:-x[1])[:15]]))
        else: w("Previous snapshot lacked Pages.csv.\n")
    w("## Limits\n- Standard exports lack page×query mapping, conversions, and page-level indexing lists; cannibalization and indexing-to-URL conclusions are hypotheses until those are provided.\n- Query-class regex is heuristic; review the 'Other' bucket.\n")
    txt = "\n".join(L)
    if a.out:
        os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
        if os.path.exists(a.out): sys.exit(f"Refusing to overwrite existing report: {a.out}")
        open(a.out, "w", encoding="utf-8").write(txt); print(f"Wrote {a.out}")
    else: print(txt)

if __name__ == "__main__": main()

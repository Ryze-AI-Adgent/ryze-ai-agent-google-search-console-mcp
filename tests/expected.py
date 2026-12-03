"""Reference calculations for the five skills on examples/data/ (standard-library Python 3.8+).

Each block follows the method of one SKILL.md. Use it to check a run: the skill's numbers should equal these.
Run from the repository root: python tests/expected.py
"""
import csv
import datetime as dt
import os
import statistics as st
from collections import defaultdict

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "examples", "data")
SITE = "https://www.linenhouse.example"
BRAND = ("linenhouse",)
P2 = dt.date(2026, 10, 26)
BANDS = [(1.0, 3.0), (3.1, 6.0), (6.1, 10.0), (10.1, 15.0)]


def rd(name):
    with open(os.path.join(D, name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def path(u):
    return u.replace(SITE, "") or "/"


def p1(x):
    return f"{x * 100:.1f}%"


def branded(q):
    return any(b in q.lower() for b in BRAND)


def band(p):
    for lo, hi in BANDS:
        if lo <= round(p, 1) <= hi:
            return (lo, hi)
    return None


dates = rd("performance-dates-8w.csv")
for r in dates:
    r["d"] = dt.date.fromisoformat(r["Date"])
    r["c"] = int(r["Clicks"]); r["i"] = int(r["Impressions"])
dates.sort(key=lambda r: r["d"])
Q = rd("queries-28d-vs-prev.csv")
P = rd("pages-28d-vs-prev.csv")
QP = rd("query-page-28d.csv")
RS = rd("pages-indexing-reasons.csv")
NI = rd("not-indexed-urls.csv")
SM = rd("sitemaps.csv")
SU = rd("sitemap-urls.csv")
K = {"c2": "Last 28 days Clicks", "c1": "Previous 28 days Clicks", "i2": "Last 28 days Impressions",
     "i1": "Previous 28 days Impressions", "r2": "Last 28 days CTR", "r1": "Previous 28 days CTR",
     "p2": "Last 28 days Position", "p1": "Previous 28 days Position"}
for rows in (Q, P):
    for r in rows:
        for k, v in K.items():
            if k[0] == "r":
                clicks = int(r[K["c" + k[1]]])
                impressions = int(r[K["i" + k[1]]])
                r[k] = clicks / impressions if impressions else 0
            else:
                r[k] = float(r[v]) if k[0] == "p" else int(r[v])
for r in QP:
    r["c"] = int(r["Clicks"]); r["i"] = int(r["Impressions"]); r["p"] = float(r["Position"]); r["path"] = path(r["Page"])

print("=" * 70)
print("gsc-traffic-drop")
c1 = sum(r["c"] for r in dates if r["d"] < P2); c2 = sum(r["c"] for r in dates if r["d"] >= P2)
i1 = sum(r["i"] for r in dates if r["d"] < P2); i2 = sum(r["i"] for r in dates if r["d"] >= P2)
print(f"clicks {c1} -> {c2} ({p1(c2 / c1 - 1)}); impressions {i1} -> {i2} ({p1(i2 / i1 - 1)}); "
      f"CTR {p1(c1 / i1)} -> {p1(c2 / i2)}")
imp_eff = (i2 - i1) * (c1 / i1); ctr_eff = i2 * (c2 / i2 - c1 / i1)
print(f"split of the click change {c2 - c1}: from impressions {imp_eff:.0f}, from CTR {ctr_eff:.0f}")
# change date: first day that, with >= 6 of the next 7, sits at or below 85% of the same-weekday mean of the previous 28 days
byd = {r["d"]: r["c"] for r in dates}
days = [r["d"] for r in dates]


def base(d):
    prev = [byd[d - dt.timedelta(days=7 * k)] for k in range(1, 5) if d - dt.timedelta(days=7 * k) in byd]
    return st.mean(prev) if len(prev) == 4 else None


change = None
for d in days:
    b = base(d)
    if b is None or byd[d] > 0.85 * b:
        continue
    nxt = [x for x in (d + dt.timedelta(days=j) for j in range(1, 8)) if x in byd]
    ok = sum(1 for x in nxt if base(x) and byd[x] <= 0.85 * base(x))
    if len(nxt) == 7 and ok >= 6:
        change = d
        break
since = [d for d in days if d >= change]
# baseline = same-weekday mean of the 4 weeks before the change date (fixed, not rolling)
fixed = {}
for d in since:
    wd = [byd[x] for x in days if x < change and x >= change - dt.timedelta(days=28) and x.weekday() == d.weekday()]
    fixed[d] = st.mean(wd)
avg_since = st.mean(byd[d] for d in since); avg_base = st.mean(fixed[d] for d in since)
print(f"change date {change}; since then {avg_since:.1f} clicks/day vs same-weekday baseline {avg_base:.1f} "
      f"({p1(avg_since / avg_base - 1)}), {len(since)} days; lost clicks per week about {(avg_base - avg_since) * 7:.0f}")
wk = defaultdict(int)
for r in dates:
    wk[r["d"] - dt.timedelta(days=r["d"].weekday())] += r["c"]
print("weekly clicks:", ", ".join(f"{k:%d %b} {v}" for k, v in sorted(wk.items())))
los = [r for r in Q if r["c2"] < r["c1"]]
tot_loss = sum(r["c1"] - r["c2"] for r in los)
print(f"queries losing clicks: {len(los)}, total query loss {tot_loss}")
for r in sorted(los, key=lambda r: r["c2"] - r["c1"])[:8]:
    dp = r["p2"] - r["p1"]; ir = r["i2"] / r["i1"] if r["i1"] else 0
    if r["i2"] == 0:
        kind = "dropped out of results"
    elif dp >= 1.0:
        kind = "lost rankings"
    elif abs(dp) <= 0.5 and 0.9 <= ir <= 1.1 and r["r2"] <= 0.85 * r["r1"]:
        kind = "CTR fell, position held"
    elif ir <= 0.8 and abs(dp) <= 1.0:
        kind = "fewer impressions"
    else:
        kind = "small / normal movement"
    print(f"  {r['Top queries']}: {r['c1']} -> {r['c2']} ({r['c2'] - r['c1']}, share {p1((r['c1'] - r['c2']) / tot_loss)}), "
          f"impr {r['i1']} -> {r['i2']}, CTR {p1(r['r1'])} -> {p1(r['r2'])}, pos {r['p1']} -> {r['p2']}: {kind}")
plos = [r for r in P if r["c2"] < r["c1"]]
ptot = sum(r["c1"] - r["c2"] for r in plos)
print(f"pages losing clicks: {len(plos)}, total page loss {ptot}")
for r in sorted(plos, key=lambda r: r["c2"] - r["c1"])[:8]:
    print(f"  {path(r['Top pages'])}: {r['c1']} -> {r['c2']} (share {p1((r['c1'] - r['c2']) / ptot)}), impr {r['i1']} -> {r['i2']}, "
          f"pos {r['p1']} -> {r['p2']}")
blog = [r for r in plos if path(r["Top pages"]).startswith("/blog/")]
print(f"  /blog/ pages: {len(blog)} carry {sum(r['c1'] - r['c2'] for r in blog)} of {ptot} ({p1(sum(r['c1'] - r['c2'] for r in blog) / ptot)})")
moved = [r for r in plos if path(r["Top pages"]) in {path(x["URL"]) for x in NI if x["Reason"].startswith("Not found")}]
mv = sum(r["c1"] - r["c2"] for r in moved)
print(f"  the {len(moved)} URLs now 404: {sum(r['c1'] for r in moved)} -> {sum(r['c2'] for r in moved)} clicks, carry {mv} of {ptot} ({p1(mv / ptot)})")
new = [r for r in P if r["c1"] == 0 and r["i1"] == 0]
print("  new URLs:", [(path(r["Top pages"]), r["c2"], r["i2"], r["p2"]) for r in new])

print("=" * 70)
print("gsc-quick-wins")
nb = [r for r in Q if not branded(r["Top queries"]) and r["i2"] >= 100]
med = {}
for b in BANDS:
    xs = [r["r2"] for r in nb if band(r["p2"]) == b]
    med[b] = st.median(xs) if len(xs) >= 3 else None
    print(f"band {b}: {len(xs)} queries, median CTR {p1(med[b]) if med[b] is not None else 'n/a'}")
lead = {}
for r in QP:
    if r["Query"] not in lead or r["i"] > lead[r["Query"]]["i"]:
        lead[r["Query"]] = r
low, sd = [], []
for r in nb:
    b = band(r["p2"]); stable = abs(r["p2"] - r["p1"]) <= 1.0 and r["i1"] > 0
    if not stable:
        print(f"  skipped (position moved more than 1): {r['Top queries']} {r['p1']} -> {r['p2']}")
        continue
    if b and med[b] and r["i2"] >= 1000 and r["r2"] <= 0.5 * med[b]:
        low.append((r, round(r["i2"] * med[b] - r["c2"])))
    if 8.1 <= r["p2"] <= 15.0 and r["i2"] >= 1000:
        sd.append((r, round(r["i2"] * med[(3.1, 6.0)] - r["c2"])))
print("low CTR for position:")
for r, up in sorted(low, key=lambda x: -x[1]):
    print(f"  {r['Top queries']} -> {lead[r['Top queries']]['path']}: pos {r['p2']}, impr {r['i2']}, CTR {p1(r['r2'])} vs band median "
          f"{p1(med[band(r['p2'])])}, about +{up} clicks/28d")
print(f"  total about +{sum(u for _, u in low)}")
print("striking distance (8.1-15):")
for r, up in sorted(sd, key=lambda x: -x[1]):
    print(f"  {r['Top queries']} -> {lead[r['Top queries']]['path']}: pos {r['p2']}, impr {r['i2']}, clicks {r['c2']}, "
          f"at positions 3.1-6 median CTR about +{up} clicks/28d")
print("  not quick wins: linen (pos", [r["p2"] for r in Q if r["Top queries"] == "linen"], ")")

print("=" * 70)
print("gsc-cannibalization")
byq = defaultdict(list)
splits = []
for r in QP:
    byq[r["Query"]].append(r)
for q, rows in sorted(byq.items()):
    if len(rows) < 2:
        continue
    ti = sum(r["i"] for r in rows); tc = sum(r["c"] for r in rows)
    split = [r for r in rows if r["i"] / ti >= 0.20]
    tag = "branded, skip" if branded(q) else ("SPLIT" if len(split) >= 2 else "one page leads")
    print(f"{q}: {tag}; impressions {ti}, clicks {tc}")
    for r in sorted(rows, key=lambda r: -r["i"]):
        print(f"   {r['path']}: impr {r['i']} ({p1(r['i'] / ti)}), clicks {r['c']} ({p1(r['c'] / tc) if tc else '-'}), "
              f"CTR {p1(r['c'] / r['i'])}, pos {r['p']}")
    if tag == "SPLIT":
        top = max(rows, key=lambda r: r["c"] / r["i"])
        up = round(ti * top["c"] / top["i"] - tc); splits.append((q, up))
        print(f"   if the best page ({top['path']}) got all impressions at its own CTR: about +{up} clicks/28d")

print("=" * 70)
print("gsc-indexing-check")
tot_ni = sum(int(r["Pages"]) for r in RS)
print("reasons:", [(r["Reason"], r["Source"], r["Pages"]) for r in RS], "total not indexed", tot_ni)
prev = {path(r["Top pages"]): r for r in P}
sm_urls = {path(r["URL"]): path(r["Sitemap"]) for r in SU}
for r in NI:
    u = path(r["URL"]); had = prev.get(u)
    flags = []
    if had and had["c1"] > 0:
        flags.append(f"had {had['c1']} clicks prev 28d, {had['c2']} last 28d")
    if u in sm_urls:
        flags.append(f"in {sm_urls[u]}")
    if flags:
        print(f"  {u}: {r['Reason']}; " + "; ".join(flags))
lost = sum(prev[path(r["URL"])]["c1"] for r in NI if path(r["URL"]) in prev)
lost2 = sum(prev[path(r["URL"])]["c2"] for r in NI if path(r["URL"]) in prev)
print(f"clicks on now-not-indexed URLs: prev 28d {lost}, last 28d {lost2}")
print("sitemap problems:", [(path(r["Sitemap"]), r["Status"]) for r in SM if r["Status"] != "Success"])
print("in sitemap and not indexed:", sum(1 for r in NI if path(r["URL"]) in sm_urls))
print("sitemap URLs:", len(SU))

print("=" * 70)
print("gsc-audit")
bc2 = sum(r["c2"] for r in Q if branded(r["Top queries"])); qc2 = sum(r["c2"] for r in Q)
print(f"branded clicks last 28d {bc2} of {qc2} query clicks ({p1(bc2 / qc2)}); site clicks {c2} (query rows cover {p1(qc2 / c2)})")
sh = next(r for r in Q if r["Top queries"] == "linen shirts")
bs = next(r for r in Q if r["Top queries"] == "best linen sheets")
print("audit findings, clicks per 28 days:")
print(f"  four /blog/ URLs reported as 404: lost {mv} clicks in the last 28 days against the 28 before")
print(f"  'best linen sheets' CTR {p1(bs['r1'])} -> {p1(bs['r2'])}, position {bs['p1']} -> {bs['p2']}: lost {bs['c1'] - bs['c2']}")
print(f"  /collections/linen-shirts noindex: lost {sh['c1'] - sh['c2']}")
print(f"  low CTR for position: about +{sum(u for _, u in low)} ({len(low)} queries)")
print(f"  split queries: {len(splits)}, about +{sum(u for _, u in splits)} ({', '.join(q for q, _ in splits)})")
print("  sitemap that cannot be read:", [path(r["Sitemap"]) for r in SM if r["Status"] != "Success"])

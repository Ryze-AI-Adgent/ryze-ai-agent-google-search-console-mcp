"""Writes the sample Search Console exports in examples/data/ (standard-library Python 3.8+).

One fictional online shop that sells linen bedding and clothing, brand "linenhouse", site
https://www.linenhouse.example/ (the .example domain is reserved and never resolves). 8 full weeks,
Mon 28 Sep to Sun 22 Nov 2026. Every file comes from the same day-by-day model of query and page rows,
so the files agree with each other. Run from the repository root:  python tests/make_sample_data.py

Planted problems (what a correct run should find):
  1. Blog moved from /blog/ to /journal/ on 5 Nov 2026 without redirects. The four old URLs return
     "Not found (404)"; their impressions and positions fall from that day; only two /journal/ copies
     are indexed and they rank low. The blog sitemap still lists the four old URLs.      (drop, indexing, audit)
  2. "best linen sheets": from 12 Nov the click-through rate halves while impressions and position
     hold (a change on the results page, for example an AI answer above the results).      (drop, audit)
  3. /collections/linen-shirts got a noindex tag on 20 Oct. It had clicks before, has none in the last
     28 days, and the products sitemap still lists it.                                     (indexing, drop, audit)
  4. Queries on page 1 with a click-through rate at half or less of the site's own rate for that
     position: "linen bedding set", "linen duvet cover", "linen curtains".                 (quick wins, audit)
  5. Striking distance (position 8.1 to 15, many impressions): "linen shirt men", "linen bedding set".
                                                                                             (quick wins)
  6. Cannibalization: "washed linen sheets" split between the product page and its ?variant=white copy
     (also "Duplicate without user-selected canonical"); "linen duvet cover" split between the product
     page and the bedding collection.                                                     (cannibalization, indexing)
Decoys (must NOT be reported as problems):
  - "linenhouse" shows the home page and /about: brand sitelinks, the home page has over 80% of clicks.
  - "linen" at position 24: too far for a quick win.
  - "linen dress" at position 3.1 with a normal click-through rate.
  - "Alternate page with proper canonical tag" and "Page with redirect": Google working as intended.
"""
import csv
import datetime as dt
import os
import random

R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "examples", "data")
SITE = "https://www.linenhouse.example"
START = dt.date(2026, 9, 28)
DAYS = 56
P2 = dt.date(2026, 10, 26)          # last 28 days: 26 Oct to 22 Nov
MOVE = dt.date(2026, 11, 5)         # blog moved without redirects
SERP = dt.date(2026, 11, 12)        # results page changed for "best linen sheets"
NOINDEX = dt.date(2026, 10, 20)     # noindex on /collections/linen-shirts
WD = [1.05, 1.08, 1.06, 1.02, 0.95, 0.86, 0.94]

# query, page, impressions per day, position, CTR
PAIRS = [
    ("linenhouse", "/", 260, 1.1, 0.42),
    ("linenhouse", "/about", 40, 2.3, 0.04),
    ("linenhouse discount code", "/", 30, 1.4, 0.30),
    ("linenhouse reviews", "/about", 25, 1.8, 0.20),
    ("how to wash linen", "/blog/how-to-wash-linen", 1500, 3.2, 0.085),
    ("linen vs cotton", "/blog/linen-vs-cotton", 1100, 4.1, 0.070),
    ("capsule wardrobe", "/blog/capsule-wardrobe-guide", 1300, 7.8, 0.022),
    ("summer packing list", "/blog/summer-packing-list", 600, 6.0, 0.030),
    ("best linen sheets", "/collections/bedding", 1500, 2.6, 0.110),
    ("linen bedding set", "/collections/bedding", 1200, 8.4, 0.006),
    ("linen duvet cover", "/products/linen-duvet-cover", 900, 6.2, 0.012),
    ("linen duvet cover", "/collections/bedding", 600, 9.5, 0.004),
    ("linen shirt men", "/products/mens-linen-shirt", 1000, 11.3, 0.004),
    ("linen curtains", "/products/linen-curtains", 700, 5.1, 0.018),
    ("linen shirts", "/collections/linen-shirts", 600, 4.0, 0.050),
    ("linen", "/", 3000, 24.0, 0.001),
    ("linen dress", "/products/linen-dress", 800, 3.1, 0.090),
    ("linen napkins", "/products/linen-napkins", 400, 2.0, 0.160),
    ("linen tablecloth", "/products/linen-tablecloth", 450, 4.5, 0.055),
    ("washed linen sheets", "/products/washed-linen-sheets", 800, 3.8, 0.060),
    ("washed linen sheets", "/products/washed-linen-sheets?variant=white", 500, 5.5, 0.020),
    ("linen pillowcases", "/products/linen-pillowcases", 350, 3.3, 0.080),
    ("linen trousers women", "/products/womens-linen-trousers", 600, 6.8, 0.035),
    ("linen apron", "/products/linen-apron", 200, 2.4, 0.120),
    ("linen quilt", "/products/linen-quilt", 500, 7.2, 0.030),
    ("linen throw blanket", "/products/linen-throw", 300, 9.0, 0.022),
    ("linen tea towels", "/products/linen-tea-towels", 350, 5.8, 0.045),
    ("linen robe", "/products/linen-robe", 420, 12.4, 0.012),
    ("how to iron linen", "/blog/how-to-iron-linen", 380, 2.9, 0.095),
]
JOURNAL = {"/blog/how-to-wash-linen": "/journal/how-to-wash-linen",
           "/blog/linen-vs-cotton": "/journal/linen-vs-cotton"}


def day_rows():
    rnd = random.Random(20261201)
    rows = []  # (date, query, page, clicks, impressions, position)
    for i in range(DAYS):
        d = START + dt.timedelta(days=i)
        w = WD[d.weekday()]
        for q, p, imp, pos, ctr in PAIRS:
            f_imp, f_pos, f_ctr = 1.0, 0.0, 1.0
            k = (d - MOVE).days
            if p.startswith("/blog/") and p != "/blog/how-to-iron-linen" and k >= 0:
                f_imp = max(0.10, 0.35 - 0.02 * k)
                f_pos = 3.0 + 0.25 * k
            if q == "best linen sheets" and d >= SERP:
                f_ctr = 0.5
            if p == "/collections/linen-shirts" and d >= NOINDEX:
                continue
            n_imp = max(0, round(imp * w * f_imp * rnd.uniform(0.93, 1.07)))
            ps = round(max(1.0, pos + f_pos + rnd.uniform(-0.2, 0.2)), 2)
            c = round(n_imp * ctr * f_ctr * rnd.uniform(0.9, 1.1))
            rows.append((d, q, p, c, n_imp, ps))
            if p in JOURNAL and k >= 0:
                n2 = round(imp * w * min(0.12, 0.012 * (k + 1)) * rnd.uniform(0.93, 1.07))
                c2 = round(n2 * 0.01 * rnd.uniform(0.9, 1.1))
                rows.append((d, q, JOURNAL[p], c2, n2, round(14.0 + rnd.uniform(-0.5, 0.5), 2)))
    return rows


def agg(rows, key):
    out = {}
    for d, q, p, c, n, ps in rows:
        k = key(d, q, p)
        a = out.setdefault(k, [0, 0, 0.0])
        a[0] += c; a[1] += n; a[2] += ps * n
    return out


def ctr(c, n):
    return f"{(c / n * 100 if n else 0):.2f}%"


def pos(a):
    return f"{(a[2] / a[1] if a[1] else 0):.1f}"


def w(name, header, rows):
    with open(os.path.join(R, name), "w", encoding="utf-8", newline="") as f:
        cw = csv.writer(f)
        cw.writerow(header)
        cw.writerows(rows)


def compare(rows, key, label):
    p1 = agg([r for r in rows if r[0] < P2], key)
    p2 = agg([r for r in rows if r[0] >= P2], key)
    ks = sorted(set(p1) | set(p2), key=lambda k: -(p2.get(k, [0, 0, 0])[0] + p1.get(k, [0, 0, 0])[0]))
    z = [0, 0, 0.0]
    out = []
    for k in ks:
        a, b = p2.get(k, z), p1.get(k, z)
        out.append([k, a[0], b[0], a[1], b[1], ctr(a[0], a[1]), ctr(b[0], b[1]), pos(a), pos(b)])
    hdr = [label, "Last 28 days Clicks", "Previous 28 days Clicks", "Last 28 days Impressions",
           "Previous 28 days Impressions", "Last 28 days CTR", "Previous 28 days CTR",
           "Last 28 days Position", "Previous 28 days Position"]
    return hdr, out


def main():
    os.makedirs(R, exist_ok=True)
    rows = day_rows()
    dates = agg(rows, lambda d, q, p: d)
    w("performance-dates-8w.csv", ["Date", "Clicks", "Impressions", "CTR", "Position"],
      [[d.isoformat(), a[0], a[1], ctr(a[0], a[1]), pos(a)] for d, a in sorted(dates.items(), reverse=True)])
    w("queries-28d-vs-prev.csv", *compare(rows, lambda d, q, p: q, "Top queries"))
    w("pages-28d-vs-prev.csv", *compare(rows, lambda d, q, p: SITE + p, "Top pages"))
    qp = agg([r for r in rows if r[0] >= P2], lambda d, q, p: (q, SITE + p))
    w("query-page-28d.csv", ["Query", "Page", "Clicks", "Impressions", "CTR", "Position"],
      [[k[0], k[1], a[0], a[1], ctr(a[0], a[1]), pos(a)] for k, a in sorted(qp.items(), key=lambda x: (x[0][0], -x[1][1]))])

    # Pages (indexing) report
    ni = []
    for s in ["how-to-wash-linen", "linen-vs-cotton", "capsule-wardrobe-guide", "summer-packing-list"]:
        ni.append((f"/blog/{s}", "Not found (404)", "2026-11-1" + str(len(ni) + 4)))
    ni += [("/collections/linen-shirts", "Excluded by ‘noindex’ tag", "2026-11-19"),
           ("/cart", "Excluded by ‘noindex’ tag", "2026-11-02"),
           ("/account/login", "Excluded by ‘noindex’ tag", "2026-10-28")]
    ni += [("/journal/capsule-wardrobe-guide", "Crawled - currently not indexed", "2026-11-12"),
           ("/journal/summer-packing-list", "Crawled - currently not indexed", "2026-11-13")]
    for t in ["bedding", "care", "cotton", "dresses", "gifts", "guides", "kitchen", "packing",
              "shirts", "summer", "travel", "wardrobe"]:
        ni.append((f"/blog/tag/{t}", "Crawled - currently not indexed", "2026-10-" + str(10 + len(t))))
    for n in range(2, 8):
        ni.append((f"/blog/page/{n}", "Discovered - currently not indexed", "N/A"))
    for v in ["natural", "grey", "sage", "blush"]:
        ni.append((f"/products/washed-linen-sheets?variant={v}", "Duplicate without user-selected canonical", "2026-11-0" + str(len(v))))
    for p in ["/", "/collections/bedding", "/products/linen-dress", "/products/linen-curtains",
              "/products/linen-duvet-cover", "/products/mens-linen-shirt", "/products/linen-napkins", "/blog/how-to-iron-linen"]:
        ni.append((p + "?utm_source=newsletter", "Alternate page with proper canonical tag", "2026-11-0" + str(1 + len(p) % 9)))
    for p in ["/", "/collections/bedding", "/products/linen-dress"]:
        ni.append(("http://www.linenhouse.example" + p, "Page with redirect", "2026-10-30"))
    w("not-indexed-urls.csv", ["URL", "Reason", "Last crawled"],
      [[(u if u.startswith("http") else SITE + u), r, lc] for u, r, lc in ni])
    reasons = {}
    for _, r, _x in ni:
        reasons[r] = reasons.get(r, 0) + 1
    src = {"Crawled - currently not indexed": "Google systems", "Discovered - currently not indexed": "Google systems"}
    w("pages-indexing-reasons.csv", ["Reason", "Source", "Validation", "Pages"],
      [[r, src.get(r, "Website"), "Not Started" if src.get(r) is None else "N/A", n] for r, n in reasons.items()])

    # Sitemaps
    blog = ["/blog/how-to-wash-linen", "/blog/linen-vs-cotton", "/blog/capsule-wardrobe-guide",
            "/blog/summer-packing-list", "/blog/how-to-iron-linen"]
    prods = ["/collections/bedding", "/collections/linen-shirts"] + sorted({p for _, p, *_x in PAIRS if p.startswith("/products/") and "?" not in p})
    pages = ["/", "/about"]
    sm = [("/sitemap-pages.xml", pages), ("/sitemap-products.xml", prods), ("/sitemap-blog.xml", blog)]
    w("sitemap-urls.csv", ["Sitemap", "URL"], [[SITE + s, SITE + u] for s, us in sm for u in us])
    w("sitemaps.csv", ["Sitemap", "Type", "Submitted", "Last read", "Status", "Discovered pages"],
      [[SITE + "/sitemap.xml", "Sitemap index", "2024-03-02", "2026-11-20", "Success", sum(len(u) for _, u in sm)],
       [SITE + "/sitemap-pages.xml", "Sitemap", "2024-03-02", "2026-11-20", "Success", len(pages)],
       [SITE + "/sitemap-products.xml", "Sitemap", "2024-03-02", "2026-11-20", "Success", len(prods)],
       [SITE + "/sitemap-blog.xml", "Sitemap", "2024-03-02", "2026-11-20", "Success", len(blog)],
       [SITE + "/old-sitemap.xml", "Unknown", "2023-01-15", "N/A", "Couldn't fetch", 0]])
    print("wrote", sorted(os.listdir(R)))


if __name__ == "__main__":
    main()

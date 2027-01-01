#!/usr/bin/env python3
"""Compare the top results of many searches to see which belong on one page.
shared-results.py results.json   where results.json is {"search": ["host/path", ...]}
Prints: shared pages out of 10 | shared sites | search A | search B"""
import json, sys, itertools
S = json.load(open(sys.argv[1]))
BIG = ("amazon.", "reddit.", "facebook.", "youtube.", "pinterest.", "walmart.", "etsy.", "ebay.", "tiktok.", "instagram.")
S = {k: list(dict.fromkeys(v))[:10] for k, v in S.items()}
for k in [k for k, v in S.items() if len(v) < 5]:
    print("too few results, not compared:", k); del S[k]
site = lambda u: u.split("/")[0]
rows = []
for a, b in itertools.combinations(S, 2):
    pages = len(set(S[a]) & set(S[b])) * 10 / max(len(S[a]), len(S[b]))
    sites = len({x for x in {site(u) for u in S[a]} & {site(u) for u in S[b]} if not x.startswith(BIG)})
    if pages >= 1 or sites >= 2: rows.append((round(pages, 1), sites, a, b))
for r in sorted(rows, reverse=True): print(*r, sep=" | ")

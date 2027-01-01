#!/usr/bin/env python3
"""Audit internal links in a built static site. Standard library only, reads files, changes nothing.
link-audit.py OUT_DIR https://domain [--plan plan.csv] [--csv links.csv]
Every page is an index.html (or name.html). plan.csv needs the columns from,to,anchor."""
import sys, os, re, csv, argparse
from html.parser import HTMLParser
from urllib.parse import urljoin, urlsplit
from collections import defaultdict, deque
a = argparse.ArgumentParser(); a.add_argument("out"); a.add_argument("site")
a.add_argument("--plan"); a.add_argument("--csv"); a = a.parse_args()
site = a.site.rstrip("/"); host = urlsplit(site).netloc.removeprefix("www.")
VOID = set("area base br col embed hr img input link meta source track wbr".split())
PROSE = {"p", "li", "td", "th", "dd", "figcaption", "blockquote", "caption"}
VAGUE = {"click here", "here", "read more", "learn more", "more", "this", "this page", "link", "see more",
         "details", "read the guide", "open the full guide", "full guide", "guide", "view", "go"}
class Page(HTMLParser):
    def __init__(s):
        super().__init__(); s.ids = set(); s.links = []; s.stack = []; s.noindex = False; s.cur = None; s.sec = ""
        s.canon = s.title = ""; s.inT = False; s.words = 0
    def handle_starttag(s, t, at):
        at = dict(at)
        if at.get("id"):
            s.ids.add(at["id"])
            if t in ("section", "article", "h2", "h3", "details", "div"): s.sec = at["id"]
        if t == "meta" and at.get("name") == "robots" and "noindex" in (at.get("content") or ""): s.noindex = True
        if t == "link" and at.get("rel") == "canonical": s.canon = at.get("href") or ""
        if t == "title" and "svg" not in s.stack: s.inT = True
        if t == "img" and s.cur: s.cur["text"] += " " + (at.get("alt") or "")
        if t == "a" and at.get("href"):
            kind = "frame" if "main" not in s.stack else "text" if PROSE & set(s.stack) and "nav" not in s.stack else "block"
            s.cur = dict(href=at["href"], text="", kind=kind, sec=s.sec, rel=at.get("rel") or "",
                         label=at.get("aria-label") or "")
        if t not in VOID: s.stack.append(t)
    def handle_endtag(s, t):
        if t == "title": s.inT = False
        if t == "a" and s.cur:
            s.cur["text"] = " ".join(s.cur["text"].split()) or s.cur["label"]; s.links.append(s.cur); s.cur = None
        if t in s.stack:
            while s.stack.pop() != t: pass
    def handle_data(s, d):
        if s.inT: s.title += d
        if s.cur: s.cur["text"] += d
        if "main" in s.stack and not {"script", "style"} & set(s.stack): s.words += len(d.split())
pages, files = {}, set()
for r, ds, fs in os.walk(a.out):
    ds[:] = [d for d in ds if not re.search(r" \d+$", d)]
    for f in fs:
        if re.search(r" \d+\.\w+$", f): continue          # iCloud duplicate copies
        rel = "/" + os.path.relpath(os.path.join(r, f), a.out).replace(os.sep, "/"); files.add(rel)
        if f.endswith(".html") and f != "404.html":
            url = rel[:-10] if f == "index.html" else rel[:-5]
            p = Page(); p.feed(open(os.path.join(r, f), encoding="utf-8", errors="replace").read()); pages[url] = p
redir = {}
rp = os.path.join(a.out, "_redirects")
if os.path.exists(rp):
    for l in open(rp):
        c = l.split("#!")[0].split()
        if len(c) >= 2 and c[0].startswith("/"): redir[c[0]] = c[1]
rows, bad, vague, same = [], defaultdict(list), [], defaultdict(set)
for u, p in pages.items():
    for l in p.links:
        full = urlsplit(urljoin(site + u, l["href"]))
        if full.scheme not in ("http", "https") or full.netloc.removeprefix("www.") != host: continue
        to, frag = full.path or "/", full.fragment
        if to not in pages and to + "/" in pages: bad["missing end slash"].append((u, l["href"], l["text"])); to += "/"
        if to in redir: bad["goes through a redirect"].append((u, l["href"], redir[to]))
        elif to not in pages:
            if to not in files: bad["dead page"].append((u, l["href"], l["text"]))
            continue
        elif frag and frag not in pages[to].ids and not frag.startswith(":~:"):
            bad["dead #section"].append((u, l["href"], l["text"]))
        if to != u and to in pages and pages[to].noindex and l["kind"] != "frame": bad["points at a noindex page"].append((u, to, l["text"]))
        if "nofollow" in l["rel"]: bad["internal nofollow"].append((u, l["href"], l["text"]))
        self_ = to == u
        rows.append(dict(frm=u, to=to, frag=frag, kind="jump" if self_ else l["kind"], anchor=l["text"], section=l["sec"]))
        if not self_ and l["kind"] != "frame":
            if l["text"].lower().strip(" .>→") in VAGUE or not l["text"]: vague.append((u, l["href"], l["text"] or "(empty)"))
            if l["kind"] == "text": same[l["text"].lower()].add(to)
def cnt(to, kinds): return len({r["frm"] for r in rows if r["to"] == to and r["kind"] in kinds})
depth, q = {"/": 0}, deque(["/"]); adj = defaultdict(set)
for r in rows: adj[r["frm"]].add(r["to"])
while q:
    x = q.popleft()
    for y in adj[x]:
        if y in pages and y not in depth: depth[y] = depth[x] + 1; q.append(y)
print(f"{len(pages)} pages, {len(rows)} internal links\n")
print("clicks | pages linking in: text/block/menu | pages linked out in text | words | page")
for u in sorted(pages, key=lambda u: (pages[u].noindex, cnt(u, ["text"]), cnt(u, ["block"]))):
    out = len({r["to"] for r in rows if r["frm"] == u and r["kind"] == "text"})
    print(f"{depth.get(u, 'none'):>4} | {cnt(u, ['text']):>3}/{cnt(u, ['block']):>3}/{cnt(u, ['frame']):>3} | {out:>3} | {pages[u].words:>6} | {u}{' [noindex]' if pages[u].noindex else ''}")
live = [u for u in pages if not pages[u].noindex and u != "/"]
print("\nNo text link from any other page:", ", ".join(u for u in live if not cnt(u, ["text"])) or "none")
print("Not reachable from home:", ", ".join(u for u in live if u not in depth) or "none")
for k, v in bad.items():
    s = sorted(set(v)); print(f"\n{k}: {len(s)}"); [print("  ", *x, sep=" | ") for x in s[:40]]
print(f"\nVague link words: {len(set(vague))}"); [print("  ", *x, sep=" | ") for x in sorted(set(vague))[:30]]
clash = {k: v for k, v in same.items() if len(v) > 1 and k}
print(f"\nSame link words, different pages: {len(clash)}"); [print("  ", k, "->", ", ".join(sorted(v))) for k, v in sorted(clash.items())[:30]]
if a.csv:
    with open(a.csv, "w", newline="") as f:
        w = csv.DictWriter(f, ["frm", "to", "frag", "kind", "anchor", "section"]); w.writeheader(); w.writerows(rows)
if a.plan:
    miss, wait, n = [], [], 0
    for r in csv.DictReader(open(a.plan, encoding="utf-8-sig")):
        n += 1; t = urlsplit(r["to"])
        if t.path not in pages or r["from"] not in pages: wait.append(r); continue
        if not any(x["frm"] == r["from"] and x["to"] == t.path and t.fragment in ("", x["frag"]) and x["kind"] == "text"
                   and x["anchor"].lower() == r["anchor"].lower() for x in rows): miss.append(r)
    print(f"\nPlan: {n - len(miss) - len(wait)} of {n} links are in the build, {len(wait)} wait for a page that isn't built yet")
    for r in miss: print("   missing |", r["from"], "->", r["to"], "|", r["anchor"])

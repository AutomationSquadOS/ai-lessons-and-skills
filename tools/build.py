#!/usr/bin/env python3
"""Rebuild courses/, dataset/ and catalog.json from the public lesson files on automationsquad.ai.

    python3 tools/build.py            rebuild everything
    python3 tools/build.py --check    rebuild into a temp folder and fail if the repo is out of date

Standard library only. It reads two public things and nothing else:
  1. the sitemap, to find every course and lesson page
  2. each course's download, /learn-files/<course>/<course>-files.zip
Nothing is copied by hand. Do not edit courses/, dataset/ or catalog.json; change the lesson on the site.
"""
import argparse, io, json, re, shutil, sys, tempfile, urllib.error, urllib.request, zipfile
from pathlib import Path

SITE = "https://automationsquad.ai"
ROOT = Path(__file__).resolve().parent.parent
FIRST = ["grok-bot", "claude"]          # shown first in the tables; every other course follows by name
MARK = ("<!-- courses:start -->", "<!-- courses:end -->")
# Refuse to publish anything that looks like a key, a token or a private address.
SECRET = re.compile(
    r"\bsk-(?:ant-|proj-)?[A-Za-z0-9_]{20,}|\bgh[pousr]_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|AIza[0-9A-Za-z_-]{30,}"
    r"|xox[abp]-[A-Za-z0-9-]{10,}|-----BEGIN [A-Z ]*PRIVATE KEY|eyJ[A-Za-z0-9_-]{20,}\.[A-Za-z0-9_-]{20,}\."
    r"|docs\.google\.com/(?:spreadsheets|document)|/Users/[a-z]+/|/mnt/project-files")
TEXT = (".txt", ".md", ".html", ".csv", ".json")


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "lesson-files-builder"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()


def sitemap():
    """{course: [lesson slugs that have a live page]}"""
    xml = get(f"{SITE}/sitemap.xml").decode()
    courses = {}
    for path in re.findall(rf"<loc>{re.escape(SITE)}/learn/([^<]+)</loc>", xml):
        parts = path.strip("/").split("/")
        if len(parts) == 1:
            courses.setdefault(parts[0], [])
        elif len(parts) == 2:
            courses.setdefault(parts[0], []).append(parts[1])
    return courses


def course_files(slug):
    """{path inside the zip: bytes}, or None when the course has no download."""
    try:
        raw = get(f"{SITE}/learn-files/{slug}/{slug}-files.zip")
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return None
        raise
    if raw[:2] != b"PK":
        return None
    out, top = {}, f"{slug}-files/"
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        for info in z.infolist():
            name = info.filename
            if info.is_dir():
                continue
            if not name.startswith(top) or ".." in name.split("/") or name.startswith("/") or info.file_size > 2_000_000:
                raise SystemExit(f"{slug}: unexpected file in the zip: {name}")
            out[name[len(top):]] = z.read(info)
    return out


def build_course(slug, files, live, out):
    readme = files["READ-ME-FIRST.txt"].decode()
    name = readme.splitlines()[0].replace(" files from Automation Squad", "").strip()
    tail = [l for l in readme.strip().splitlines() if l.strip()]
    checked = tail[-1] if tail[-1].startswith("Facts checked") else ""
    made = tail[-2] if checked else tail[-1]
    cdir = out / "courses" / slug
    cdir.mkdir(parents=True)
    by_lesson, texts = {}, []
    for block in files.get("all-prompts.txt", b"").decode().split("\n----------\n"):
        m = re.match(r"\s*(.+)\nFrom the lesson \"(.+)\"\n", block)
        if m:
            by_lesson.setdefault(m.group(2), []).append(m.group(1).strip())
            texts.append(dict(lesson_title=m.group(2), prompt_title=m.group(1).strip(), prompt=block[m.end():].strip()))
    lessons = []
    for path in sorted((p for p in files if p.startswith("lessons/")), key=lambda p: int(re.match(r"lessons/(\d+)-", p).group(1))):
        n, lslug = re.match(r"lessons/(\d+)-(.+)\.txt$", path).groups()
        text = files[path].decode()
        opener, _, body = text.partition("\n")
        title = re.search(r"^# (.+)$", body, re.M).group(1).strip()
        url = f"{SITE}/learn/{slug}/{lslug}/"
        if lslug not in live:
            raise SystemExit(f"{slug}/{lslug}: the download has this lesson but the sitemap has no page for it")
        goal = ""
        m = re.search(r"^From Automation Squad: \S+\n+(.+)$", body, re.M)
        if m and not m.group(1).startswith(("#", "**")):
            goal = m.group(1).strip()
        prompts = by_lesson.get(title) or re.findall(r"^## Prompt: (.+)$", body, re.M)
        folder = f"{int(n):02d}-{lslug}"
        ldir = cdir / folder
        ldir.mkdir()
        (ldir / "guide.txt").write_text(text)
        body_md = re.sub(r"^# .+\n+From Automation Squad: \S+\n+", "", body.lstrip(), count=1)
        (ldir / "README.md").write_text(
            f"# {title}\n\n"
            f"**Lesson page:** [{url.replace('https://', '')}]({url})  \n"
            f"**Course:** [{name}](../README.md), lesson {int(n)}\n\n"
            f"**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say \"start\". "
            f"It walks you through this lesson one step at a time.\n\n---\n\n{body_md.rstrip()}\n\n---\n\n"
            f"{made}{(' ' + checked) if checked else ''}\n\n"
            f"Copied by code from the [lesson page]({url}). To suggest a fix, open an issue. "
            f"Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.\n")
        lessons.append(dict(n=int(n), slug=lslug, title=title, url=url, folder=folder, goal=goal, prompts=prompts))
        DATA["lessons"].append(dict(course=slug, course_name=name, lesson_number=int(n), lesson=lslug, title=title, teaches=goal,
                                    url=url, facts_checked=checked.replace("Facts checked ", "").rstrip("."), text=body_md.strip()))
    urls = {l["title"]: l["url"] for l in lessons}
    for t in texts:
        DATA["prompts"].append(dict(course=slug, course_name=name, **t, lesson_url=urls.get(t["lesson_title"], f"{SITE}/learn/{slug}/")))
    for path, data in files.items():
        if path.startswith("lessons/") or path == "READ-ME-FIRST.txt":
            continue
        dest = cdir / path
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(data)
    templates = sorted(p[len("templates/"):] for p in files if p.startswith("templates/"))
    rows = "\n".join(f"| {l['n']} | [{l['title']}]({l['folder']}/README.md) | {len(l['prompts'])} | [page]({l['url']}) |" for l in lessons)
    tlist = ("\n## Templates\n\n" + "\n".join(f"- [`{t}`](templates/{t})" for t in templates) + "\n") if templates else ""
    curl = f"{SITE}/learn/{slug}/"
    (cdir / "README.md").write_text(
        f"# {name}\n\n"
        f"The files for the free {name} course at [{curl.replace('https://', '')}]({curl}). "
        f"{len(lessons)} lessons, {sum(len(l['prompts']) for l in lessons)} prompts.\n\n"
        f"| # | Lesson | Prompts | On the site |\n|---|---|---|---|\n{rows}\n\n"
        f"## Every prompt in one place\n\n"
        f"- [`all-prompts.txt`](all-prompts.txt): plain text. Fill in anything in [brackets] before you send it.\n"
        f"- [`prompt-pack.html`](prompt-pack.html): one page with copy buttons. Download it and open it in a browser. It works offline.\n"
        f"- [Download everything as a zip]({SITE}/learn-files/{slug}/{slug}-files.zip)\n{tlist}\n"
        f"## What was checked, and what was not\n\n{made}{(' ' + checked) if checked else ''}\n\n"
        f"These files are copied by code from the site, so they match the lesson pages. "
        f"Prices, plan names and menus change often. If your screen looks different, trust your screen and the maker's own help page.\n")
    return dict(slug=slug, name=name, url=curl, checked=checked.replace("Facts checked ", "").rstrip("."), verified=made,
                zip=f"{SITE}/learn-files/{slug}/{slug}-files.zip", templates=templates, lessons=lessons)


DATA = {"lessons": [], "prompts": []}
CARD = """---
license: cc-by-4.0
language:
- en
pretty_name: Automation Squad free AI lessons and prompts
tags:
- prompts
- tutorials
- ai-assistants
- chatgpt
- claude
- gemini
- grok
size_categories:
- n<1K
configs:
- config_name: prompts
  data_files: prompts/*.jsonl
  default: true
- config_name: lessons
  data_files: lessons/*.jsonl
---

# Automation Squad free AI lessons and prompts

{n_prompts} ready-to-paste prompts and {n_lessons} step-by-step lessons from the free courses at
[automationsquad.ai/learn](https://automationsquad.ai/learn/), covering {n_courses} courses on Grok Bot, Claude, ChatGPT, Gemini, Copilot and AI at work.

- `prompts/`: one file per course, one prompt per row, with its course, lesson and lesson page.
- `lessons/`: one file per course, one lesson per row as Markdown, with what it teaches, the date its facts were checked and its page.

Built by code from the public lesson files. Source and build script:
[github.com/AutomationSquadOS/ai-lessons-and-skills](https://github.com/AutomationSquadOS/ai-lessons-and-skills).

## What was not verified

Facts come from the makers' help pages and named reports, checked on the date in `facts_checked`. Most prompts have not been run.
Prices, plan names and menus change often. The lessons were written with AI help.

## License

CC BY 4.0. Credit "Automation Squad, automationsquad.ai" and link the lesson page.
"""


def build(out):
    found = sitemap()
    order = [c for c in FIRST if c in found] + sorted(c for c in found if c not in FIRST)
    catalog, skipped = [], []
    for slug in order:
        files = course_files(slug)
        if not files or "READ-ME-FIRST.txt" not in files:
            skipped.append(slug)
            continue
        catalog.append(build_course(slug, files, set(found[slug]), out))
    if len(catalog) < 2:
        raise SystemExit("fewer than two courses found; refusing to write an almost empty repo")
    table = "| Course | Lessons | Prompts | Facts checked |\n|---|---|---|---|\n" + "\n".join(
        f"| [{c['name']}](courses/{c['slug']}/README.md) | {len(c['lessons'])} | {sum(len(l['prompts']) for l in c['lessons'])} | {c['checked'] or 'see course'} |"
        for c in catalog)
    (out / "courses" / "README.md").write_text(
        "# Courses\n\nOne folder per course, one folder per lesson. Built by `tools/build.py` from automationsquad.ai. Do not edit by hand.\n\n"
        + table.replace("](courses/", "](") + "\n")
    ds = out / "dataset"
    ds.mkdir()
    for key in ("lessons", "prompts"):
        (ds / key).mkdir()          # one file per course keeps every file small
        for c in catalog:
            rows = [r for r in DATA[key] if r["course"] == c["slug"]]
            (ds / key / f"{c['slug']}.jsonl").write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows))
    (ds / "README.md").write_text(CARD.format(n_prompts=len(DATA["prompts"]), n_lessons=len(DATA["lessons"]), n_courses=len(catalog)))
    (out / "catalog.json").write_text(json.dumps(dict(site=SITE, courses=catalog), indent=1, ensure_ascii=False) + "\n")
    for p in sorted(out.rglob("*")):
        if p.is_file() and p.suffix in TEXT:
            hit = SECRET.search(p.read_text(errors="replace"))
            if hit:
                raise SystemExit(f"possible secret or private address in {p.relative_to(out)}: {hit.group(0)[:12]}...")
    return catalog, skipped, table


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    tmp = Path(tempfile.mkdtemp())
    catalog, skipped, table = build(tmp)
    readme = (ROOT / "README.md").read_text()
    a, b = readme.index(MARK[0]) + len(MARK[0]), readme.index(MARK[1])
    new_readme = readme[:a] + "\n" + table + "\n" + readme[b:]
    if args.check:
        same = new_readme == readme and (ROOT / "catalog.json").exists() and (ROOT / "catalog.json").read_text() == (tmp / "catalog.json").read_text()
        print("up to date" if same else "out of date: run tools/build.py")
        sys.exit(0 if same else 1)
    shutil.rmtree(ROOT / "courses", ignore_errors=True)
    shutil.copytree(tmp / "courses", ROOT / "courses")
    shutil.copy(tmp / "catalog.json", ROOT / "catalog.json")
    shutil.rmtree(ROOT / "dataset", ignore_errors=True)
    shutil.copytree(tmp / "dataset", ROOT / "dataset")
    (ROOT / "README.md").write_text(new_readme)
    lessons = sum(len(c["lessons"]) for c in catalog)
    print(f"{len(catalog)} courses, {lessons} lessons, {sum(len(l['prompts']) for c in catalog for l in c['lessons'])} prompts")
    if skipped:
        print("no download on the site, left out:", ", ".join(skipped))


if __name__ == "__main__":
    main()

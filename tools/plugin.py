#!/usr/bin/env python3
"""Make plugin/automation-squad-skills/, the folder the Claude plugin directory reads.
It holds only the skills, so people who install it don't get the lessons or the MCP server.
    python3 tools/plugin.py            rebuild the folder
    python3 tools/plugin.py --check    fail if it is out of date
    python3 tools/plugin.py --chatgpt FILE.zip    the three skills that work in ChatGPT, as an upload for OpenAI's plugin portal
The directory takes no scripts from unverified publishers, and no skill that handles key files, so CHANGES below
drops the scripts and those steps from the copy. If a skill changes so that an edit no longer fits, this stops.
Edit skills/, .claude-plugin/plugin.json or tools/plugin-readme.md, never the copy."""
import filecmp, json, re, shutil, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "plugin" / "automation-squad-skills"
MAX_FILE, MAX_FILES = 256 * 1024, 512   # the directory's limits

OK_TYPES = {".md", ".json", ".png"}     # nothing that runs

# (file, first words of the passage, first words after it, what to put there instead)
CHANGES = [
    ("handoff", "2. **Check which local-only", "3. **If this is a linked", """2. **Note setup files that won't travel.** Files that git ignores stay in the folder they are in. Ask the user if this work depends on any, and write down the names they give. Don't open, list or copy those files.
"""),
    ("handoff", "   Then copy each local-only", "   From here on,", """   If the user named setup files in step 2, tell them which ones to copy to the main folder themselves.

"""),
    ("handoff", "6. **Safety check", "7. **Hand over", """6. **Safety check before finishing.** Read `HANDOFF.md` once more. If it holds anything private that shouldn't be in a notes file, take it out and say so.
"""),
    ("handoff", "- If the user wants future worktrees", None, ""),
    ("pickup", "4. **Check local-only files.**", "5. **Freshness", """4. **Mention setup files.** If the handoff names setup files that git ignores, remind the user to check they are in this folder before work that needs them. Don't open them.
"""),
    ("internal-linking", "Build the site or use the current build folder", "- dead pages,", """Use the current build folder. If there is none, build the site, or read the pages listed in the sitemap. Go through each page's HTML and change nothing. For every link to the same site, note the page it is on, its address, its words, and whether it sits in a sentence, a block or the menu. On a big site, start with the hubs and say which pages you skipped. Write down:
"""),
    ("internal-linking", "Give the plan to whoever builds", "Go live only with", """Give the plan to whoever builds the site. After the build, repeat the audit from step 1, and look for every plan row in the built page: the same page, link words and address.
"""),
    ("internal-linking", "The script was run on static sites", "Nobody has measured", "This version has no script; Claude does the audit by reading pages, so it can miss links on a large site. "),
    ("hub-topical-map", "Save them as `{", "The first number is", """Compare each pair of searches and count what they share, scaled to 10 results. Skip a search with fewer than 5 results. Note two numbers for each pair.

"""),
]


def change(out):
    for skill, start, end, new in CHANGES:
        p = out / "skills" / skill / "SKILL.md"
        s = p.read_text()
        if s.count(start) != 1:
            raise SystemExit(f"{skill}: can't place the edit at {start!r}")
        a = s.index(start)
        b = s.find(end, a) if end else s.find("\n", a) + 1 or len(s)
        if b < 0:
            raise SystemExit(f"{skill}: can't find {end!r}")
        p.write_text(s[:a] + new + s[b:])
    for skill in ("handoff", "pickup"):      # plugin skills get a longer command name, so use words that work either way
        p = out / "skills" / skill / "SKILL.md"
        p.write_text(p.read_text().replace('claude "/pickup"', 'claude "Continue where we left off"').replace("type `/pickup`", "type `Continue where we left off`"))
    p = out / "skills" / "internal-linking" / "SKILL.md"
    p.write_text(p.read_text().replace(" Comes with a script that audits a built static site.", ""))


def build(out):
    shutil.copytree(ROOT / "skills", out / "skills", ignore=shutil.ignore_patterns("__pycache__", ".DS_Store", "scripts"))
    change(out)
    (out / ".claude-plugin").mkdir()
    for name in ("plugin.json", "icon.png"):
        shutil.copy(ROOT / ".claude-plugin" / name, out / ".claude-plugin" / name)
    shutil.copy(ROOT / "LICENSE", out / "LICENSE")
    shutil.copy(ROOT / "tools" / "plugin-readme.md", out / "README.md")
    (out / "LICENSE").rename(out / "LICENSE.md")
    for f in out.rglob("*"):
        if f.is_file() and (f.suffix not in OK_TYPES or f.suffix == ".md" and re.search(r"scripts/|\.py\b|python|\.env\b|\.dev\.vars", f.read_text())):
            raise SystemExit(f"the directory would refuse {f.relative_to(out)}")
    files = [p for p in out.rglob("*") if p.is_file()]
    if len(files) > MAX_FILES or any(p.stat().st_size >= MAX_FILE for p in files if p.suffix != ".png"):
        raise SystemExit("over the plugin directory's size limits")


def listing(d):
    return sorted(str(p.relative_to(d)) for p in d.rglob("*") if p.is_file())


tmp = Path(tempfile.mkdtemp()) / "p"
tmp.mkdir()
build(tmp)
if "--chatgpt" in sys.argv:
    for skill in ("handoff", "pickup"):      # these two only make sense in Claude Code
        shutil.rmtree(tmp / "skills" / skill)
    (tmp / "README.md").unlink()
    m = json.loads((tmp / ".claude-plugin" / "plugin.json").read_text())
    m["description"] = "Plan a site's hub pages, check and fix internal links, and turn a rough draft into an X tips post."
    m["keywords"] = [k for k in m["keywords"] if k != "handoff"]
    (tmp / ".claude-plugin" / "plugin.json").write_text(json.dumps(m, indent=2) + "\n")
    for p in tmp.glob("skills/*/SKILL.md"):
        p.write_text(p.read_text().replace("Claude's own knowledge", "The assistant's own knowledge").replace("Claude does", "the assistant does"))
        if re.search(r"\bClaude\b", p.read_text()):
            raise SystemExit(f"Claude-only wording left in {p.relative_to(tmp)}")
    out = Path(sys.argv[sys.argv.index("--chatgpt") + 1]).resolve()
    print("made", shutil.make_archive(str(out.with_suffix("")), "zip", tmp))
    sys.exit()
if "--check" in sys.argv:
    names = listing(tmp)
    same = OUT.exists() and listing(OUT) == names and not any(filecmp.cmpfiles(tmp, OUT, names, shallow=False)[1:])
    print("plugin folder up to date" if same else "plugin folder out of date: run tools/plugin.py")
    sys.exit(0 if same else 1)
shutil.rmtree(OUT, ignore_errors=True)
shutil.copytree(tmp, OUT)
print("plugin folder:", len(listing(OUT)), "files")

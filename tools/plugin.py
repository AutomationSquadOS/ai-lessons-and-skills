#!/usr/bin/env python3
"""Make plugin/automation-squad-skills/, the folder the Claude plugin directory reads.
It holds only the skills, so people who install it don't get the lessons or the MCP server.
    python3 tools/plugin.py            rebuild the folder
    python3 tools/plugin.py --check    fail if it is out of date
    python3 tools/plugin.py --chatgpt FILE.zip    the three skills that work in ChatGPT, as an upload for OpenAI's plugin portal
The directory takes no scripts from unverified publishers, and no skill that handles key files, so CHANGES below
drops the scripts and those steps from the copy. handoff and pickup are replaced by tools/plugin-skills/. If a skill changes so that an edit no longer fits, this stops.
Edit skills/, tools/plugin-skills/, .claude-plugin/plugin.json or tools/plugin-readme.md, never the copy."""
import filecmp, json, re, shutil, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "plugin" / "automation-squad-skills"
MAX_FILE, MAX_FILES = 256 * 1024, 512   # the directory's limits

OK_TYPES = {".md", ".json", ".png"}     # nothing that runs

# (file, first words of the passage, first words after it, what to put there instead)
CHANGES = [
    ("internal-linking", "Build the site or use the current build folder", "- dead pages,", """Use the current build folder. If there is none, build the site, or read the pages listed in the sitemap. Go through each page's HTML and change nothing. For every link to the same site, note the page it is on, its address, its words, and whether it sits in a sentence, a block or the menu. On a big site, start with the hubs and say which pages you skipped. Write down:
"""),
    ("internal-linking", "Give the plan to whoever builds", "Go live only with", """Give the plan to whoever builds the site. After the build, repeat the audit from step 1, and look for every plan row in the built page: the same page, link words and address.
"""),
    ("internal-linking", "The script was run on static sites", "Nobody has measured", "This version has no script; Claude does the audit by reading pages, so it can miss links on a large site. "),
    ("hub-topical-map", "Save them as `{", "The first number is", """Compare each pair of searches and count what they share, scaled to 10 results. Skip a search with fewer than 5 results. Note two numbers for each pair.

"""),
]


# These two are written out in plain words for the directory, with no commands in them.
PLAIN = ("handoff", "pickup")

# The directory matches words, not meaning (refused Jan 1, 2027). Anything here stops the build. Text files only.
REFUSED = {
    "a code block that looks like commands": r"```(?:ba|z|power)?sh|```(?:console|shell)",
    "a shell command": r"\b(?:cd|git (?:-C|rev-parse|status|branch|worktree|switch|log|add|push|commit|clone)|mkdir|grep|echo|sed|chmod|sudo|curl|wget|pbcopy|xclip|clip\.exe|rm -\w+)\b",
    "a package manager or install step": r"\b(?:npm|npx|pnpm|yarn|pip3?|pipx|uvx?|brew|apt(?:-get)?|cargo|docker|install(?:s|ed|ing|ation)?|download(?:s|ed|ing)?)\b",
    "a variable": r"\$[\w{(]",
    "a settings, key or agent file": r"\.mcp\b|mcp\.json|settings(?:\.local)?\.json|\.env\b|\.dev\.vars|\.git/|\b(?:CLAUDE|AGENTS|GEMINI)\.md\b|\.claude/|credential|api[ _-]?key|\btoken|password",
    "a hook name": r"\b(?:Session(?:Start|End)|(?:Pre|Post)ToolUse|UserPromptSubmit|SubagentStop|PreCompact|hooks\.json)\b",
    "a command line option": r"(?<![\w-])--[a-z]",
    "a step that starts another agent": r"\bclaude (?:\"|-)|subagent|spawn",
    "a script": r"scripts/|\.py\b|\bpython",
    "a character code": r"&#?\w+;",
    "code that looks like an address": r"\b(?:window|document|process|location)\.\w",
    "a placeholder or tag in angle brackets": r"<[A-Za-z/!]",
    "a link that isn't plain": r"\]\((?!https://[^\s()<>]+\))|\]\s*\[|(?<!\()https?://(?!example\.com)",
}


def refused(out):
    found = []
    for f in sorted(out.rglob("*")):
        if f.suffix not in (".md", ".json") or f.name == "LICENSE.md":
            continue
        for n, line in enumerate(f.read_text().splitlines(), 1):
            for what, rx in REFUSED.items():
                if f.suffix == ".json" and what == "a link that isn't plain":
                    continue
                m = re.search(rx, line)
                if m:
                    found.append(f"{f.relative_to(out)}:{n}: {what}: {m.group(0)!r}")
    return found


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
    for skill in PLAIN:
        shutil.copy(ROOT / "tools" / "plugin-skills" / f"{skill}.md", out / "skills" / skill / "SKILL.md")
    p = out / "skills" / "x-tips-post" / "SKILL.md"
    p.write_text(p.read_text().replace(". [emoji] [", ". (emoji) ["))
    p = out / "skills" / "internal-linking" / "SKILL.md"
    p.write_text(p.read_text().replace(" Comes with a script that audits a built static site.", "")
                 .replace("under $20", "under 20 dollars").replace("Plain `<a href>` links", "Plain links").replace("by script, not by eye", "with an exact text search, not by eye"))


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
        if f.is_file() and f.suffix not in OK_TYPES:
            raise SystemExit(f"the directory would refuse {f.relative_to(out)}")
    if refused(out):
        raise SystemExit("the directory would refuse:\n" + "\n".join(refused(out)))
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

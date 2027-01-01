#!/usr/bin/env python3
"""Make plugin/automation-squad-skills/, the folder the Claude plugin directory reads.
It holds only the skills, so people who install it don't get the lessons or the MCP server.
    python3 tools/plugin.py            rebuild the folder
    python3 tools/plugin.py --check    fail if it is out of date
Edit skills/, .claude-plugin/plugin.json or tools/plugin-readme.md, never the copy."""
import filecmp, shutil, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "plugin" / "automation-squad-skills"
MAX_FILE, MAX_FILES = 256 * 1024, 512   # the directory's limits


def build(out):
    shutil.copytree(ROOT / "skills", out / "skills", ignore=shutil.ignore_patterns("__pycache__", ".DS_Store"))
    (out / ".claude-plugin").mkdir()
    for name in ("plugin.json", "icon.png"):
        shutil.copy(ROOT / ".claude-plugin" / name, out / ".claude-plugin" / name)
    shutil.copy(ROOT / "LICENSE", out / "LICENSE")
    shutil.copy(ROOT / "tools" / "plugin-readme.md", out / "README.md")
    files = [p for p in out.rglob("*") if p.is_file()]
    if len(files) > MAX_FILES or any(p.stat().st_size >= MAX_FILE for p in files if p.suffix != ".png"):
        raise SystemExit("over the plugin directory's size limits")


def listing(d):
    return sorted(str(p.relative_to(d)) for p in d.rglob("*") if p.is_file())


tmp = Path(tempfile.mkdtemp()) / "p"
tmp.mkdir()
build(tmp)
if "--check" in sys.argv:
    names = listing(tmp)
    same = OUT.exists() and listing(OUT) == names and not any(filecmp.cmpfiles(tmp, OUT, names, shallow=False)[1:])
    print("plugin folder up to date" if same else "plugin folder out of date: run tools/plugin.py")
    sys.exit(0 if same else 1)
shutil.rmtree(OUT, ignore_errors=True)
shutil.copytree(tmp, OUT)
print("plugin folder:", len(listing(OUT)), "files")

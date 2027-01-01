# Automation Squad Skills

Five practical skills from [Automation Squad](https://automationsquad.ai). Two save and resume long coding sessions, two plan and check the pages and links of a content website, and one turns a rough draft into an X tips post.

| Skill | What it does |
|---|---|
| `handoff` | Writes `HANDOFF.md` with the folder, branch, what is done and what comes next |
| `pickup` | Reads `HANDOFF.md`, checks you are in the right folder and branch, and starts on the next step |
| `hub-topical-map` | Plans which pages a content site needs, then tests the plan against live search results |
| `internal-linking` | Plans and checks the links between a site's own pages |
| `x-tips-post` | Turns a rough draft into a ready-to-paste X tips post |

## Try it

- "Wrap up this session so I can start a fresh one tomorrow."
- "Continue where we left off."
- "Plan the hub pages for a website about home coffee roasting."
- "Check the internal links in my built site in `dist`. The domain is https://example.com."
- "Turn these notes into a tips post for X: back up your photos, turn on two-step sign-in, update your router."

`handoff` and `pickup` need git and a project folder, so use them in Claude Code. `internal-linking` needs a folder with your built site. Its script and the one in `hub-topical-map` need Python 3.9 or newer.

## Install from this repository

`/plugin install automation-squad-skills --marketplace AutomationSquadOS/ai-lessons-and-skills`

## What it runs, reads and sends

- **No servers, hooks or background jobs.** Nothing runs until you use a skill.
- **Nothing is sent to us.** There is no account, tracking or logging.
- **`handoff`** runs git commands and writes `HANDOFF.md` in your project. It adds that file name to the repository's local git exclude list. If your work is in a linked worktree with no uncommitted changes, it can switch your main project folder to the same branch and copy over local-only files that are missing there, such as `.env`. Those files stay on your computer and their contents are not read into the chat. It never overwrites a file. It may copy the command for your next session to the clipboard.
- **`pickup`** runs git commands, reads `HANDOFF.md`, and ticks off finished steps in it.
- **`internal-linking`** runs `link-audit.py`, which reads your built site's files and prints a report. It writes a file only if you ask for one. The script makes no network calls.
- **`hub-topical-map`** has Claude search the web for topics in your niche, using the search, browser or keyword tools you already have. Your search phrases go to those services. It asks before spending paid credits. Its script, `shared-results.py`, reads one file and makes no network calls.
- **`x-tips-post`** writes text and may search the web to check a product name or claim in your draft. It does not post anything.

## What was not verified

- `hub-topical-map` was run on three sites and `internal-linking` on static sites. No ranking results exist yet.
- `x-tips-post` reflects one writer's posts.
- `handoff` and `pickup` have been used in Claude Code only.

## Help and privacy

- Problems and questions: [open an issue](https://github.com/AutomationSquadOS/ai-lessons-and-skills/issues)
- Security reports: [SECURITY.md](https://github.com/AutomationSquadOS/ai-lessons-and-skills/blob/main/SECURITY.md)
- Privacy policy: https://automationsquad.ai/privacy/
- Free lessons: https://automationsquad.ai/learn/

MIT license. Not affiliated with Anthropic, Google or X.

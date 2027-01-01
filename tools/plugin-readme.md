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

`handoff` and `pickup` need git and a project folder, so use them in Claude Code. `internal-linking` needs a folder with your built site.

## What it runs, reads and sends

- **No scripts and no background jobs.** The plugin is instructions in text files. Nothing happens until you use a skill.
- **Nothing is sent to us.** There is no account, tracking or logging.
- **`handoff`** has Claude look up the folder, branch and recent commits with git, and write `HANDOFF.md` in your project. It doesn't switch branches, move work or open files that git ignores. It asks before committing anything.
- **`pickup`** has Claude read `HANDOFF.md`, compare it with git, start on the first next step, and tick off finished steps.
- **`internal-linking`** has Claude read your built site's pages and write a plan. It changes your site only where you said it may.
- **`hub-topical-map`** has Claude search the web for topics in your niche, using the search, browser or keyword tools you already have. Your search phrases go to those services. It asks before spending paid credits.
- **`x-tips-post`** writes text and may search the web to check a product name or claim in your draft. It does not post anything.

## What was not verified

- `hub-topical-map` was run on three sites and `internal-linking` on static sites, both with the helper scripts. This version without scripts has not been tried on a real site. No ranking results exist yet.
- `x-tips-post` reflects one writer's posts.
- `handoff` and `pickup` have been used in Claude Code only, in the fuller version. These shorter, plain-word versions are new and have not been tried in a real project.

## The fuller version

The [repository](https://github.com/AutomationSquadOS/ai-lessons-and-skills) has the same skills with two helper scripts, for link audits and for comparing search results, and a `handoff` that can also move finished work back to your main project folder. Those parts are left out here.

## Help and privacy

- Problems and questions: [open an issue](https://github.com/AutomationSquadOS/ai-lessons-and-skills/issues)
- Security reports: [SECURITY.md](https://github.com/AutomationSquadOS/ai-lessons-and-skills/blob/main/SECURITY.md)
- [Privacy policy](https://automationsquad.ai/privacy/)
- [Free lessons](https://automationsquad.ai/learn/)

MIT license. Not affiliated with Anthropic, Google or X.

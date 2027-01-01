---
name: handoff
description: Use when the user types /handoff or says wrap up, save state, or start a fresh session. Writes HANDOFF.md with the folder, branch, what is done and the next steps, so the next session can carry on without a re-explanation.
---

# Handoff

Goal: the next session opens the right folder, on the right branch, and knows exactly what to do first. Keep it short. Someone new should be able to read it in under a minute.

## Steps

1. **Get the facts from git, don't guess them.** Look up the current folder, the top folder of the repository, the branch, the list of worktrees, which files have uncommitted changes, the last five commits, and the time in UTC. Only read at this step; change nothing.
2. **Note whether this is a linked worktree.** The first folder in git's worktree list is the main one. If the work is in a different folder, write both paths down, so the next session opens the right one. Don't switch branches or move work between folders; if the user wants that, agree it with them first.
3. **Ask about files git ignores.** They stay in the folder they are in. Ask the user if this work depends on any, and write down the names they give. Don't open, list or copy those files.
4. **Write `HANDOFF.md`** at the top of the folder that holds the work. If one is there, read it first, then replace it. Fill every section; write "none" rather than leaving one blank. Use these headings:
   - **Written:** the date and time in UTC
   - **Where:** full folder path, branch, whether it is a linked worktree, last commit, uncommitted changes, ignored files this work needs
   - **Goal:** one or two sentences on what is being built and why
   - **Done:** short bullets
   - **Next (do number 1 first):** a numbered list that starts with one concrete action
   - **Decisions and why:** each choice with its reason
   - **Gotchas:** what was tried and failed, and any traps
   - **Key files:** each path and why it matters
5. **Check it before finishing.** Read the file once more. If it holds anything private that shouldn't be in a notes file, take it out and say so. Don't commit the file unless the user asks.
6. **Say how to carry on.** Give the full folder path, and tell the user to open that folder next time and say "Continue where we left off".
7. **Report in three lines at most:** where the file is, the branch, and the first next step. If the work is in a linked worktree, add that it shouldn't be deleted until the next session is done.

## Rules

- Facts from git beat memory. If anything conflicts, trust git.
- If there are uncommitted changes, ask once whether to commit them before handing off. By default leave them, and list them in the file.
- Keep the file under about 60 lines. Decisions need the reason, not just the outcome.
- Never discard changes, and never force a branch switch.

From [Automation Squad](https://automationsquad.ai). MIT license.

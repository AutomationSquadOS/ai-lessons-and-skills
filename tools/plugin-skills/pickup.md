---
name: pickup
description: Use at the start of a session when the user types /pickup or says continue where we left off. Reads HANDOFF.md, checks the folder and branch still match and what changed since, then starts on the first next step.
---

# Pickup

Goal: carry on from the last session's HANDOFF.md safely, without the user explaining anything again.

## Steps

1. **Find it.** Look for `HANDOFF.md` at the top folder of the repository. If it's missing, look in the other folders on git's worktree list. If it is in one of those, tell the user to open that folder and say "Continue where we left off". If there is none, say so in one line and ask what to work on.
2. **Read it fully** before doing anything.
3. **Check the place.** Look up the current folder, branch, uncommitted changes and worktree list in git, and compare them with the handoff. If the folder or branch doesn't match, stop and say exactly what to change:
   - If the handoff's branch is open in another worktree, the fix is to open that folder. Git allows a branch in only one folder at a time.
   - Otherwise name the folder to open or the branch to switch to. Don't switch branches yourself if there are uncommitted changes.
4. **Mention ignored files.** If the handoff names files that git ignores, remind the user to check they are in this folder before work that needs them. Don't open them.
5. **Check how fresh it is.** Look for commits made after the time written in the handoff.
   - **Fresh:** same branch, no new commits, under 2 days old. Go on.
   - **Stale:** new commits, changes in the key files, or over 2 days old. List what changed in two or three lines, then go on unless something contradicts the first next step.
6. **Confirm in three lines at most:** the branch, the goal, and the step you are starting on. Then start it. Don't ask permission for that first step unless the checks above found a conflict.
7. **Keep it current.** When a next step is finished, tick it off in HANDOFF.md.

## Rules

- Git is the source of truth and the handoff is notes. If they disagree, say so and go with git.
- Respect the Gotchas section. Don't retry something it says already failed without a new reason.
- Starting the first step without asking never overrides the user's standing rules for the project. Still ask before committing, pushing, deploying or anything else those rules say to confirm.

From [Automation Squad](https://automationsquad.ai). MIT license.

# Get good work from Claude Code

**Lesson page:** [automationsquad.ai/learn/claude-code/work-well/](https://automationsquad.ai/learn/claude-code/work-well/)  
**Course:** [Claude Code](../README.md), lesson 2

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to get the right result with fewer tries and less of your limit.

**Have ready:** Claude Code set up, and a project folder with a backup.

## The loop

Look, plan, build, check, save, clear. Small jobs can skip the plan. Don't skip the check.

| Job | Vague | Clear |
| --- | --- | --- |
| Fix a bug | The form is broken | On contact.html, Send does nothing on a phone. Find the cause, fix it, and show me a test message going through |
| Add something | Add a gallery | Add a gallery to about.html in the style of menu.html. Use the photos in /photos. No new tools |
| Change data | Clean up the customer list | Copy customers.csv to a new file. In the copy, remove repeated emails. Tell me how many rows you started and ended with |

## Steps

1. **Look.** Ask how the thing works today. "Read the booking page and tell me what happens when someone presses Send. Don't change anything."
2. **Plan.** Type `/plan` and describe the job. Fix the plan while it is still cheap to change.
3. **Build.** Approve the plan and watch the first minute. Press Esc as soon as it drifts.
4. **Check.** Ask for proof with the prompt below. Then open the page and use it yourself.
5. **Save.** Say "Commit this with a short note". No Git? Copy the folder.
6. **Clear.** Type `/clear` before the next unrelated job.

## Prompt: Make Claude prove it

Add this to the end of any request.

```text
When you finish, prove it.
Run the check, then show me the command you ran and what it printed.
If you couldn't check something, say which part and why.
```

## How to tell it worked

- Claude showed the command it ran and what it printed.
- It named the part it could not check.
- You used the result yourself, on a phone too.

## If you get stuck

The same mistake after two corrections? Type `/clear`, then send one better request that includes what you learned.

## More, when you need it

### What goes in CLAUDE.md?

It is a text file of standing instructions that Claude reads at the start of each session. Write down only what Claude can't find by reading your files, and keep it under 200 lines. Type `/init` for a first version, then paste it into the [checker](https://automationsquad.ai/learn/claude-code/work-well/#tool).

```text
# How to check
- Start the site: npm run dev
- Test it: npm test. Show me the result before you say done.

# Decisions you can't see in the files
- Prices come from prices.csv. Don't type a price into a page.
- menu-2024.html is old but still linked. Leave it up and don't copy its style.

# Corrected twice
- Phone numbers are links, so people can tap them.
```

### Where should a rule go?

Decide by what happens if Claude misses it once. A preference goes in CLAUDE.md. A rule with no exceptions goes in settings.

| Place | Good for | After the chat is shortened | Enforced? |
| --- | --- | --- | --- |
| Chat message | This job only | Can be lost | No |
| CLAUDE.md, main folder | Facts and preferences for every job | Read again | No |
| Rule file with paths | One folder or file type | Returns when a matching file is opened | No |
| Skill | Steps for a job you repeat | Added back, up to a size limit | No |
| Ask rule | “Check with me first” | Not affected | Yes, for commands that match |
| Deny rule | “Never” | Not affected | Yes, for actions that match |
| Command hook | “Every time” | Not affected | Yes, at its set moment |

### How do I lock a file or ask before publishing?

Save this as `.claude/settings.json` in the project. It runs your test without asking, asks before sending work to your online copy, and keeps Claude's file tools out of two places. We have not run it. A script that opens the file itself can still get past it.

```text
{
  "permissions": {
    "allow": ["Bash(npm test)"],
    "ask": ["Bash(git push *)"],
    "deny": ["Read(./.env)", "Edit(./originals/**)"]
  }
}
```

### What does auto mode block?

Anthropic's test results from March 2026 say the checker missed 17% of actions that had gone too far, from a small set of 52. It doesn't replace your own review.

| Area | Runs without asking | Blocked by default |
| --- | --- | --- |
| Your files | Reading and editing in the project folder | Permanently destroying files that were there before the session |
| Passwords and keys | Reading .env and using a key with the service it belongs to | Sending private data elsewhere, or printing a live key |
| Going live | Pushing to your own project's online copy, main branch included | Production deploys, force pushes, website address (DNS) changes |
| Downloads | Installing the add-ons your project already lists | Downloading a script and running it straight away |

### /clear, /compact or /rewind?

| You type | What happens to the chat | Your files | Use it when |
| --- | --- | --- | --- |
| /clear | Starts empty. /resume brings the old one back | Stay as they are | The next job is unrelated, or two corrections have failed |
| /compact | Replaced by a summary | Stay as they are | Same job, long chat. Add what to keep: /compact keep the test steps |
| /rewind | Goes back to a message you pick, if you choose that | Go back too, if you choose that | The last idea was a mistake |
| /btw | Nothing is added | Stay as they are | You have a quick side question |
| /recap | Shows one line on where you are | Stay as they are | You come back after a break |

### What if I don't know what I want yet?

Let Claude ask the questions.

```text
I want customers to be able to book online, but I haven't thought it through.
Interview me, one question at a time, until you could write the plan.
Then save it as SPEC.md, with a list of checks that prove it works.
Don't build anything yet.
```

### How do I make Claude keep going until it's done?

Type `/goal` and what finished looks like. After each turn a second, smaller model checks whether you're there, and Claude goes on if not. Name something Claude can show, such as a test that passes, and always add a stop. Type `/goal` alone to see how it's going, or `/goal clear` to end it. It still asks for permission as usual, and more turns use more of your limit.

```text
/goal every page in /pages opens without an error and the phone number is a link on each one. Show me the list of pages you checked. Don't change any prices. Stop after 15 turns.
```

### Can it repeat a job or run while I am away?

Before you leave it alone, make sure it knows what finished looks like, can test that by itself, and has something that makes it stop.

| To repeat a job | Needs your computer on? | Sees your local files? | Shortest gap |
| --- | --- | --- | --- |
| /loop | Yes, with the session open | Yes | 1 minute |
| Desktop scheduled task | Yes | Yes | 1 minute if Claude sets it, 1 hour in the form |
| Cloud task, /schedule | No | No, it works from a fresh copy | 1 hour |

### How do I use less of my limit?

- Type `/usage` first. It shows what used the most
- Use `/effort low` for quick edits you will check anyway
- Use `/model` to pick Sonnet for simple work
- Name the file and the problem. "Fix the phone link in index.html" costs less than "improve my site"
- Finish before a long break. After about an hour, the first message processes the whole chat again

### Are my old instructions holding Claude back?

They can be. Rules written for an older model, or pointing to a file you deleted, still get followed. Type `/doctor prompt-audit`. Claude reads your CLAUDE.md files, rules, skills, commands and subagents, then lists lines that are out of date or argue with each other, with a suggested edit for each. Nothing changes until you ask it to apply them. You need Claude Code 2.1.283 or later.

To check one folder, add its path, such as `/doctor prompt-audit .claude/skills`. Plain `/doctor` checks your setup instead.

```text
/doctor prompt-audit
```

### Which old tips can I drop?

- Typing IMPORTANT or using capitals. A plain line works as well
- Writing "think harder". The effort setting controls that
- Describing your folders in CLAUDE.md. Claude reads them for itself

## Sources

- Best practices for Claude Code: https://code.claude.com/docs/en/best-practices
- CLAUDE.md, rules and memory: https://code.claude.com/docs/en/memory
- Permission modes: https://code.claude.com/docs/en/permission-modes
- Auto mode settings: https://code.claude.com/docs/en/auto-mode-config
- Permission rules: https://code.claude.com/docs/en/permissions
- How we built Claude Code auto mode: https://www.anthropic.com/research/claude-code-auto-mode
- Context window: https://code.claude.com/docs/en/context-window
- Keep Claude working toward a goal: https://code.claude.com/docs/en/goal
- Commands: https://code.claude.com/docs/en/commands
- Audit your instruction files: https://code.claude.com/docs/en/memory#audit-your-instruction-files
- Checkpointing: https://code.claude.com/docs/en/checkpointing
- Costs: https://code.claude.com/docs/en/costs
- Scheduled tasks and /loop: https://code.claude.com/docs/en/scheduled-tasks
- User report about auto mode blocks: https://github.com/anthropics/claude-code/issues/107836

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours, and we have not run them.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours, and we have not run them. Facts checked December 26, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/claude-code/work-well/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

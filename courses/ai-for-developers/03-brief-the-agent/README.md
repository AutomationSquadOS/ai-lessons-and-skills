# Brief it like a new teammate

**Lesson page:** [automationsquad.ai/learn/ai-for-developers/brief-the-agent/](https://automationsquad.ai/learn/ai-for-developers/brief-the-agent/)  
**Course:** [AI for software developers](../README.md), lesson 3

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to write a one-page brief that gets you the change you meant.

**Have ready:** one small feature, and the command that runs your tests.

## Vague in, sprawling out

"Add login" gets you 900 lines and a library you've never heard of. A brief has four parts: what done looks like, what to leave alone, how to prove it, and when to stop and ask. Ten minutes on that saves an afternoon of review.

## Steps

1. **Ask for a plan first.** No code yet. It's cheaper to fix a plan.
2. **Send the request below.** Then read which files it wants to touch.
3. **Cut the plan in half.** Small changes get real reviews.
4. **Write down what it should always know.** Copy the [project notes file](https://automationsquad.ai/learn-files/ai-for-developers/project-notes.md) into your repo. Many agents read a file called `AGENTS.md`. Claude Code reads that or `CLAUDE.md`.

## Prompt: Plan it before you code it

For a chat or an agent.

```text
Plan this change. Don't write code yet.

Goal: [what a user can do afterward]
Done means: [two or three things I can see or test]
Don't touch: [files, public API, database]
Use what we have: [framework, test tool]. No new packages without asking
Run this to check: [test command]

Give me:
1. The files you'd change and why, smallest set first
2. The two riskiest assumptions, and how to check each one
3. The tests you'd write first, by name
4. What you'd leave out of this change

Ask me up to three questions if the answer changes the plan. Stop there and wait.
```

## How to tell it worked

- You changed the plan before any code.
- The diff only touches files on the list.
- You could explain it in standup.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened. It had no project to look at, so it said these are roles, not file names.

```text
Files, smallest set first
- Invoices test file
- Invoices route: get only the signed-in customer's invoices for the chosen year
- Invoices page: a year picker and a button

Riskiest assumption: the app already keeps each customer's invoices apart.
Check: test with two customers who have invoices from the same year, and try to swap the customer ID.

First tests
- should_never_include_another_customers_invoices
- should_download_all_invoices_for_the_selected_year
- should_include_invoices_across_all_result_pages

Questions before I start
1. One combined PDF, a ZIP, or another format?
2. Is the year based on the issue date?
3. What should happen in a year with no invoices?
```

## If you get stuck

It keeps wandering? Commit, start a fresh session, and give it only the next step.

## More, when you need it

### What goes in the notes file?

Commands, layout, and the rules a new hire breaks in week one. Leave out what the code already shows. Short files get followed. [Work well in Claude Code](https://automationsquad.ai/learn/claude-code/work-well/) goes deeper.

### Turn a vague ticket into a clear one

Before you or an agent starts.

```text
This ticket is vague. [paste, no customer details]
Write the questions a careful developer would ask before starting, most important first. For each, give your best guess and what changes if it's wrong.
Then rewrite the ticket: who it's for, what happens now, what should happen, three examples with real-looking values, and what's not included.
```

## Sources

- Claude Code: project memory files: https://code.claude.com/docs/en/memory
- AGENTS.md: a notes file for coding agents: https://agents.md

This course was written with AI help, using Claude, which Anthropic makes. Anthropic also makes Claude Code, so weigh our links to it with that in mind. The facts come from Stack Overflow, Veracode, GitGuardian, GitHub, Anthropic and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. Your company's security rules win.

---

This course was written with AI help, using Claude, which Anthropic makes. Anthropic also makes Claude Code, so weigh our links to it with that in mind. The facts come from Stack Overflow, Veracode, GitGuardian, GitHub, Anthropic and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. Your company's security rules win. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-developers/brief-the-agent/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

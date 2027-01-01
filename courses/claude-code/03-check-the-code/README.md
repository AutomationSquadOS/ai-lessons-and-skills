# Check what Claude Code built

**Lesson page:** [automationsquad.ai/learn/claude-code/check-the-code/](https://automationsquad.ai/learn/claude-code/check-the-code/)  
**Course:** [Claude Code](../README.md), lesson 3

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to have a second pass look for bugs before anyone uses what you built.

**Have ready:** something you built with Claude Code, in a folder with Git switched on. Ask Claude to "set up Git here" if you're not sure.

## One command does the first check

Type `/code-review`. Claude goes back over the changes, looks for real bugs and lists them. It works on every plan that has Claude Code and uses your normal allowance.

| Command | What you get | Cost |
| --- | --- | --- |
| `/code-review` | A report. Nothing changes | Your plan's allowance |
| `/code-review --fix` | The report, and it repairs what it found | Your plan's allowance |
| `/code-review ultra` | Many reviewers in the cloud, each bug proven first | 3 free on Pro, Max and Ultra, then usually $5 to $25 each |

## Steps

1. **Save a point to go back to.** Say: "Commit what we have with a short note." Now you can undo anything that follows.
2. **Type /code-review.** In the terminal it runs in the background, so you can keep working.
3. **Ask what each item means for a user.** "Explain each one without code words. What would a visitor see?"
4. **Fix the important ones.** Do them one at a time, and look at the page after each.
5. **Test it with your own hands.** Use the prompt below to get a list made for what you built.
6. **Run the review once more.** A repair can break something else.

## Prompt: Write me a test list I can do by hand

Paste it into Claude Code, in your project folder.

```text
Look at what we built in this folder. I can't read code.
Write a test list of at most 12 things I can do by clicking and typing.
For each: what to do, what should happen, and what it means if it doesn't.
Include: an empty form, a very long name, a wrong email address, the back button, a phone-sized screen, and pressing the button twice.
Put anything that touches money, logins or other people's details at the top.
Then name what I can't test by hand, and what you'd do about it.
Don't change any files yet.
```

## How to tell it worked

- The review has no important bugs left.
- You did every item on the list yourself.
- You can go back to the version from step 1.

## If you get stuck

It says there's nothing to review? Everything may be saved already. Type `/code-review HEAD~5..HEAD` to check your last five saves.

## More, when you need it

### Is a clean review enough to go live?

For a page with your opening hours, probably. If it takes payments, stores personal details or has logins, ask a developer to look at it before real people use it. AI reviews miss things, and this one is checking its own family's work.

### When is ultra worth paying for?

When a bug would cost you more than the review. Claude shows the price before it starts. It takes 5 to 15 minutes, and a run you stop early still uses up a free one. Paid runs come out of extra usage, so that has to be on.

### What do the labels mean?

| Label | Meaning |
| --- | --- |
| Important | Fix it before anyone uses this |
| Pre-existing | It was already there before this change |
| Nit | Small. It can wait |

### Can I check only one part?

Yes. Add the file or folder after the command, such as `/code-review contact-form`. A number checks a pull request on GitHub, and adding `--comment` posts the findings there.

### How do I undo a bad fix?

Ask: "Go back to the commit before the review." Don't count on `/rewind` here. It can miss files the review changed in the background.

### Ask another AI for a second opinion

A different company's model makes different mistakes. Open the same folder in [Codex](https://automationsquad.ai/learn/chatgpt/codex/) and paste this.

```text
Review this project as if you'd never seen it. Don't change any files.
It is meant to: [what it does, in two sentences].
Find up to 5 problems a real user would hit, worst first.
For each: the steps to make it happen, the file, and how sure you are.
If you find none, say so. Don't fill the list with style remarks.
```

## Sources

- Anthropic: review with /code-review: https://code.claude.com/docs/en/code-review-local
- Anthropic: ultrareview: https://code.claude.com/docs/en/ultrareview

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours, and we have not run them.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours, and we have not run them. Facts checked December 26, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/claude-code/check-the-code/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

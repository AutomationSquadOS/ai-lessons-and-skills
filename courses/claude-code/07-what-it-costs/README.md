# How much Claude Code costs

**Lesson page:** [automationsquad.ai/learn/claude-code/what-it-costs/](https://automationsquad.ai/learn/claude-code/what-it-costs/)  
**Course:** [Claude Code](../README.md), lesson 7

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to pick the cheapest way to use Claude Code and keep the bill down.

**Have ready:** a rough idea of how many days a week you'll use it.

## From $20 a month, and not free

The program is free to download, but it needs a paid Claude plan or an account that pays by use. Start with Pro. Move up only when you keep hitting the limit.

| Way to pay | Price | Good for |
| --- | --- | --- |
| Free | $0 | Claude chat only. No Claude Code |
| Pro | $20 a month, or $200 a year | Learning, and small projects |
| Max | $100 a month | Using it most days |
| Ultra | $200 a month | Long jobs, several at once |
| Team, standard seat | $25 a person a month, or $20 on a yearly bill | A small company |
| Team, premium seat | $125 a person a month, or $100 on a yearly bill | The heavy users on that team |
| Console account | You pay for what you use | Automated jobs, or rare use |

## Steps

1. **Start on Pro, paid monthly.** Yearly saves $40, but wait until you know you'll keep using it.
2. **Sign in with the plan.** Choose your Claude account when Claude Code asks. Picking the Console option bills you separately, by use.
3. **Check your limit.** Type `/usage`. The bars show how much of your plan is gone. Press `d` or `w` to see the last day or week.
4. **Start fresh for each job.** Type `/clear` between tasks. A long session sends the whole conversation again each time, and that uses up your limit.
5. **Match the model to the job.** Type `/model` and pick Sonnet for simple edits. Save Opus for hard problems.
6. **Decide after two weeks.** Did you run out on most working days? Move to Max. If not, stay where you are.

## Prompt: Plan first, so you pay once

A vague request makes Claude read more files than it needs. Paste this in Claude Code and fill in the brackets.

```text
The job: [one sentence].
Only look at these files or folders: [names].
Don't change anything yet.

1. Tell me which files you need to read and why.
2. Give me a plan in five steps or fewer.
3. Say which steps a smaller model could do.
4. Tell me what you'd need from me to avoid guessing.

Wait for my OK before you edit.
```

## How to tell it worked

- `/usage` shows bars for your plan, not only a dollar figure.
- Your Console account shows no new charges.
- You finish a normal day without reaching the limit.

## If you get stuck

`/usage` shows a dollar amount and you have a plan? That figure is an estimate of what the session would cost by use. It isn't added to your bill.

## More, when you need it

### What does paying by use cost?

You pay for text going in and text coming out, counted in tokens. A token is about three quarters of a word. These are Anthropic's prices for a million of each.

| Model | In | Out |
| --- | --- | --- |
| Haiku 5.5, requests up to 100,000 tokens | $0.10 | $0.50 |
| Sonnet 5.6 | $2 | $10 |
| Opus 5.6 | $4 | $20 |
| Fable 5.2 | $8 | $40 |

### What do companies really spend?

Anthropic says its business customers average about $13 per developer for each day of use, or $150 to $250 a month. Nine in ten stay under $30 a day. Those are full-time developers, so a beginner should expect less.

### Does Claude Code share a limit with Claude chat?

Yes. Chat, Claude Code, Cowork and Duet draw on one allowance. A heavy morning in chat leaves less for code. See [Claude plans and limits](https://automationsquad.ai/learn/claude/plans-and-limits/).

### What happens when I reach the limit?

You can wait for it to reset, move up a plan, or buy extra use. Type `/usage-credits` to see that setting. Leave it off if you don't want a surprise charge.

### How else can I make my plan last?

- Keep CLAUDE.md under 200 lines, because it's read in every session
- Name the file you mean, such as "fix the date in invoice.html"
- Use plan mode before a big change
- Type `/compact` when you need to keep a long conversation going
- Lower `/effort` for easy work

### What does it cost for a large company?

The Enterprise plan is $20 a seat each month on a yearly contract, with at least 20 seats. Use is billed on top of that.

### Can I try Claude Code without paying?

Not on the free plan. The [setup lesson](https://automationsquad.ai/learn/claude-code/set-up-claude-code/) lists the few exceptions and the free tools that do a similar job.

## Sources

- Anthropic: Claude plans and prices: https://claude.com/pricing
- Anthropic: manage Claude Code costs: https://code.claude.com/docs/en/costs

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours, and we have not run them.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours, and we have not run them. Facts checked December 26, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/claude-code/what-it-costs/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

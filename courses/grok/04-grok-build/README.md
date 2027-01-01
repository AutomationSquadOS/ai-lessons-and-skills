# Grok Build, once called Cursor

**Lesson page:** [automationsquad.ai/learn/grok/grok-build/](https://automationsquad.ai/learn/grok/grok-build/)  
**Course:** [Grok](../README.md), lesson 4

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to build a small tool in Grok Build with the safest settings on.

**Have ready:** a Mac, Windows or Linux computer and an empty folder. The free plan is enough for this lesson.

## What changed

On November 30, 2026, Cursor became Grok Build. It is a full code editor with an AI agent inside. If you had Cursor, your editor, sessions and subscription carry on.

| What | Before | Now |
| --- | --- | --- |
| Desktop app | Cursor | Grok Build desktop app |
| Terminal tool | Grok Build, and a separate Cursor one | Grok Build, started by typing **grok** |
| Name to tag in Slack or GitHub | @Cursor | @Build, since December 7 |
| Plans on sale | Cursor Pro, Pro+, Ultra | The X Subscription only |
| Settings folder | .cursor | Still .cursor |

## Steps

1. **Install the desktop app and sign in.** Get it from the maker's [download page](https://grok.com/product/download#build), not from an ad.
2. **Turn on Privacy Mode.** Open settings with Cmd+Shift+J on a Mac or Ctrl+Shift+J on Windows, then **General**.
3. **Make it ask first.** Open **Settings**, **Agents**, **Approvals & Execution**. Choose **Allowlist** and leave the list empty.
4. **Open an empty folder and the agent.** Press Cmd+I or Ctrl+I. Press Shift+Tab for Plan Mode.
5. **Paste the request below.** Cross out anything in the plan you didn't ask for. Then approve it.
6. **Test it.** Try the two dates in the request. Then leave a box blank and type 99999.

## Prompt: Build an invoice due date checker

We checked its two dates with a separate calculation.

```text
Make a one-page invoice due date checker in this folder.
I run [a cleaning business] and I am not a programmer.

What it does:
- I enter the invoice date and the payment terms in days.
- It shows the due date and how many days are left or overdue, counting from today.
- If the invoice is overdue, it writes a short, polite reminder I can copy. Sign it [business name].

Rules:
- One HTML file that opens in my browser. No accounts, no internet, no tracking.
- Easy to read on a phone.
- A blank date, negative days or a huge number shows a clear message, not a date.
- Ask me before you add anything I did not mention.

Check it before you say it is done:
- March 1, 2027 with 30 days must give March 31, 2027.
- January 15, 2027 with 45 days must give March 1, 2027.
Tell me how to check it myself.
```

## How to tell it worked

- March 1, 2027 with 30 days gives March 31, 2027.
- A blank date shows a message, not a date.
- It opens with the internet off.

## If you get stuck

It changed the wrong file? Press **Restore Checkpoint**, then ask again with @ and the file name.

## More, when you need it

### What do the approval modes mean?

Also set **Read access** to Workspace, and check that File-Deletion Protection is on.

| Mode | What happens | Use it when |
| --- | --- | --- |
| Allowlist, left empty | Commands wait for your yes. It replaced the old Ask Every Time mode | You are new, or the files matter |
| Auto-review, recommended by the maker | Commands run in a sandbox, a fenced-off area, when they can. A second AI judges the rest | You have a backup and know the project |
| Run Everything | No fence and no second check | Never on your everyday computer |

### What does it cost?

Your plan covers the maker's own models. Claude, GPT and Gemini models are charged on top, from the first use. Add up both parts in the [calculator](https://automationsquad.ai/learn/grok/grok-build/#tool).

| Plan | Price | Usage | In Grok Build |
| --- | --- | --- | --- |
| Free | $0 | Limited, no number given | Agent and chat with the maker's own models |
| Plus | $8 a month or $80 a year | Base | Grok and Composer models. No cloud agents, automatic model choice or own API key |
| Premium | $30 a month or $300 a year | 4× Plus | Adds cloud agents, scheduled jobs, code review and outside models at extra cost |
| Super | $100 a month or $1,000 a year | 15× Plus | Same tools, more use |
| Ultra | $200 a month or $2,000 a year | 50× Plus | Same tools, most use |

### Should I leave my old Cursor plan?

Stay for now if you use Claude, GPT or Gemini models. Switching can't be undone.

| Old plan | Old price a month | Listed match | Difference |
| --- | --- | --- | --- |
| Pro | $20 | Premium, $30 | $10 more |
| Pro+ | $60 | Super, $100 | $40 more |
| Ultra | $200 | Ultra, $200 | Same |
| Teams Standard | $40 a person | Team Premium, $30 | $10 less a person |
| Teams Premium | $120 a person | Team Super, $100 | $20 less a person |

### Grok Build, Claude Code or Codex?

This lesson was written with Claude, which a rival makes, so check the linked facts yourself.

| Question | Grok Build | Claude Code | Codex |
| --- | --- | --- | --- |
| Free to try? | Yes, limited requests | No | Yes, desktop app with a smaller model |
| First paid plan | $8 | $20 | $8, or $20 for the terminal and cloud |
| Models in the plan | Grok and Composer. Others cost extra | Claude | OpenAI's GPT models |
| Has its own code editor? | Yes | No. It adds on to VS Code and others | No. It adds on to VS Code and others |
| How it starts | Sandbox, then an AI check | In the terminal, auto mode with an AI check | Held to your folder. In the app, an AI answers requests to go further |
| Says how much you get? | No, only multiples | No | Yes, as estimates |

### How do I make the allowance last?

- Leave **Fast** off. It bills at twice the normal rate on Grok 4.7
- Plan first. A wrong plan costs less to fix than wrong files
- Point to the file you mean with @ and its name
- Start a new chat for each job

### Common problems

| What you see | Likely reason | What to do |
| --- | --- | --- |
| Claude or GPT isn't available | You are on Free or Plus, which have the maker's own models only | Use Grok 4.7 or Composer, or move to Premium and add credit |
| You are asked for credit, but the allowance isn't used up | You picked an outside model | Switch back to Grok or Composer |
| The allowance went faster than expected | Grok chat and Grok Bot share it, or Fast is on | Check **Usage** at grok.com/dashboard and turn Fast off |
| There's no Auto choice for models | Plus doesn't include it | Pick the model yourself |
| @Cursor gets no reply in Slack or GitHub | The name changed on December 7 | Write **@Build** |
| Ask Every Time is missing | That mode was dropped | Choose Allowlist and leave the list empty |
| The agent changed the wrong file | The request didn't name the file | Press **Restore Checkpoint**, then ask again with **@** and the file name |
| An old script broke after a terminal update | It relied on the old Cursor tool | TechRepublic lists a command that brings the old tool back |

## Sources

- Cursor is now Grok Build: https://grok.com/news/cursor-is-now-grok-build
- Overview: https://docs.grok.com/build
- Quickstart: https://docs.grok.com/build/agents-window/get-started/quickstart
- First project: https://docs.grok.com/build/agents-window/help/getting-started/first-project
- Agent and checkpoints: https://docs.grok.com/build/agents-window/agent/overview
- Terminal tool: https://docs.grok.com/build/overview
- Run modes: https://docs.grok.com/build/agents-window/agent/security/run-modes
- Privacy: https://docs.grok.com/build/agents-window/help/security-and-privacy/privacy
- Grok Build models and pricing: https://docs.grok.com/build/agents-window/models-and-pricing
- The X Subscription: https://docs.grok.com/x-subscription/pricing
- Plan features: https://grok.com/pricing
- What changes for existing users: https://www.techrepublic.com/article/news-cursor-grok-build-changes-existing-users/
- Cursor and Grok Build guide: https://neurohive.io/en/guides/cursor-ai-grok-build-guide/
- Setup: https://code.claude.com/docs/en/setup
- Permission modes: https://code.claude.com/docs/en/permission-modes
- Pricing: https://claude.com/pricing
- Pricing: https://learn.chatgpt.com/docs/pricing
- Permission modes: https://learn.chatgpt.com/docs/permission-modes

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. Facts checked December 26, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/grok/grok-build/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

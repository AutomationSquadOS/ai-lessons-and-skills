# Get started with AI coding

**Lesson page:** [automationsquad.ai/learn/ai-for-developers/getting-started/](https://automationsquad.ai/learn/ai-for-developers/getting-started/)  
**Course:** [AI for software developers](../README.md), lesson 1

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to choose between a chat, an editor assistant and an agent.

**Have ready:** a small repo you know well, with a clean commit.

## Match the tool to how much you can check

The more it does on its own, the more you have to review. So start where checking is quick. In Stack Overflow's 2026 survey, two thirds of developers used AI assistants or agents. Hardly any trusted them with a big decision.

| Tool | Best for | What you check |
| --- | --- | --- |
| Chat | Explaining an error, weighing two designs | The reasoning |
| Editor assistant | The next few lines | Each line as it lands |
| Agent | A change across many files, with tests | The whole diff |

## Steps

1. **Start with reading, not writing.** Ask it to explain code you already understand. See where it's wrong.
2. **Send the request below.** Use a file with no secrets in it.
3. **Then one small change.** On a branch, with a test.
4. **Ready for an agent?.** [Set up Claude Code](https://automationsquad.ai/learn/claude-code/set-up-claude-code/) shows one way, step by step.

## Prompt: Explain this code back to me

Pick a file you know. You're testing it.

```text
Explain this file to a developer who joined today. Don't change anything. [paste or name the file]

1. What it's for, in one line
2. What calls it, and what it calls. If you can't see that, say so
3. The path of one normal request, step by step
4. Three things that would surprise a newcomer, with line numbers
5. What happens with empty input, a timeout, or two calls at once
6. What you're guessing about, and which file would settle it

No praise and no rewrite.
```

## How to tell it worked

- You caught at least one wrong guess.
- It told you what it couldn't see.
- You know which tool fits your next task.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened. We gave it a 20-line file with a hidden mistake: two refunds could add up to more than the order. It found it.

```text
What it's for: gets and caches orders, records refunds in the database, and sends refund emails.

What calls it: "Not visible in this file."

Three surprises:
1. Lines 15-16: an order can be refunded beyond its value. The cap checks the order total, not what's left. Two $80 refunds on a $100 order both pass.
2. Lines 4, 7-9 and 16: cached orders never expire, and refund() changes the cached copy.
3. Line 18: the email isn't awaited, so it can fail without anyone knowing.

Two calls at once: one refund can overwrite the other. Nothing locks the order.

Still guessing: whether saves are atomic. db.js would settle it.
```

## If you get stuck

It described code that isn't there? It couldn't see the file. Paste it, or open the tool inside the repo.

## More, when you need it

### Will AI take junior jobs?

Nobody can promise you either way. What you can do is be the person who can tell if the code is right. That comes from reading code, breaking it and fixing it, so keep some work you do by hand.

### How do I learn without letting it do everything?

Ask for hints, not answers.

```text
I'm learning [topic] by building [thing]. Act as a patient senior developer.
Don't write code for me. When I'm stuck, ask what I expected and what happened. Then give the smallest hint. After three hints, show an example that isn't my problem.
Here's where I am: [paste]
```

## Sources

- Stack Overflow survey, October 2026: https://stackoverflow.co/company/press/archive/stack-overflow-annual-developer-survey-ai-trust-conditional/

This course was written with AI help, using Claude, which Anthropic makes. Anthropic also makes Claude Code, so weigh our links to it with that in mind. The facts come from Stack Overflow, Veracode, GitGuardian, GitHub, Anthropic and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. Your company's security rules win.

---

This course was written with AI help, using Claude, which Anthropic makes. Anthropic also makes Claude Code, so weigh our links to it with that in mind. The facts come from Stack Overflow, Veracode, GitGuardian, GitHub, Anthropic and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. Your company's security rules win. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-developers/getting-started/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

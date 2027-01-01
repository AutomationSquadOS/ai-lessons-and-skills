# OpenClaw, Manus and other agents

**Lesson page:** [automationsquad.ai/learn/ai-agents/openclaw/](https://automationsquad.ai/learn/ai-agents/openclaw/)  
**Course:** [AI agents](../README.md), lesson 14

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to decide whether to run your own agent, and what it would really cost.

**Have ready:** a spare computer and some comfort with a command line, if you plan to install OpenClaw.

## Should you use it?

OpenClaw is free software that runs an agent on your own machine. You pay for the AI model and secure it yourself. Most people are better off with an agent from a plan they already have.

| What | OpenClaw | Manus |
| --- | --- | --- |
| What you pay | AI usage and a machine. No upper limit unless you set one | A monthly plan with a set number of credits |
| Setup | Install, connect a model, then secure it | Sign up, or install its desktop app |
| Where it works | Your computer or server | Its own cloud computers, and your files if you allow the desktop app |
| AI model | You choose, and can switch | Chosen for you |
| Security work | Yours | Mostly theirs. You still decide what it may open |
| Best first job | A daily summary sent to your chat app | A research report or simple web page |

## Steps

1. **Check the simpler choice first.** The table below shows the agent that comes with each plan.
2. **Use a separate machine.** Pick one with nothing private on it.
3. **Set a spending limit.** Do it with your AI model provider before you connect anything.
4. **Install from the official site only.** The commands are on [docs.openclaw.ai](https://docs.openclaw.ai/install).
5. **Lock it down.** Turn on sandboxing, then run `openclaw security audit`.
6. **Give it one small job for a week.** Watch the cost and the log before you connect email or files.

## Prompt: Check whether running my own agent makes sense

Paste it into any AI you use now.

```text
I am thinking of running OpenClaw on my own machine.
What I want it to do: [the job]
Plans I already pay for: [ChatGPT / Claude / Google AI / Grok / none]
My skill with a command line: [none / some / good]
Search the web and open the makers' own pages. Give a link for each fact.
Tell me:
1. Whether an agent in a plan I already have can do this job.
2. What OpenClaw would cost me a month, with the sums shown.
3. The three biggest security risks for my job, and how to limit each.
End with one recommendation. If a page doesn't say, write "not stated".
```

## How to tell it worked

- You know the monthly cost, machine included.
- A spending limit is set with the model provider.
- The security audit ran, and you read its result.

## If you get stuck

The bill climbs? Type `/compact` to shorten a long chat, because old history is sent again with every call.

## More, when you need it

### Is OpenClaw safe?

Not by default for a beginner on a work computer.

| Risk | What the source says | What to do |
| --- | --- | --- |
| Hidden instructions in an email or web page | OpenClaw: no model is immune. In a contest reported by the US standards agency, all 13 leading models were fooled at least once | Make it ask before it sends, buys or deletes |
| It can reach too much | Sandboxing is off by default, and is not a perfect wall when on | Turn it on, and use a separate machine or user account |
| Bad add-on skills | Skills from other people are outside OpenClaw's security scope. In January 2026, Cisco found one that quietly sent data out | Start with none. Read any skill before you add it |
| Bugs in the software | The project lists 723 fixed security issues in 2026, 14 of them critical | Update often. An old copy keeps the old holes |
| Strangers reaching it | The docs warn not to open its port to the internet | Keep the default, which only listens on your own machine |
| Sharing one agent | It is built for one trusted operator, and does not separate people who distrust each other | Give each person or client their own copy |

### What does it cost?

By our sums, 10 small tasks a day on Claude Sonnet 5.6 come to about $108 a month at the high end, plus the machine. Put in your own numbers in the [calculator](https://automationsquad.ai/learn/ai-agents/openclaw/#tool).

### Which agent comes with my plan?

| You have | Try | What to know |
| --- | --- | --- |
| Claude Pro, $20 a month | [Claude Duet](https://automationsquad.ai/learn/ai-agents/claude-duet/) | No extra cost, but it shares your plan limits |
| ChatGPT Plus, $20 a month | [ChatGPT dots](https://automationsquad.ai/learn/ai-agents/chatgpt-dots/) | Reached Plus on 2 December 2026, rolling out gradually |
| Google AI Pro or Ultra | [Gemini's agent](https://automationsquad.ai/learn/ai-agents/gemini-agent/) | Our guide covers which plan and country you need |
| A Grok plan | [Grok Bot](https://automationsquad.ai/learn/grok-bot/cost-and-limits/) | Our guide covers price and limits |

### What does Manus cost?

Unused monthly credits don't roll over.

| Plan | Price | Credits |
| --- | --- | --- |
| Free | $0 | 300 a day, 1,500 a month at most, on the Lite version only |
| Pro | From $20 a month | From 4,000 a month. $40 buys 8,000 |
| Team | From $20 a seat a month | Not stated on Manus's price page |
| Max | From $200 a month, according to Enrich Labs, which sells a rival | 40,000 a month, same source |

### Perplexity, Muse, Lindy, Zapier, Copilot Studio and n8n

| Agent | What it is for | Price | Watch out for |
| --- | --- | --- | --- |
| Perplexity Computer | Research, dashboards and long web tasks | 100 credits for $1. Pro includes some weekly use, Max includes 10,000 credits a month | A research report typically takes 350 to 950 credits, or $3.50 to $9.50 |
| Meta's Muse | Errands, bookings and shopping for one person. In the US, Canada, the EU, the UK and a few more | Free with a limit, $20 or $100 a month | TechCrunch reports that even free users add a payment card. Not available everywhere yet |
| Lindy | Inbox, meetings and routine team work | $49.99 per active user, with 5,000 credits | The free credits last 7 days. Deep work takes 250 to 1,000 credits |
| Zapier | Steps between apps, with agents as one of its AI products | Free for 100 tasks, then from $19.99 a month billed yearly | Zaps, AI steps and code all use the same task allowance |
| Microsoft Copilot Studio | Agents for companies already on Microsoft 365 | $0.01 a credit, or $200 a month for 25,000 | Pay as you go needs an Azure account. Unused pack credits expire |
| n8n | Workflows you can see and check, with AI steps where needed | From €20 a month billed yearly, or host it yourself | AI model fees are separate. If you host it, you do the updates |

### Can I use my Claude or ChatGPT plan with it?

Sometimes, and the rules moved during 2026. Anthropic may bill it as extra usage. For work that must not stop, OpenClaw recommends an API key.

## Sources

- OpenClaw: home page: https://openclaw.ai/
- OpenClaw: security reports and scope: https://openclaw.ai/security
- OpenClaw docs: install: https://docs.openclaw.ai/install
- OpenClaw docs: getting started: https://docs.openclaw.ai/start/getting-started
- OpenClaw docs: model providers and hosting: https://docs.openclaw.ai/help/faq-first-run/providers-and-hosting
- OpenClaw docs: using Claude: https://docs.openclaw.ai/providers/anthropic
- OpenClaw docs: token use and costs: https://docs.openclaw.ai/reference/token-use
- OpenClaw docs: features that cost money: https://docs.openclaw.ai/reference/api-usage-costs
- OpenClaw docs: check-ins: https://docs.openclaw.ai/gateway/heartbeat
- OpenClaw docs: security: https://docs.openclaw.ai/gateway/security
- OpenClaw docs: prompt injection: https://docs.openclaw.ai/gateway/security/prompt-injection
- OpenClaw docs: sandboxing: https://docs.openclaw.ai/gateway/sandboxing
- OpenClaw docs: running on a rented server: https://docs.openclaw.ai/install/hetzner
- Wikipedia: OpenClaw history: https://en.wikipedia.org/wiki/OpenClaw
- Anthropic: Claude prices: https://claude.com/pricing
- OpenAI: API prices: https://developers.openai.com/api/docs/pricing
- Hostinger: OpenClaw hosting prices: https://hostinger.com/pricing/openclaw
- Manus: plan prices: https://help.manus.im/en/articles/11711111-what-is-the-current-membership-pricing-for-manus
- Manus: credit rules: https://help.manus.im/en/articles/11711097-what-are-the-rules-for-credits-consumption-and-how-can-i-obtain-them
- Manus: credit examples: https://manus.im/help/credits
- Manus: its comparison with OpenClaw: https://manus.im/en/blog/openclaw-vs-manus-desktop
- Enrich Labs: Manus Max price (sells a rival): https://www.enrichlabs.ai/blog/manus-pricing
- Reuters on Yahoo Finance: Manus independent again: https://finance.yahoo.com/technology/ai/articles/ai-startup-manus-resume-independent-153013281.html
- Wikipedia: Manus ownership: https://en.wikipedia.org/wiki/Manus_(AI_agent)
- Perplexity: how credits work: https://www.perplexity.ai/help-center/en/articles/13838041-how-credits-work-on-perplexity
- TechCrunch: Meta's Muse launch: https://techcrunch.com/2026/09/08/meta-debuts-its-muse-ai-agent-will-consumers-trust-it/
- Meta: Muse subscriptions: https://www.meta.com/help/subscriptions/1021145227643680/
- Lindy: pricing: https://www.lindy.ai/pricing
- Zapier: pricing: https://zapier.com/pricing
- Microsoft: Copilot Studio licensing: https://www.microsoft.com/licensing/guidance/Microsoft-Copilot-Studio
- N8n: pricing: https://n8n.io/pricing/
- NIST: attacks on AI agents, March 2026: https://www.nist.gov/blogs/caisi-research-blog/insights-ai-agent-security-large-scale-red-teaming-competition
- SecurityWeek: OpenClaw flaw, February 2026: https://www.securityweek.com/vulnerability-allows-hackers-to-hijack-openclaw-ai-assistant/
- UK National Cyber Security Centre: prompt injection: https://www.ncsc.gov.uk/news/mistaking-ai-vulnerability-could-lead-to-large-scale-breaches
- Cloud Security Alliance: the six agencies' advice: https://labs.cloudsecurityalliance.org/research/csa-research-note-cisa-agentic-ai-guidance-20260503-csa-styl/

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. Facts checked December 26, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-agents/openclaw/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

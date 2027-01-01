# AI in an IT shop, job by job

**Lesson page:** [automationsquad.ai/learn/ai-for-msps/getting-started/](https://automationsquad.ai/learn/ai-for-msps/getting-started/)  
**Course:** [AI for MSPs and IT support](../README.md), lesson 1

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to pick the first job to give AI, and the ones it must not touch.

**Have ready:** a count of last week's tickets by type.

## Start with words, not with buttons

Nerdio asked 153 MSPs in summer 2026. 32% had AI in their own work, and only 12% could show it made them faster. So don't buy six tools. Start where the work is writing: replies, notes, reports, plans. AI is good at that, and a tech can check it in a minute. Don't start by letting it press buttons on a client's server.

| The job | What AI is good for | Where to go |
| --- | --- | --- |
| Tickets | A clear reply in plain words | [Ticket replies](https://automationsquad.ai/learn/ai-for-msps/ticket-replies/) |
| Scam emails | A second look at a strange message | [Phishing examples](https://automationsquad.ai/learn/ai-for-msps/phishing-email-examples/) |
| After an outage | Turning notes into a report | [Root cause analysis](https://automationsquad.ai/learn/ai-for-msps/root-cause-analysis/) |
| Promises | Finding the ones you can't keep | [Service agreement](https://automationsquad.ai/learn/ai-for-msps/sla-template/) |
| A break-in | Playing the bad day, before it comes | [Incident plan](https://automationsquad.ai/learn/ai-for-msps/incident-response-plan/) |
| Backups | Asking what you forgot | [Recovery plan](https://automationsquad.ai/learn/ai-for-msps/disaster-recovery-plan/) |
| Somebody leaves | A list for that one person | [Offboarding](https://automationsquad.ai/learn/ai-for-msps/employee-offboarding/) |
| Know-how | Your head, on paper | [Help articles](https://automationsquad.ai/learn/ai-for-msps/it-documentation/) |
| Client meetings | Three decisions, not forty charts | [Review meeting](https://automationsquad.ai/learn/ai-for-msps/qbr-template/) |
| Price | Nothing. The calculator does it | [Pricing](https://automationsquad.ai/learn/ai-for-msps/msp-pricing/) |

## Steps

1. **Count last week's tickets by type.** Passwords, printers, new people. Ten types are enough.
2. **Send the request below.** In an app your company pays for. Counts only, no client names.
3. **Pick one job.** Boring, often, easy to check.
4. **Time it for two weeks.** Before and after. That puts you ahead of most.

## Prompt: Find the first job to give to AI

Type counts and minutes. Leave out clients and people.

```text
I run IT support for [number] people at [number] clients, with [number] techs. Help me pick ONE first job for AI. I'd like a boring one.

Last week's tickets, by type, with a guess at the minutes each:
- [password resets: 31, 6 minutes]
- [new employee setup: 4, 90 minutes]
- [add yours]
Other work that eats time: [reports, documentation, meetings]
Tools we already pay for: [list]

1. Put each job in one of three groups: writing AI can draft, looking things up, or changing something on a client's system
2. From the first group only, pick the best three. Show: how often, how long, how a tech would check it, and what happens if it's wrong
3. Recommend one. Say why, in two sentences
4. Tell me what to measure for two weeks, and what result would mean "stop"
5. List anything where a normal script or a setting would beat AI

Rules: don't name products I didn't list. Don't promise a percentage. If my numbers are too thin to tell, say so and ask for one more.
```

## How to tell it worked

- You picked one job, not five.
- A tech can check the answer in a minute.
- You wrote down how long it takes today.

An example written by Automation Squad, not a real result:

```text
BEST FIRST JOB: the note at the end of each ticket.
About 140 a week, 3 minutes each. The tech was there, so they'll see a mistake at once.

MEASURE
Minutes per note, and how many a colleague could follow without asking.
STOP if techs rewrite more than half.

DON'T USE AI FOR
Password resets. Let people reset their own, in the tool you already have.
```

## If you get stuck

Everything feels urgent? Start with the notes at the end of each ticket. Nobody likes writing them, and everybody needs them later.

## More, when you need it

### Can AI answer tickets by itself?

Some tools do. Start with drafts a person sends. Let it answer alone only for things that can't hurt: how to add a printer, where the form is. Never for passwords, access or money.

### What do clients ask us about AI?

In Kaseya's 2026 report, 48% of MSPs put AI and automation as the top thing clients need. Most clients want to know one thing first: what may our people type in it? Give them [a one-page policy](https://automationsquad.ai/learn/ai-for-government/ai-policy/). It works for an office of ten too.

### I'm the only IT person here

Then this course is for you as well. Read "client" as "department". Start with [help articles](https://automationsquad.ai/learn/ai-for-msps/it-documentation/), so you can take a day off.

## Sources

- Nerdio: survey of 153 MSPs, October 2026: https://getnerdio.com/press/32-of-managed-service-providers-have-adopted-ai-but-only-12-can-show-its-paying-off/
- Kaseya: 2026 State of the MSP: https://www.kaseya.com/press-release/ai-emerges-as-the-key-to-scaling-msp-operations-as-growth-gets-harder/

This course was written with AI help, using Claude, which Anthropic makes. The facts come from CISA, NIST, Microsoft, Google, Nerdio, Kaseya and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, Fernhill IT is invented, and the prompts have not been run. It isn't legal or insurance advice.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from CISA, NIST, Microsoft, Google, Nerdio, Kaseya and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, Fernhill IT is invented, and the prompts have not been run. It isn't legal or insurance advice. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-msps/getting-started/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

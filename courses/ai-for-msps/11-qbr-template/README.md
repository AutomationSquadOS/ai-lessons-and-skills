# The review meeting they don't cancel

**Lesson page:** [automationsquad.ai/learn/ai-for-msps/qbr-template/](https://automationsquad.ai/learn/ai-for-msps/qbr-template/)  
**Course:** [AI for MSPs and IT support](../README.md), lesson 11

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to run a quarterly business review with three decisions in it.

**Have ready:** one client's last three months.

## They don't care about 412 tickets

You show patch numbers. They look at their phone. IRONSCALES, a security company, says it straight: ticket counts and uptime are true, but nobody decides anything because of them. Show three risks in money and hours instead, and ask for three decisions. Half an hour.

| Minutes | What |
| --- | --- |
| 5 | What's changing in your business? Let them talk |
| 5 | What we said last time, and what we did |
| 10 | Three risks, in your words, not ours |
| 8 | Three decisions: yes, no, later |
| 2 | Who does what by when |

## Steps

1. **Ask two questions a week before.** "Hiring? Moving? Anything that annoyed you?"
2. **Pull the quarter's tickets.** Look for the same thing over and over.
3. **Send the request below.** Counts and types. No names.
4. **Fill in the [review page](https://automationsquad.ai/learn-files/ai-for-msps/qbr.md).** One page. Numbers go on the back.
5. **Send the decisions the same day.** Include the "no". You may need it later.

## Prompt: Turn our ticket report into three decisions

No client name. Say what kind of business it is.

```text
Help me get ready for a quarterly review with a client. The owner has 30 minutes and doesn't care about IT.

The business: [type], [number] people. Coming up for them: [hiring, moving, busy season]
Tickets this quarter by type, with last quarter next to it: [paste counts]
Outages: [what, how long]
Old or ending soon: [computers, software, contracts, with dates]
What they said no to before: [list]

1. Find what this is REALLY about. What keeps coming back, and what does it cost them in hours? Show the sum. Use only my counts
2. Write three risks. One sentence each, in the owner's words. No letters like MFA or EDR. What would happen on a normal Tuesday?
3. Turn them into three decisions: what, what it costs [PRICE], what happens if they wait
4. Be fair: say which one can wait
5. One question to ask that isn't about IT
6. One thing we should say sorry for

Don't scare them. Don't make up a number about other companies. If the quarter was simply good, say so, and make the meeting shorter.
```

## How to tell it worked

- The client talked more than you.
- You left with three answers.
- You said out loud what can wait.

An example written by Automation Squad, not a real result:

```text
WHAT IT'S REALLY ABOUT
31 tickets were the same Wi-Fi spot near the workshop. About 20 minutes each: over 10 hours of somebody standing around.

RISK, IN THEIR WORDS
"If the office laptop is stolen, a stranger can read the payroll."

DECISION
Lock the nine laptops so only you can read them. [PRICE]. If you wait: nothing changes until one goes missing.

CAN WAIT: the new server. It has two years left.
```

## If you get stuck

They keep cancelling? Send the one page and ask for ten minutes on the phone. Or do it twice a year. "Quarterly" isn't a law.

## More, when you need it

### How do I show what we're worth?

With things that stopped happening. "Last spring the Wi-Fi cost you ten hours. This spring, none."

### They say no to something important

Write it down: what you advised, the date, and "not now". Send it in the same-day email. It's polite, and it protects you both.

### Can AI make the slides?

It can, but one printed page does better here. If they want slides, make four: last time, risks, decisions, who does what.

## Sources

- IRONSCALES: MSP reviews are turning into risk talks: https://ironscales.com/blog/msp-qbrs-are-shifting-to-risk-reviews-and-perspective-is-key

This course was written with AI help, using Claude, which Anthropic makes. The facts come from CISA, NIST, Microsoft, Google, Nerdio, Kaseya and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, Fernhill IT is invented, and the prompts have not been run. It isn't legal or insurance advice.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from CISA, NIST, Microsoft, Google, Nerdio, Kaseya and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, Fernhill IT is invented, and the prompts have not been run. It isn't legal or insurance advice. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-msps/qbr-template/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

# How many months are left?

**Lesson page:** [automationsquad.ai/learn/ai-for-startups/runway/](https://automationsquad.ai/learn/ai-for-startups/runway/)  
**Course:** [AI for startups](../README.md), lesson 9

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to see the month the money runs out, and if growth saves you first.

**Have ready:** your bank balance and last month's costs.

## Default alive or default dead?

Paul Graham's question for founders: if costs stay the same and sales keep growing like they have, do you break even before the money runs out? If yes, you're default alive. If no, you need to know now, not in month ten.

| Word | What it means |
| --- | --- |
| Gross burn | Everything you spend in a month |
| Net burn | What you spend minus what customers pay you |
| Runway | Cash ÷ net burn = months left |

## Steps

1. **Open your bank, not your memory.** Add up three months and take the middle one.
2. **Fill in the calculator.** It's [on this page](https://automationsquad.ai/learn/ai-for-startups/runway/#tool).
3. **Put the months in the [runway sheet](https://automationsquad.ai/learn-files/ai-for-startups/runway-sheet.csv).** It carries 18 months of cash forward.
4. **Pick a date to act.** A first raise takes about 6 to 12 weeks. Add time for it going badly.
5. **Send the request below each month.** To your investors, or to yourself if you have none.

## Prompt: Write this month's update from my numbers

For investors, advisors or just the two of you.

```text
Write a short monthly update for [investors, advisors, us]. Use only my numbers. Don't do any math.

Month: [ ]
Cash in the bank: $[ ]
Net burn this month: $[ ]
Months left: [ ]
Revenue: $[ ], last month $[ ]
The one number we watch: [name], [this month], [last month]
Went well: [ ]
Went badly: [ ]
What we learned from customers: [ ]
What we need help with: [ ]

Use this order:
1. One sentence: how it's going
2. The numbers, same ones every month, with last month beside them
3. ASKS: up to three. Each one names a person, company or skill, so it's easy to say yes
4. Good, bad, learned. Two lines each. Bad comes with what we're doing about it

Under 250 words. No "excited", "thrilled" or "crushing it". If bad is empty, ask me what I left out.

Then, for me only: does any number look odd next to last month?
```

## How to tell it worked

- You can say the month the money runs out.
- The bad news is in the update.
- Each ask is something a person could do today.

An example written by Automation Squad, not a real result:

```text
March: three clinics are using it, one left.

Cash $165,000. Net burn $15,000. 11 months left.
Revenue $3,200, was $3,000. Slots filled: 31, was 22.

ASKS
- Do you know anyone at a booking software company? We need to ask about plugging in.

Good: first clinic asked to pay for a year.
Bad: one clinic left because owners thought the text was spam. We now send it from the clinic's own number.
Learned: the owner buys it, not the front desk.
```

## If you get stuck

Under six months? Stop adding features. Cut a cost this week, and talk to your investors before they ask.

## More, when you need it

### How much runway should I have?

Count backward. If a raise takes three months and could fail once, start with at least nine left. Some of that is our own caution, so ask founders near you what it took them.

### What growth number should I use?

What really happened in the last three months, not the plan. With five customers, one more is 20% growth, and that won't last.

### What goes at the top of an update?

The numbers, then what you need. Aaron Harris of Y Combinator says to put the asks near the top and keep the story at the bottom, short.

## Sources

- Paul Graham: default alive or default dead?: https://paulgraham.com/aord.html
- Visible: YC's tips on investor updates: https://visible.vc/blog/tips-from-yc-using-asks-metrics-and-a-recap-to-power-your-investor-updates/
- DocSend: how long a first raise takes: https://www.docsend.com/blog/what-to-include-when-building-your-pre-seed-pitch-deck

This course was written with AI help, using Claude, which Anthropic makes. The facts come from Y Combinator, Carta, CB Insights, DocSend, the IRS, the companies' own credit pages and the other sources listed at the end of each lesson. The prompts and examples are ours, the startup in them is invented, and the prompts have not been run. It isn't legal, tax or investment advice. Have a startup lawyer read anything about shares before you sign.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from Y Combinator, Carta, CB Insights, DocSend, the IRS, the companies' own credit pages and the other sources listed at the end of each lesson. The prompts and examples are ours, the startup in them is invented, and the prompts have not been run. It isn't legal, tax or investment advice. Have a startup lawyer read anything about shares before you sign. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-startups/runway/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

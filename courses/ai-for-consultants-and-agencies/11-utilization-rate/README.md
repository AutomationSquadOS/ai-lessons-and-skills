# Is the team making money?

**Lesson page:** [automationsquad.ai/learn/ai-for-consultants-and-agencies/utilization-rate/](https://automationsquad.ai/learn/ai-for-consultants-and-agencies/utilization-rate/)  
**Course:** [AI for consultants and agencies](../README.md), lesson 11

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to know how many hours must be paid hours to break even.

**Have ready:** last week's hours, and what the team costs in a week.

## Busy isn't the same as paid

Your utilization rate is the share of your hours that a client pays for. 142 paid hours out of 240 is 59%. Nobody gets to 100%, and nobody should. Across 509 service firms, SPI Research found about 68% in 2025, and 75% at the best ones. More useful than any average is your own break-even point. [The calculator](https://automationsquad.ai/learn/ai-for-consultants-and-agencies/utilization-rate/#tool) shows both.

- **Paid hours** are hours on an invoice. Free extras don't count.
- **Hours you have** is people times the hours they work.
- **Too low** means not enough work, or too many favors.
- **Too high** means nobody is selling, learning or resting.

## Steps

1. **Log one honest week.** The [team hours sheet](https://automationsquad.ai/learn-files/ai-for-consultants-and-agencies/team-hours.csv) adds it up for each person.
2. **Put it in the calculator.** It's [on this page](https://automationsquad.ai/learn/ai-for-consultants-and-agencies/utilization-rate/#tool).
3. **Look at break-even first.** Under it, you paid to work that week.
4. **Find the biggest pile of unpaid hours.** Meetings? Fixes? [Extras](https://automationsquad.ai/learn/ai-for-consultants-and-agencies/scope-creep/)?
5. **Send the request below.** To pick one thing to change.

## Prompt: Where did our unpaid hours go?

Use letters, not names.

```text
Help me see where our unpaid hours go. I've done the sums already, so use my numbers and don't redo them.

What we do: [one sentence]
People, as letters: [A, B, C ...] and their jobs
Utilization this week, and the week we break even: [from the calculator]
Unpaid hours last week, by person and by kind:
[paste from the sheet: meetings, sales, fixing, free extras, admin, learning]

Give me:
1. The three biggest piles, in order, with hours
2. For each: is it an investment (sales, learning), a cost we need (admin), or a leak (fixing our own mistakes, free extras, meetings nobody needs)? If you can't tell, ask me
3. ONE change for next week. Small, with a name on it, and how we'd see it in next week's sheet
4. One thing I should NOT cut, and why

One week is a small sample. Say what you'd want to see for three more weeks before I change anything big.

Don't rank the people. Don't suggest that anybody works longer.
```

## How to tell it worked

- You know your break-even number by heart.
- One leak has a name and a fix.
- Nobody's job was judged on one week.

An example written by Automation Squad, not a real result:

```text
1. Free extras: 22 hours. LEAK
2. Team meetings: 18 hours. Part leak. Six people, three hours each
3. Sales calls: 14 hours. INVESTMENT

ONE CHANGE: Dana sends a change order for every extra from Monday. Look for "free extras" under 10 next week.

DON'T CUT: sales. It's what fills May.

Before anything big: was last week normal? You launched a site.
```

## If you get stuck

People hate timesheets? Ask for half-hour blocks and six kinds of work. Tell them what you do with it. Then do it.

## More, when you need it

### What's a good utilization rate?

It depends on the job. Somebody who designs all day can be at 75% or more. An owner who sells can be at 30% and doing great. SPI Research's average for 2025 was 67.6%, and it counts a year as 2,000 hours.

### How do I count billable hours?

Write them down the same day, by client. Round the same way every time. And log the extras too, as unpaid. They're the ones you need to see.

### AI cut our hours. Now it looks worse

Then hours are the wrong thing to sell. Look at money per project, and read [your rate](https://automationsquad.ai/learn/ai-for-consultants-and-agencies/consulting-rate/) again.

## Sources

- SPI Research: professional services benchmarks for 2025: https://spiresearch.com/professional-services-benchmarks/

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the US Copyright Office, the IRS, the FTC, SPI Research, the World Federation of Advertisers, Audience Audit and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, the companies in them are invented, and the prompts have not been run. It isn't legal or tax advice. Have a lawyer read any agreement before you sign it.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the US Copyright Office, the IRS, the FTC, SPI Research, the World Federation of Advertisers, Audience Audit and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, the companies in them are invented, and the prompts have not been run. It isn't legal or tax advice. Have a lawyer read any agreement before you sign it. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-consultants-and-agencies/utilization-rate/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

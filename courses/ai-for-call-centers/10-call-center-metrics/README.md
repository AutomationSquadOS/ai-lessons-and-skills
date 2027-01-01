# The four numbers that matter

**Lesson page:** [automationsquad.ai/learn/ai-for-call-centers/call-center-metrics/](https://automationsquad.ai/learn/ai-for-call-centers/call-center-metrics/)  
**Course:** [AI for call centers](../README.md), lesson 10

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to read your phone report and know what to fix.

**Have ready:** last week's phone report.

## Solved the first time beats fast

Push people to be quick and they'll be quick. Then the same caller rings again tomorrow. So watch speed and fixing together. Here are four numbers, and what the averages were when SQM Group measured them across North American call centers.

| Number | In plain words | Average (2021) |
| --- | --- | --- |
| First call resolution (FCR) | Solved, and they didn't have to call again | 72% |
| Average handle time (AHT) | Talk, hold and notes | About 7 minutes |
| Service level | How many got answered in time | 66% within 30 seconds |
| Cost per call | Team cost ÷ calls answered | $8.60 |

## Steps

1. **Get last week's totals.** Calls, minutes, notes time, solved, cost.
2. **Put them in the calculator.** It's [on this page](https://automationsquad.ai/learn/ai-for-call-centers/call-center-metrics/#tool).
3. **Keep the [weekly sheet](https://automationsquad.ai/learn-files/ai-for-call-centers/call-metrics.csv).** One row a week. Six weeks shows more than one average.
4. **Send the request below.** To turn numbers into one thing to fix.

## Prompt: Tell me what changed on the phones

Paste the sheet. The sums are already done.

```text
Here are our weekly phone numbers. Explain them to somebody who doesn't work on the phones. The sums are done, so don't change them.

[paste 4 to 8 weeks from the sheet]

What happened in those weeks: [new people, a sale, a broken website, a holiday, "don't know"]

Give me:
1. Three sentences: better, worse, or the same, with the numbers
2. Any two numbers that moved in opposite ways, like calls got shorter and fewer were solved. Say what that may mean
3. Two possible reasons for the biggest change. Mark each as "you told me" or "my guess"
4. What to look at to find out which one is true
5. ONE thing to fix next week, and who could do it

Don't compare us to other companies. Don't blame a person. If it's only one week, say it may be nothing.
```

## How to tell it worked

- It didn't change a number.
- Guesses are marked as guesses.
- You have one thing to fix, not five.

An example written by Automation Squad, not a real result:

```text
Worse. Calls got shorter, 6:50 to 6:06, but solved the first time fell from 76% to 70%. So more people are calling twice.

Possible reasons:
- Three new people started (you told me)
- The new "under 6 minutes" goal (my guess)

Find out: compare the new people with everybody else.

Fix next week: take the 6-minute goal off the wall for a week and see.
```

## If you get stuck

No idea how many were solved? Count who called back within seven days. It's not perfect, and it's honest.

## More, when you need it

### What's a good first call resolution rate?

SQM Group calls 70% to 79% good. Only about 5% of the call centers it measured got to 80% or more in 2022. Watch your own line more than theirs, because everybody counts it in a different way.

### What's a good handle time?

Whatever it takes to fix it. A bank and a pizza place shouldn't match. Use it to [plan people](https://automationsquad.ai/learn/ai-for-call-centers/staffing/), not to rush them.

### What does one extra percent do?

SQM Group says each 1% more solved the first time lifts customer satisfaction by about 1% and cuts running costs by about 1%. They sell surveys on this, so take it as a hint.

## Sources

- SQM Group: call center numbers, 2021 (PDF): https://www.sqmgroup.com/pdf/SQMOperationalDataFindings.pdf
- SQM Group: what is a good first call resolution rate?: https://www.sqmgroup.com/resources/library/blog/what-good-first-call-resolution-rate

This course was written with AI help, using Claude, which Anthropic makes. The facts come from Gartner, the FCC, the PCI Security Standards Council, SQM Group, the US Bureau of Labor Statistics and the other sources listed at the end of each lesson. The prompts and examples are ours, the company in them is invented, and the prompts have not been run. It isn't legal advice. Check your state's rules on recording and AI calls before you switch anything on.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from Gartner, the FCC, the PCI Security Standards Council, SQM Group, the US Bureau of Labor Statistics and the other sources listed at the end of each lesson. The prompts and examples are ours, the company in them is invented, and the prompts have not been run. It isn't legal advice. Check your state's rules on recording and AI calls before you switch anything on. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-call-centers/call-center-metrics/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

# Explain a variance

**Lesson page:** [automationsquad.ai/learn/ai-for-finance/variances/](https://automationsquad.ai/learn/ai-for-finance/variances/)  
**Course:** [AI for finance](../README.md), lesson 3

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to find the few lines that matter and say why they moved in one sentence each.

**Have ready:** budget and actuals for one department.

## What moved, why, and will it happen again?

"Travel was over by $12,000 due to higher travel spend" says nothing. "Two people flew to Denver to fix the outage. It won't repeat" does. The math finds the line. Only a person can find the reason.

## Steps

1. **Paste the lines into the calculator.** It's [on this page](https://automationsquad.ai/learn/ai-for-finance/variances/#tool). It sorts them by dollars and works in your browser.
2. **Pick your cut-off.** Such as over $5,000 and over 5%. Leave the small ones alone.
3. **Ask the owner of each line.** One question: what happened?
4. **Send the request below.** Your reasons, tidied up.

## Prompt: Turn my reasons into short notes

Use an approved tool for real figures, or round and rename them.

```text
Write variance notes for a manager who has two minutes.

For each line I'll give you: account, budget, actual, what happened, and one-off or ongoing.
[paste]

For each, one sentence of at most 25 words: what moved, the real cause, and what it means for the rest of the year.

Rules:
- Use only my causes. If I didn't give one, write [ASK: who?]
- Never write "due to higher spend" or "timing" without saying what and when
- Say "over" or "under", not "favorable" or "unfavorable"
- Don't work out new numbers. If mine don't add up, tell me

Then write three lines for the top: the biggest thing, what's one-off, and what we should do.
```

## How to tell it worked

- Every note has a cause a person told you.
- You can tell one-offs from trends.
- There are five notes, not fifty.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened. We planted one mistake: a line that was under budget but labeled over. It caught it.

```text
Biggest item: Travel is over budget because the October sales conference moved to September.
One-offs: travel and the unfilled temp roles.
Action: look at the ongoing software cost, and find out why freight is over.

- Travel: over, because the sales conference moved from October to September.
- Software: over, after adding 25 seats in August. The extra cost will go on all year.
- Temp staff: under, because two roles aren't filled yet.
- Freight: over. [ASK: who?]

"Temp staff is $11,000 under, not over, budget based on your figures."
```

## If you get stuck

Nobody knows why it moved? Look at the invoices, not the summary. It's often one bill.

## More, when you need it

### Split a sales variance into price and volume

Let Excel do it. Ask for the formulas.

```text
Give me Excel formulas that split a sales variance into price and volume.
Columns: A product, B budget units, C budget price, D actual units, E actual price. Data starts in row 2.
Volume effect = (actual units − budget units) × budget price. Price effect = (actual price − budget price) × actual units.
Add a check column that shows the two add up to the total variance. Then test the formulas on one made-up row and show each step.
```

### What cut-off should I use?

Use dollars and percent together. A 40% miss on a $300 line isn't news. A 2% miss on payroll might be. Agree on it once with your boss, write it down and don't change it to hide something.

## Sources

- Gartner, November 2025: spotting errors is a common finance use: https://www.gartner.com/en/newsroom/press-releases/2025-11-18-gartner-survey-shows-finance-ai-adoption-remains-steady-in-2025

This course was written with AI help, using Claude, which Anthropic makes. The facts come from Gartner, a law firm, published research and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't legal, tax or investment advice. Your company's policy and your auditors win.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from Gartner, a law firm, published research and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't legal, tax or investment advice. Your company's policy and your auditors win. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-finance/variances/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

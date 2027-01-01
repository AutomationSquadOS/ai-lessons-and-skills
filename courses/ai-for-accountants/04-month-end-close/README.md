# Month-end close and the "why" behind changes

**Lesson page:** [automationsquad.ai/learn/ai-for-accountants/month-end-close/](https://automationsquad.ai/learn/ai-for-accountants/month-end-close/)  
**Course:** [AI for accountants](../README.md), lesson 4

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to run a close from a checklist and write variance notes that say something.

**Have ready:** last month's checklist, or ours.

## AI writes the sentence. You supply the reason.

Ask AI why travel went up and it will make up a sensible story. It has no idea. Find the reason in the ledger, then let it turn your notes into a clear line for the reader.

## Steps

1. **Get the checklist.** Download the [month-end checklist](https://automationsquad.ai/learn-files/ai-for-accountants/month-end-close-checklist.csv). It opens in Excel or Google Sheets and has 14 steps.
2. **Fit it to the business.** Use the request below. Describe the type of business, not the client.
3. **Set a limit for changes.** For example, explain anything over 10% and $1,000. Pick numbers that suit the size of the books.
4. **Find the real cause.** Open the transactions. Write a short note: what, how much, and will it happen again.
5. **Turn notes into sentences.** Use the variance prompt [further down](https://automationsquad.ai/learn/ai-for-accountants/month-end-close/#more), in an approved tool or with the figures taken out.

## Prompt: Fit the close checklist to one business

Describe the kind of business. Leave out its name and figures.

```text
Help me fit a month-end close checklist to a [type of business] with about [number] staff. Books are in [software], [cash / accrual] basis. They have: [payroll, inventory, loans, sales tax, more than one location].

Start from this list: bank and cards, undeposited funds, receivables, payables, payroll, prepaid costs, fixed assets, accruals, loans, sales tax, revenue cutoff, suspense account, month-over-month review, lock the month.

1. Cross out what they don't need.
2. Add what this kind of business usually needs. Say why in a few words.
3. Put the steps in the order that avoids rework.
4. For each: what "done" looks like, as something I can see.
5. Mark the three steps where mistakes cost the most.

Give me a table I can paste into Excel.
```

## How to tell it worked

- Every step has a "done" someone else could check.
- Each variance note gives a cause, an amount and what's next.
- No reason came from AI.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened from 21 steps. We asked it to cross steps out. It turned three into quick checks and removed none.

```text
Quick checks only: receivables, prepaid costs, fixed assets.

Added for a coffee shop:
- Sales register against the books
- Cash drawer
- Tips
- Waste and spoilage
- Gift cards, if you sell them

What done looks like:
- Undeposited funds: only real deposits on their way to the bank
- Inventory: a physical count, valued at cost, that agrees with QuickBooks
- Loan: the balance agrees with the lender's statement, with principal and interest split
- Lock the month: reports saved and a closing date set

Costliest mistakes: sales register, payroll and tips, sales tax.
```

## If you get stuck

Notes all sound the same? Ban the words "due to" and "activity" in your prompt.

## More, when you need it

### Write variance notes

Use an approved tool if the figures are real.

```text
Turn my notes into variance explanations for [an owner who isn't an accountant / a controller].

Rules:
- One or two sentences each
- Say what happened, how much, and whether it will happen again
- Use only my reasons. If a reason is missing, write [REASON NEEDED]
- Never use "due to" followed by a word like "activity" or "timing" unless I explain it

My notes:
[account: change: what I found]
```

### Explain a report to an owner

Try it with invented figures first.

```text
Explain how to read a [balance sheet / profit and loss / cash flow statement] to a business owner who hates accounting.
Use a made-up [type of business] with round numbers.
Under 200 words. Then give me the three questions a good owner would ask about it, and where on the page each answer sits.
```

### Can AI categorize transactions?

Your bookkeeping software may already suggest categories. That beats pasting bank lines into a chat. Review the suggestions each month, and look hard at new vendors and round amounts.

## Sources

- Journal of Accountancy: keep a human in the loop and test on data that isn't sensitive: https://www.journalofaccountancy.com/issues/2026/aug/accounting-ethics-in-the-age-of-ai/

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the IRS, accounting journals, named surveys and the rules themselves, listed at the end of each lesson. The prompts and examples are ours, and the numbers are made up. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't tax, legal or accounting advice.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the IRS, accounting journals, named surveys and the rules themselves, listed at the end of each lesson. The prompts and examples are ours, and the numbers are made up. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't tax, legal or accounting advice. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-accountants/month-end-close/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

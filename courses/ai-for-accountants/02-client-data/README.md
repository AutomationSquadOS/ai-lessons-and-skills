# What to keep out of AI

**Lesson page:** [automationsquad.ai/learn/ai-for-accountants/client-data/](https://automationsquad.ai/learn/ai-for-accountants/client-data/)  
**Course:** [AI for accountants](../README.md), lesson 2

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to decide in a few seconds whether a file is safe to upload.

**Have ready:** your firm's AI policy, if there is one.

## The rule

**No client data goes into your own AI account.** Not a return, not a bank file, not a trial balance with the name deleted.

The IRS tells tax practitioners to handle client data using only "secure, enterprise-approved AI" and to "never upload sensitive data to unsecured sites". Its reminder names the penalties for preparers who disclose return information.

## Steps

1. **Ask "whose numbers are these?".** A client's, your employer's, or made up? Only the last is safe everywhere.
2. **Run it through the checker.** It's [on this page](https://automationsquad.ai/learn/ai-for-accountants/client-data/#tool), with no box to paste anything into.
3. **Practice on a fake file.** Use the request below to make one with the same shape.
4. **Get the policy in writing.** The IRS guidelines call for documented AI policies and vetted tools. A one-person firm needs one too.
5. **Ask the vendor two things.** Do you train on what we enter? How long do you keep it? Get the answers in writing.

## Prompt: Make a fake file to practice on

Same shape as the real thing, with nothing real in it. Don't paste the real file as a model.

```text
Make a practice file with invented data. Do not base it on a real company.

Type of file: [bank export / trial balance / payables aging / sales by customer]
Columns: [list the column names]
Rows: [50]
Period: [one month]

Plant these problems so I can test my checks: one duplicate, one transposed number, one item in the wrong month, one missing description.
Give it to me as a table I can copy into Excel.
After the table, leave a gap, then list where the problems are.
```

## How to tell it worked

- You can name the tools approved for client data.
- Your practice files are invented, not trimmed-down real ones.
- You have the vendor's answers in writing.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened. We checked both totals.

```text
It made a 12-row payables file for November 2026. Three of the rows:

- Silverbrook Packaging, INV-2602, dated 11/03/2026, due 12/03/2026, $875.50
- Oakcrest Distribution, INV-2605, dated 11/09/2026, due 12/09/2026, $1,540.00
- Ashfield Materials, INV-2609, dated 12/18/2026, due 01/17/2027, $1,825.00

Where the problems are:
- Duplicate: row 7 is the same as row 2
- Transposed: row 5 says $1,540.00 and should be $1,450.00
- Wrong month: row 9 is dated December 18
- Missing: row 10 has no vendor name. There was no description column, so it used that

Total before fixes: $14,864.80
Total after: $13,899.30
```

## If you get stuck

No policy yet? Treat it as a no for client data, and use made-up numbers until there is one.

## More, when you need it

### Does a client have to agree first?

For tax return information, disclosure to someone else generally needs written consent under section 7216, with set wording for Form 1040 clients. CPA Practice Advisor noted in October 2026 that the IRS hasn't said whether putting data in an AI tool counts as that kind of disclosure. It suggests settling consent before the data moves.

AICPA members also have a confidentiality rule for all client work. The Journal of Accountancy tells CPAs to look at it before client data goes into an AI system. Ask your firm's counsel which applies to you.

### Isn't removing the name enough?

Often not. Amounts, dates, a vendor list and a small town can point to one business. Build invented data with the same columns instead.

### What should a small firm's AI policy say?

Keep it to one page people will read.

```text
Draft a one-page AI policy for a [size] accounting firm. Plain English, short lines.
Cover: which tools are approved and for what, what never goes in, when we need a client's written consent, who checks AI work before it leaves the firm, how we write down that check, and what to do after a mistake.
Put [brackets] where we must decide something. List the three decisions we should take to a lawyer.
Do not state a legal rule as fact without telling me where to confirm it.
```

### I already uploaded something. What now?

Tell the person in charge of security or compliance what you uploaded, to which app and when. Ask before you delete the chat. They may need the record to decide what to do.

## Sources

- IRS Office of Professional Responsibility: AI guidelines, June 24, 2026 (PDF): https://www.irs.gov/pub/opr-taxpros/issue-number-2026-19-introductory-guidelines-for-responsible-ai-use-in-federal-tax-practice.pdf
- CPA Practice Advisor: what to settle before client tax data touches AI: https://cpapracticeadvisor.com/2026/10/12/what-to-settle-before-client-tax-data-touches-ai/191491
- Journal of Accountancy: accounting ethics in the age of AI: https://www.journalofaccountancy.com/issues/2026/aug/accounting-ethics-in-the-age-of-ai/

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the IRS, accounting journals, named surveys and the rules themselves, listed at the end of each lesson. The prompts and examples are ours, and the numbers are made up. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't tax, legal or accounting advice.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the IRS, accounting journals, named surveys and the rules themselves, listed at the end of each lesson. The prompts and examples are ours, and the numbers are made up. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't tax, legal or accounting advice. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-accountants/client-data/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

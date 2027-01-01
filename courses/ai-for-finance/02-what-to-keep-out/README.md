# What to keep out of AI

**Lesson page:** [automationsquad.ai/learn/ai-for-finance/what-to-keep-out/](https://automationsquad.ai/learn/ai-for-finance/what-to-keep-out/)  
**Course:** [AI for finance](../README.md), lesson 2

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to tell which files can go in, which need a yes, and which never move.

**Have ready:** your company's AI policy, or the name of whoever would write it.

## Could it move the share price?

Results before they're out, a deal, a big loss, a layoff. If the public doesn't know yet and an investor would care, it stays inside approved systems. A private company has the same problem with lenders, buyers and staff.

## Steps

1. **Use the picker.** It's [on this page](https://automationsquad.ai/learn/ai-for-finance/what-to-keep-out/#tool). Choose what you have and where it would go.
2. **Rebuild it with made-up numbers.** Same columns, same layout. Ask your question about that.
3. **Don't trust a quick rename.** The size and the dates can give a company away without its name.
4. **Keep a record.** Ask how long prompts are kept. They may count as company records.

## Prompt: Make me a fake version of my file

Describe the columns. Don't paste the file.

```text
Make a small made-up data set I can practice on. Don't ask me for real data.

It should look like this: [describe columns, such as department, account, month, budget, actual]
Rows: 24. Currency: dollars.

Put in these problems so I can test my formulas: one duplicate row, one number stored as text, one missing month, one negative that should be positive, and one department spelled two ways.

Give it as a CSV. Below it, list the problems and which rows they're in, so I can check if I found them all.
```

## How to tell it worked

- You got the help without sharing one real figure.
- You know who approves tools.
- Your own account holds nothing about the company.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened to the rows with problems. We checked that all five are where it says.

```text
department,account,month,budget,actual
Marketing,Advertising,2026-03,5000,4900
Marketing,Advertising,2026-03,5000,4900
Marketing,Travel,2026-02,2000,'2150
Operations,Supplies,,3500,3650
Operations,Maintenance,2026-02,2500,-2600
I.T.,Equipment,2026-02,6000,6200

Answer key, with the header as row 1
- Row 11: duplicate of row 10
- Row 13: number stored as text
- Row 16: missing month
- Row 19: negative that should be positive
- Row 25: "I.T." should be "IT"
```

## If you get stuck

Need help with the real file? That's the reason to ask for an approved tool. Bring the request and the hours it would save.

## More, when you need it

### What do lawyers tell public companies?

In April 2026, Reed Smith listed six rules:

- Use approved tools only
- Take out names and amounts, but don't rely on that alone
- Get a contract that says your data isn't used for training
- Bring in legal, compliance and IT
- Treat the output as a first draft, checked by a person
- Be able to keep prompts and drafts if there's a lawsuit

### Someone emailed new bank details for a supplier

Don't ask AI if it looks real. Call the supplier on a number you already had. Fake voices and perfect emails are easy to make now, so one person should never be able to change bank details alone.

## Sources

- Reed Smith, April 2026: AI and sensitive documents, six rules: https://www.reedsmith.com/articles/using-ai-to-review-draft-sec-filings-and-other-sensitive-documents-six-rules-for-public-companies/

This course was written with AI help, using Claude, which Anthropic makes. The facts come from Gartner, a law firm, published research and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't legal, tax or investment advice. Your company's policy and your auditors win.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from Gartner, a law firm, published research and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't legal, tax or investment advice. Your company's policy and your auditors win. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-finance/what-to-keep-out/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

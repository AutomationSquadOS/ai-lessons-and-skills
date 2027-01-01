# Excel formulas and matching

**Lesson page:** [automationsquad.ai/learn/ai-for-accountants/excel-formulas/](https://automationsquad.ai/learn/ai-for-accountants/excel-formulas/)  
**Course:** [AI for accountants](../README.md), lesson 3

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to describe what you want in words and get a formula that holds up.

**Have ready:** a sheet open beside the chat, and your column names.

## Send the columns. Keep the rows.

AI doesn't need your data to write a formula. It needs column letters, what's in them, and one invented example row. Then the math happens in your own file.

## Steps

1. **List your columns.** "A date, B description, C amount, D invoice number stored as text". The last part matters.
2. **Send the request below.** Name your app and version. Excel 2016 and 2019 don't have XLOOKUP, for example.
3. **Test on five made-up rows.** Include a blank, a duplicate and a negative.
4. **Then use it on the real sheet.** In your own file, on your own computer or approved drive.
5. **Tie it out.** Totals before and after must agree. Count the rows too.

## Prompt: A formula you can test

Describe the sheet. Don't paste it.

```text
Write a formula for [Excel 365 / Excel 2016 / Google Sheets].

My columns: [A = ..., B = ..., C = ...]
Headers are in row 1. Data starts in row 2.
What I want: [describe it]

Before you write it, ask me anything that could change the answer, such as blanks, duplicates, text that looks like numbers or negatives.

Then give me:
1. The formula for row 2
2. What each part does, one line each
3. Five made-up test rows with the answer I should see
4. How it fails, and what I'd see when it does
5. A check total that proves it caught everything
```

## How to tell it worked

- All five test rows match.
- The check total agrees with your ledger.
- You could explain the formula to a reviewer.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened. We asked for aging buckets. It asked first and held the formula back until we answered.

```text
You've already covered blanks, duplicates, dates and negatives, so I have three questions:

1. Due today: if the due date equals H1, is the invoice "Not due"? I recommend yes. It's zero days late.
2. Zero amounts: should a zero balance still get a bucket? I recommend yes, so every invoice has one.
3. Check total: can I count invoices and add up dollars? I recommend both. Invoices and credits can cancel out and hide a miss.

I'll assume exactly 30 days late goes in 1-30, and exactly 90 goes in 61-90.
```

## If you get stuck

Getting #N/A or #VALUE!? Paste the formula and the error, not the data. Numbers stored as text are a usual cause.

## More, when you need it

### Compare two lists both ways

This is the core of most reconciliations.

```text
I need to match two lists in [Excel version]. I'll describe them, not paste them.

List 1, sheet "Bank": [columns]
List 2, sheet "Books": [columns]
Match on: [amount and date within 3 days / invoice number]

Give me formulas that mark: in both, only in Bank, only in Books, and possible duplicates.
Handle two identical amounts on the same day.
Then give me a summary block that proves the difference between the two totals is fully explained.
```

### Clean up a messy export

Same idea. Describe the mess with invented examples.

```text
Give me steps to clean an export in [Excel version] using Power Query or formulas.
The mess, with made-up examples:
- Dates look like: [20260105]
- Amounts look like: ["1,204.50 CR"]
- Descriptions look like: [POS 8841 STORE 12 ANYTOWN]
- Blank rows and repeated headers: [yes / no]

I want one tidy table with columns: [list].
Tell me how to check that no rows were lost.
```

### Can I upload the workbook instead?

Only to a tool your firm approved for client data. In your own account, stick to column names and invented rows.

## Sources

- Microsoft: COUNTIFS function: https://support.microsoft.com/en-us/excel/functions/countifs-function
- Microsoft: XLOOKUP function: https://support.microsoft.com/en-us/excel/functions/xlookup-function

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the IRS, accounting journals, named surveys and the rules themselves, listed at the end of each lesson. The prompts and examples are ours, and the numbers are made up. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't tax, legal or accounting advice.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the IRS, accounting journals, named surveys and the rules themselves, listed at the end of each lesson. The prompts and examples are ours, and the numbers are made up. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't tax, legal or accounting advice. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-accountants/excel-formulas/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

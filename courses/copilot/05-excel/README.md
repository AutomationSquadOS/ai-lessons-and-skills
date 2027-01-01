# Copilot in Excel

**Lesson page:** [automationsquad.ai/learn/copilot/excel/](https://automationsquad.ai/learn/copilot/excel/)  
**Course:** [Microsoft Copilot](../README.md), lesson 5

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to get a formula, a chart or an answer from your sheet, and check it.

**Have ready:** a Microsoft 365 plan that includes Copilot, and a copy of a sheet you know well.

## Start in the right mode

Copilot in Excel can change your workbook without asking first. That is the default. If the sheet matters, use a copy, or switch to Plan or Chat only.

| Mode | What it does | Use it for |
| --- | --- | --- |
| Allow editing | Changes the sheet as it works | A copy, or a quick job |
| Plan | Shows what it will do before it does it | Anything with formulas you need |
| Chat only | Answers and leaves the cells alone | Questions about the data |

## Steps

1. **Save a copy.** If others share the file, they see saved changes too.
2. **Open Copilot.** Click its icon near the lower right of the sheet.
3. **Choose Plan.** Switch back to **Allow editing** later, when you trust it with this file.
4. **Ask for one thing.** Name the columns by their headers, not "the numbers on the left".
5. **Review the edits.** Choose **Review edits** to see what changed. **Undo this edit** takes back one change, and **Undo all** takes back the lot.
6. **Check two rows by hand.** Pick an ordinary row and an odd one, such as a refund or a blank.

## Prompt: Add a column and prove it's right

Swap in your own column names.

```text
In the table on the sheet [name], add a column called [new column].
It should work out [what you want] from the columns [A] and [B].
Before you change anything, show me the formula and say in one sentence how it works.
Tell me how it treats blanks, text and negative numbers.
Then show the result for the first three rows so I can check them.
Don't change any other cells.
```

## How to tell it worked

- You can read the formula in the cell.
- Two rows match your own sums.
- Nothing outside the new column changed.

## If you get stuck

Copilot can't work on the file? Turn on automatic calculation in **Formulas**, **Calculation Options**, **Automatic**. If it says "Unsupported file state", the file may be checked out or saved as Strict Open XML. Save it again as a normal .xlsx file.

## More, when you need it

### What can I ask for?

- "Which five customers were latest with payment, and by how many days?"
- "Make a line chart of sales by month and put it on a new sheet"
- "Highlight duplicate invoice numbers. Don't delete them"
- "Explain the formula in F12 in plain words"

### Where does it work?

| Device | What you get |
| --- | --- |
| Windows, Mac and web | All three modes |
| iPad | Chat and Plan |
| iPhone and Android | Chat |

### Can I choose the AI model?

Yes, if you have Premium or a work Copilot license. The choice can include GPT and Claude models. On other plans Copilot picks.

### What happened to the =COPILOT() function?

Microsoft decided not to go ahead with it and points people to the Copilot pane instead. If an older guide tells you to type `=COPILOT(`, skip that part.

### Copilot, ChatGPT or Claude for Excel?

Start with the one you already pay for. Our [ChatGPT spreadsheet lesson](https://automationsquad.ai/learn/chatgpt/spreadsheets/) has a table with all three side by side.

### Can I trust the numbers?

Trust a formula you can read more than a number in a chat reply. Ask Copilot to put the formula in a cell, then test it on rows where you know the answer.

## Sources

- Microsoft: Copilot in Excel: https://support.microsoft.com/en-us/copilot-excel
- Microsoft: Copilot in Excel questions: https://support.microsoft.com/en-us/excel/copilot/frequently-asked-questions-about-copilot-in-excel

This course was written with AI help, using Claude, which Anthropic makes. Claude models are also one of the choices inside Copilot, so keep that in mind where we compare. The facts come from Microsoft's help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run.

---

This course was written with AI help, using Claude, which Anthropic makes. Claude models are also one of the choices inside Copilot, so keep that in mind where we compare. The facts come from Microsoft's help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/copilot/excel/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

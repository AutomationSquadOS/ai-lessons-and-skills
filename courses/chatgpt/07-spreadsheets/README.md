# ChatGPT with Excel and Google Sheets

**Lesson page:** [automationsquad.ai/learn/chatgpt/spreadsheets/](https://automationsquad.ai/learn/chatgpt/spreadsheets/)  
**Course:** [ChatGPT](../README.md), lesson 7

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to clean a sheet or get a formula, and prove no number changed.

**Have ready:** a copy of one spreadsheet, and a total you already know is right.

## Three ways to do it

Use the add-in when you want live formulas in your own workbook. Upload a file when you want an answer or a clean copy.

| What | Inside Excel | Inside Google Sheets | Upload to a chat |
| --- | --- | --- | --- |
| What it is | One Microsoft add-in for Excel, Word and PowerPoint | A separate add-on from Google's Marketplace | The **+** button in ChatGPT |
| Where the change lands | In your open workbook | In your open sheet | In a new file. Your original stays as it was |
| Best for | Building and fixing formulas | The same, in Sheets | Tidying, questions and charts |
| Plans | All plans, limited on Free and Go | All plans, limited on Free and Go | All plans. 3 uploads a day on Free |
| Watch for | Edits you didn't ask for | Who else can see the sheet | Formulas turned into fixed numbers |

## Steps

1. **Work on a copy.** Delete the columns ChatGPT doesn't need. Look for hidden sheets too.
2. **Add ChatGPT or upload the file.** In Excel: **Home**, **Add-ins**, then the one published by OpenAI. In Sheets, get it from the Google Workspace Marketplace. In a chat: **+**.
3. **Ask for a list of problems first.** Paste the prompt below. Approve the fixes before it changes anything.
4. **Ask for a new sheet and a log.** Never let it write over the original.
5. **Compare the two versions.** Paste both into the [checker](https://automationsquad.ai/learn/chatgpt/spreadsheets/#tool). Don't rely on the log alone, because ChatGPT wrote that too.

## Prompt: Clean a table without losing rows

Use it with the sheet open or attached.

```text
Check this table. Don't change anything yet.
List, with row numbers: exact repeats, blank cells, dates in different formats, numbers stored as text, and names spelled more than one way.
Wait for my answer.

After I reply, put the cleaned table on a NEW sheet called Clean. Then give me:
- rows before and after
- total of the Amount column before and after
- a log with row, column, old value, new value and reason
Never fill a blank with a guess. Write CHECK instead.
Keep invoice numbers and ZIP codes as text.
```

## How to tell it worked

- Rows before and after match, or every removed row is in the log.
- The total is the one you knew.
- Codes such as 00124 kept their zeros.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. This is the first answer, before any changes. Our summary.

```text
What it found in a small list of sales:
- Rows 3 and 4 are exact repeats
- Row 6 has no date
- Row 8 has no amount
- Rows 3, 4 and 8 write the date in different ways
- Row 7 has "$75" saved as text, not a number
- "Mill Creek Cafe" and "Mill Creek Café" may be one customer. So may "Oak & Pine" and "Oak and Pine"

"I have not changed anything or created a new sheet." Then it waited for a yes.
```

## If you get stuck

A total looks too low? A number may be stored as text. Use =COUNTA(D2:D8)-COUNT(D2:D8). Anything above 0 is left out of your totals.

## More, when you need it

### How do I ask for a formula?

Give it the column letters, the rows and the answer you expect.

```text
Write one Excel formula.
Columns: A Invoice, B Customer, C Due date, D Amount, E Paid (Yes or No).
Headings are in row 1. Data is in rows 2 to 7.
I want: the total of unpaid invoices.
For these rows the answer should be: [work it out by hand]
Explain each part in plain words. Say what happens if a cell is blank or holds text.
I use: [Excel 2021, Microsoft 365 or Google Sheets]
```

### Six formulas with answers you can check

Paste the table below into cell A1 first. We worked these out in LibreOffice. They weren't run in Excel.

| You want | Formula | Answer |
| --- | --- | --- |
| Total unpaid | =SUMIFS(D2:D7,E2:E7,"No") | 1,659.75 |
| Unpaid and overdue on December 26 | =COUNTIFS(E2:E7,"No",C2:C7,"<"&DATE(2026,12,26)) | 2 |
| All sales to one customer | =SUMIFS(D2:D7,B2:B7,"Bell Cafe") | 430 |
| Amounts due in December | =SUMIFS(D2:D7,C2:C7,">="&DATE(2026,12,1), C2:C7,"<"&DATE(2027,1,1)) | 1,645.50 |
| Look up one invoice | =IFERROR(INDEX(D2:D7, MATCH("A104",A2:A7,0)),"Not found") | 1,200 |
| Change from D2 to D3 | =IF(D2=0,"No start value",(D3-D2)/D2) | -0.2875, or -28.75% |

```text
Invoice,Customer,Due,Amount,Paid
A101,Bell Cafe,2026-12-04,120,Yes
A102,North Gym,2026-12-10,85.5,No
A103,Ana's Salon,2026-12-15,240,Yes
A104,Oak Dental,2026-12-18,1200,No
A105,Pine Books,2027-01-08,64.25,No
A106,Bell Cafe,2027-01-12,310,No
```

### Which formulas catch quiet mistakes?

The results come from a copy we spoiled on purpose.

| What you're checking | Formula | Our spoiled copy | What it tells you |
| --- | --- | --- | --- |
| Row count | =COUNTA(A2:A8) | 7 | Compare it with the original |
| Total | =SUM(D2:D8) | 1,059.75 | Should be 2,259.75. The text cell was skipped |
| Numbers stored as text | =COUNTA(D2:D8)-COUNT(D2:D8) | 1 | Anything above 0 is left out of your totals |
| Rows sharing an invoice number | =SUMPRODUCT((COUNTIF(A2:A8,A2:A8)>1)*1) | 2 | Two rows use the same number |
| Cells with an error | =SUMPRODUCT(ISERROR(A2:E8)*1) | 0 | Should be 0 |
| Missing invoice numbers | =SUMPRODUCT((A2:A8="")*1) | 0 | Should be 0 |

### How do I ask for charts and summaries?

| Instead of | Ask | Check |
| --- | --- | --- |
| Analyze my sales | Total sales by month for 2026, highest first, as a table | The months add up to your grand total |
| Who are my best customers? | Top 10 customers by amount paid, with the number of invoices | One name isn't split across two spellings |
| Make a chart | A bar chart of sales by month, starting at zero, with the numbers shown | The bars match the table |
| What should I do? | Three things that changed most since last month, with the rows behind each | The rows say what it claims |

### What should I fix before I upload?

- Put headings in one row, in plain words
- Keep one table on each sheet
- Delete empty rows and columns inside the table
- Take out subtotal rows, or they get added in twice

### ChatGPT, Claude or Copilot for Excel?

Start with the one you already pay for. We also have a lesson on [Copilot in Excel](https://automationsquad.ai/learn/copilot/excel/). This lesson was written with Claude.

| What | ChatGPT | Claude | Copilot in Excel |
| --- | --- | --- | --- |
| Lowest plan | Free, with limited use | Pro, $20 a month | Microsoft 365 Personal or Family with AI credits, or an eligible work plan |
| Google Sheets | Yes, an add-on | Yes, in beta, on paid plans | Not covered. Microsoft's page is about Excel |
| Before it edits | Not promised. Ask it for a plan first | Warns before overwriting cells | Changes the workbook directly. You review or undo after |
| Weak spot | Macros may not be fully supported | No macros or data tables | Needs automatic calculation turned on |
| Phones and tablets | Not stated in what we read | Not on iPad or Android | Chat on iPhone and Android. More on iPad |
| Its maker's warning | Unclear requests can delete content | Check before client or audit work | Avoid it for finance, legal or medical decisions |

### What stays out of the sheet?

Passwords, bank and card numbers, Social Security numbers, health records and staff files. Swap names for codes. A file from a stranger can hide instructions meant for the AI, so open only files you trust.

## Sources

- OpenAI: Data analysis with ChatGPT: https://help.openai.com/en/articles/8437071-data-analysis-with-chatgpt
- OpenAI: Creating and editing files with ChatGPT Work: https://help.openai.com/en/articles/20001278
- OpenAI: Uploading files: https://help.openai.com/en/articles/8555545-uploading-files-audio-and-videos-to-chatgpt
- OpenAI: Rate card: https://help.openai.com/en/articles/12642688-chatgpt-rate-card-for-plus-pro-and-business
- OpenAI: Data controls: https://help.openai.com/en/articles/7730893-data-controls-in-chatgpt
- OpenAI: ChatGPT for Excel and Google Sheets: https://help.openai.com/en/articles/20001063-chatgpt-for-excel-and-google-sheets
- Fello AI: ChatGPT Office add-in: https://felloai.com/chatgpt-office-add-in/
- Eesel AI: ChatGPT for Excel: https://www.eesel.ai/blog/chatgpt-for-excel
- Microsoft: Copilot in Excel questions: https://support.microsoft.com/en-us/excel/copilot/frequently-asked-questions-about-copilot-in-excel
- Anthropic: Claude for Excel: https://claude.com/docs/office-agents/excel
- Anthropic: Claude in Google Docs, Sheets and Slides: https://support.claude.com/en/articles/16951679-use-claude-in-google-docs-sheets-and-slides
- Claude: plans and prices: https://claude.com/pricing
- F9 Finance: Best AI for Excel: https://www.f9finance.com/best-ai-for-excel/

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. Facts checked December 26, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/chatgpt/spreadsheets/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

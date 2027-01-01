# Check a model before your boss does

**Lesson page:** [automationsquad.ai/learn/ai-for-finance/models-and-formulas/](https://automationsquad.ai/learn/ai-for-finance/models-and-formulas/)  
**Course:** [AI for finance](../README.md), lesson 4

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to find the broken formula in a spreadsheet you didn't build.

**Have ready:** a copy of a model, never the only one.

## Assume there's a mistake in there

A 2024 research review by Pak-Lok Poon and others reported errors in 94% of spreadsheets used for business decisions. Yours probably has one too. AI is a patient second reader. It misses things and it also makes things up, so test what it tells you.

| Quick test | What it catches |
| --- | --- |
| Set sales to zero | Costs that should have dropped and didn't |
| Double one input | Cells that are typed in, not linked |
| Add it up another way | Rows left out of a total |
| Look for a number inside a formula | An old assumption hiding there |

## Steps

1. **Save a copy.** Work on that one.
2. **Run the four quick tests.** They take five minutes and need no AI.
3. **Send the request below.** Give it formulas and labels. It doesn't need the values.
4. **Check each finding in the sheet.** Fix it yourself and write down what you changed.

## Prompt: Review these formulas

Formulas and headings, not results. In Excel, press Ctrl and ` to show formulas.

```text
Review the formulas in part of a financial model. I've left out the values.

What this part should do: [one line]
Sheet layout: [what's in each row and column]
Formulas, with cell addresses:
[paste]

1. Explain in plain words what each block works out
2. List possible errors, most serious first: ranges that stop short, mixed signs, fixed numbers inside formulas, a row that breaks the pattern, months that don't line up, circular links
3. For each: the cell, why you think so, how I can test it, and a fix
4. Say how sure you are: high, medium or low

Don't rewrite the model. If you can't tell without the values, say so.
```

## How to tell it worked

- You tested each finding yourself.
- The total matches when you add it up another way.
- There's a note of what changed and why.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened. We planted the two errors at the top, and it found both.

```text
1. D9, wrong sign. Sure: high
D8 already records costs as negative. Subtracting a negative number increases gross profit instead of reducing it.
Test: with revenue of 100, gross profit would be 142 instead of 58.
Fix: =D7+D8

2. D7, range stops short. Sure: high
It leaves out the fifth product, in D6.
Test: change D6 and see if D7 changes.
Fix: =SUM(D2:D6)

3. B8, C8, D8, fixed number inside the formula. Sure: medium
Test: is 42% the intended cost for every month?
Fix: point to one cell that holds the cost rate.

Without the values, I can't tell you how big the effect is.
```

## If you get stuck

Too big to paste? Do one sheet at a time, and start with the ones that feed the summary.

## More, when you need it

### Write a formula I can trust

Ask for the formula and a test.

```text
Write an Excel formula. I use [Microsoft 365 / Google Sheets].
My columns: [list with letters]. Data starts in row 2.
I want: [one sentence, such as total actuals for a department between two dates in H1 and H2]
Give me the formula, one line on how it works, what happens with blanks and text, and a five-row made-up test with the right answer so I can check it.
```

### Can it build a whole model for me?

It can build a first one, and some tools make real Excel files. Then you own every cell. If you can't explain a line to an auditor, take it out. For a small model, building it yourself with AI beside you is often quicker.

## Sources

- Phys.org, August 2024: study of spreadsheet errors: https://phys.org/news/2024-08-business-spreadsheets-critical-errors.html

This course was written with AI help, using Claude, which Anthropic makes. The facts come from Gartner, a law firm, published research and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't legal, tax or investment advice. Your company's policy and your auditors win.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from Gartner, a law firm, published research and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't legal, tax or investment advice. Your company's policy and your auditors win. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-finance/models-and-formulas/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

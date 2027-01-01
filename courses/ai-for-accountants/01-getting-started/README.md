# Get started with AI as an accountant

**Lesson page:** [automationsquad.ai/learn/ai-for-accountants/getting-started/](https://automationsquad.ai/learn/ai-for-accountants/getting-started/)  
**Course:** [AI for accountants](../README.md), lesson 1

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to tell which parts of the job to hand over and which to keep.

**Have ready:** a free account with ChatGPT, Claude or Gemini.

## The short version

AI is good with words, formulas and long documents. It is weak at being right about numbers without showing its work. So have it build the formula, and let the spreadsheet do the math.

| Good job for AI | Keep it with you |
| --- | --- |
| Write or fix an Excel formula | Trusting a total it typed in a chat |
| Explain a rule in plain words | Deciding how the rule applies to a client |
| Draft an email chasing documents | Anything with a client's data in it |
| List what to check at month-end | Signing off the close |
| Sum up a long public guide | Quoting a code section you haven't opened |

## Steps

1. **Pick one app.** Open [ChatGPT](https://chatgpt.com), [Claude](https://claude.ai) or [Gemini](https://gemini.google.com). The free plan is enough for this course.
2. **Start with something you can check.** Use a rule or a formula you already know.
3. **Send the request below.** It has made-up numbers only.
4. **Check the math in a spreadsheet.** Rebuild it. If the chat and the sheet differ, the sheet wins.

## Prompt: Your first request

Everything in it is invented, so it's safe in any app.

```text
I'm an accountant testing how careful you are. All numbers here are made up.

A company buys a $24,000 machine on April 1. Useful life is 5 years, salvage value is $3,000, straight-line, calendar year-end.

1. Give me the depreciation for year 1 and year 2. Show each step.
2. Give me one Excel formula for each, with cell references. Tell me what goes in each cell.
3. Say which assumption I should confirm before booking it.
4. Write the year 1 journal entry.

If anything is unclear, ask. Do not guess.
```

## How to tell it worked

- Year 1 is $3,150 and year 2 is $4,200.
- The formula gives the same answer in your sheet.
- It named the assumption, such as counting April as a full month.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened. We checked the math.

```text
1. Depreciation
- $24,000 - $3,000 = $21,000
- $21,000 / 5 years = $4,200 a year, or $350 a month
- Year 1: April to December, 9 months x $350 = $3,150
- Year 2: 12 months x $350 = $4,200

2. Excel, with cost in B1, salvage in B2, years in B3, 12 in B4, year 1 months in B5 and year 2 months in B6
- Year 1: =(B1-B2)/B3/B4*B5
- Year 2: =(B1-B2)/B3/B4*B6

3. Confirm first
- Was the machine ready for use on April 1, or only bought then?
- Does your policy count depreciation by the month?

4. Year 1 entry
- Debit depreciation expense: $3,150
- Credit accumulated depreciation: $3,150

Until you confirm, it called these numbers provisional.
```

## If you get stuck

Got a different number? Ask "Which step differs from this?" and paste the working above.

## More, when you need it

### What do firms use it for?

Thomson Reuters asked tax firms in 2026. These are the top uses among firms that already have generative AI. The company sells AI tools to those firms, so keep that in mind.

| Use | Firms | Lesson |
| --- | --- | --- |
| Tax research | 69% | [Research a tax question](https://automationsquad.ai/learn/ai-for-accountants/tax-research/) |
| Summing up documents | 57% | [Research a tax question](https://automationsquad.ai/learn/ai-for-accountants/tax-research/#more) |
| Preparing returns | 55% | Needs an approved tool: [client data](https://automationsquad.ai/learn/ai-for-accountants/client-data/) |
| Advisory work | 55% | [Client emails](https://automationsquad.ai/learn/ai-for-accountants/client-emails/) |

### Will AI replace accountants?

It takes over typing and first drafts. Someone still has to answer for the numbers. The IRS says practitioners can't rely on AI alone, and that human scrutiny and editing are essential.

### I'm a bookkeeper. Is this for me?

Yes. Start with [Excel formulas](https://automationsquad.ai/learn/ai-for-accountants/excel-formulas/) and [month-end](https://automationsquad.ai/learn/ai-for-accountants/month-end-close/). The rules on client data are just as strict for you.

## Sources

- Thomson Reuters: how tax professionals use AI, 2026: https://tax.thomsonreuters.com/blog/how-tax-professionals-integrate-ai-into-daily-workflows-tri/
- IRS Office of Professional Responsibility: AI guidelines (PDF): https://www.irs.gov/pub/opr-taxpros/issue-number-2026-19-introductory-guidelines-for-responsible-ai-use-in-federal-tax-practice.pdf

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the IRS, accounting journals, named surveys and the rules themselves, listed at the end of each lesson. The prompts and examples are ours, and the numbers are made up. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't tax, legal or accounting advice.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the IRS, accounting journals, named surveys and the rules themselves, listed at the end of each lesson. The prompts and examples are ours, and the numbers are made up. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't tax, legal or accounting advice. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-accountants/getting-started/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

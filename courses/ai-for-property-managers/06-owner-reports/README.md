# Owner reports they'll read

**Lesson page:** [automationsquad.ai/learn/ai-for-property-managers/owner-reports/](https://automationsquad.ai/learn/ai-for-property-managers/owner-reports/)  
**Course:** [AI for property managers](../README.md), lesson 6

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to explain a month in one page, with numbers that match your books.

**Have ready:** this month's totals from your software. No tenant names.

## Money, problems, decision

Owners want to know three things: how much, what broke and what you need from them. Lead with the total, explain any surprise in one line and ask for one decision.

## Steps

1. **Export totals.** Rent in, costs by type, units empty. Compare with last month.
2. **Write a line on each surprise.** You know why the water bill doubled. AI doesn't.
3. **Send the request below.** Use codes for units.
4. **Check every figure against your books.** Add it up once by hand.
5. **Attach the real statement.** The page explains it. It doesn't replace it.

## Prompt: One page for the owner

Totals and unit codes. No names, no bank details.

```text
Write a one-page monthly report to a property owner.

This month: [rent collected, other income, costs by type, cash to owner]
Last month: [same]
Units: [total, empty, notices given]
Surprises, with the reason: [list]
Coming up: [repairs, lease ends, inspections]
Decision I need: [one, with cost and date]

Format:
1. Two sentences: how the month went and cash to the owner
2. A small table: this month, last month, difference. Show the math
3. What went wrong and what we did
4. What's coming in the next 60 days
5. The decision, with two choices and what each costs

Under 300 words. Only my numbers. No "unfortunately" and no "rest assured". Say if any numbers don't add up.
```

## How to tell it worked

- The totals match your software to the dollar.
- The owner can answer with one word.
- Bad news is in the first half, not the last line.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened. The property is invented. We checked the math, and both months add up.

```text
Rental income declined and repair expenses increased this month, with 1 of 9 units vacant and 1 notice given. Cash distributed to the owner was $7,742, down $2,034 from last month.

This month, then last month
- Rent collected: $9,600, $10,800
- Other income: $150, $150
- Repairs: $1,240, $310
- Management fee: $768, $864
- Cash to owner: $7,742, $9,776

Decision needed by January 25
Unit 6 has a water heater of the same age as the one that failed in Unit 4.
A. Replace it now: $1,150
B. Wait: $0 now, future cost unknown
```

## If you get stuck

Owner still calls with questions? Put their last three questions in the report as headings.

## More, when you need it

### Explain a rent change to an owner

You bring the comparisons. Check rent limits and notice rules first.

```text
Help me explain a suggested rent to an owner. Current rent: [amount]. Suggested: [amount].
Three similar units I looked up: [rent, size, date]. Cost of one empty month: [amount]
Show what a [2]-week vacancy does to a year's income at each rent. Show the math.
Under 200 words. No predictions about the market.
```

### Plan next year's budget

Start from your own last twelve months.

```text
Here are twelve months of costs by type for a [number]-unit building: [paste totals].
Point out one-off costs, costs that rose every quarter, and months that look wrong.
Then draft next year's budget as a table with your assumption beside each line, so I can change it. Keep a line for surprises.
Don't invent local prices. Ask me.
```

### Can software set the rent for me?

Some does, but be careful. In late 2025 the Justice Department settled with RealPage, a big rent-setting company. RealPage has to limit how its tool uses private data from other landlords. It didn't admit wrongdoing. California and New York passed laws on rent-setting software, and cities such as Philadelphia and Seattle limit it. Ask a lawyer before you use one.

## Sources

- NPR: limits for rent-setting software: https://www.npr.org/2025/11/25/g-s1-99331/realpage-rent-algorithm-limits-settlement

This course was written with AI help, using Claude, which Anthropic makes. The facts come from federal rules, the FTC, law firms, news reports and an industry survey, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't legal advice. Landlord rules differ by state and city.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from federal rules, the FTC, law firms, news reports and an industry survey, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't legal advice. Landlord rules differ by state and city. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-property-managers/owner-reports/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

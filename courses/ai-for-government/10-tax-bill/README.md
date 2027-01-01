# What the budget does to one bill

**Lesson page:** [automationsquad.ai/learn/ai-for-government/tax-bill/](https://automationsquad.ai/learn/ai-for-government/tax-bill/)  
**Course:** [AI for government](../README.md), lesson 10

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to answer "how much more will I pay?" with a number and a reason.

**Have ready:** this year's and last year's levy, and the town's total taxable value.

## The rate went down. The bill went up.

Both can be true, and that's the night the meeting runs late. The town decides how much money it needs from property tax. That's the levy. Divide it by everything taxable in town and you get the rate. So if values go up, the rate can drop while the bill still grows. Show people one house and it stops being a mystery.

| Word | What it means |
| --- | --- |
| Levy | All the money to be raised from property tax |
| Rate | Levy ÷ total taxable value × 1,000. Dollars for each $1,000 of value |
| Mill | $1 for each $1,000 of taxable value |
| Bill | The home's taxable value × rate ÷ 1,000 |

## Steps

1. **Get the real numbers from finance.** Levy and total taxable value, both years.
2. **Fill in the calculator.** It's [on this page](https://automationsquad.ai/learn/ai-for-government/tax-bill/#tool). Use a typical home.
3. **Send the request below.** It writes the words around your numbers.
4. **Put it on the [budget page](https://automationsquad.ai/learn-files/ai-for-government/budget-one-page.md).** One side of one sheet.
5. **Let finance read it.** Before anyone else does.

## Prompt: Explain our tax change in plain words

Get the numbers from finance and the calculator. AI only does the words.

```text
Help me explain a property tax change to residents of a small [town, county]. Use only my numbers. Don't do any math.

Levy: last year $[ ], this year $[ ], change [ ]%
Rate for each $1,000: last year $[ ], this year $[ ]
A typical home: taxable value last year $[ ], this year $[ ]
Its bill from us: last year $[ ], this year $[ ], change $[ ]
Where the extra money goes: [three things, with amounts]
What we cut or put off: [list]
What share of the whole bill is ours, not the school's or the county's: [ ]%

Write:
1. One sentence that answers "how much more will I pay?"
2. Why the bill can go up if the rate goes down, in under 60 words, with my numbers
3. Where the money goes, as a short list
4. Who else is on the bill, and that we don't set their part
5. Six hard questions people will ask, with an honest answer to each from my facts. If I didn't give you the fact, write [ASK FINANCE]

No spin. Don't say "only", "modest" or "investment". Put the number first.
```

## How to tell it worked

- The dollar change comes first.
- It says which part of the bill is yours.
- Finance has checked each number.

An example written by Automation Squad, not a real result:

```text
A home worth $150,000 last year will pay us $93.57 more this year: $1,968.57 instead of $1,875.

Why, if the rate went down?
The town needs 4% more than last year. Values in town went up 5%, so the rate fell from $12.50 to $12.38. This home's value went up 6%, a bit more than most, so its bill went up a bit more too.

Where the extra $80,000 goes
- Road salt and fuel: $31,000
- Health insurance for staff: $35,000
- Fire truck repair: $14,000

Hard question: "Why not use savings?" [ASK FINANCE]
```

## If you get stuck

Numbers don't match the real bill? Look for exemptions, a state limit, or a different share of value that gets taxed.

## More, when you need it

### What's the difference between value and taxable value?

Some places tax the full market value. Others tax a part of it, or take off an amount for people who live there, for seniors or for veterans. The calculator wants the taxable one, after all of that.

### What does "1 mill" bring in?

Total taxable value ÷ 1,000. In a town with $168 million of taxable value, one mill raises $168,000. Handy when somebody says "just add a mill".

### New houses were built. Does that matter?

Yes. They add to the total value, so the levy is spread over more homes. Some states let the levy grow by that much. It's worth a line on your page.

## Sources

- New York State: how property tax is calculated: https://www.tax.ny.gov/pit/property/learn/proptaxcalc.htm
- The Journalist's Resource: explaining property tax: https://journalistsresource.org/tip-sheets/reporting/property-taxes-writing-journalism-tips

This course was written with AI help, using Claude, which Anthropic makes. The facts come from US federal rules, state agencies, the University of North Carolina's School of Government, Harvard's procurement guides, national surveys and the other sources listed at the end of each lesson. The prompts and examples are ours, the towns and numbers in them are invented, and the prompts have not been run. It isn't legal, tax or procurement advice. Your state's law comes first, and your attorney knows it.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from US federal rules, state agencies, the University of North Carolina's School of Government, Harvard's procurement guides, national surveys and the other sources listed at the end of each lesson. The prompts and examples are ours, the towns and numbers in them are invented, and the prompts have not been run. It isn't legal, tax or procurement advice. Your state's law comes first, and your attorney knows it. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-government/tax-bill/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

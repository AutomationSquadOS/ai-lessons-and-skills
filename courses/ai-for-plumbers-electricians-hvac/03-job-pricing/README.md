# Price a job so you keep some

**Lesson page:** [automationsquad.ai/learn/ai-for-plumbers-electricians-hvac/job-pricing/](https://automationsquad.ai/learn/ai-for-plumbers-electricians-hvac/job-pricing/)  
**Course:** [AI for plumbers, electricians and HVAC](../README.md), lesson 3

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to find a price that covers your real hour, not just your wage.

**Have ready:** last month's bills, and how many hours you really billed.

## Markup isn't margin

Add 30% to a $100 cost and you charge $130. But $30 is only 23% of $130. To keep 30%, you'd charge $142.86. Plenty of busy shops run short of money on that one mix-up.

| You want to keep | Divide your cost by | On $100 of cost |
| --- | --- | --- |
| 20% | 0.80 | $125.00 |
| 30% | 0.70 | $142.86 |
| 40% | 0.60 | $166.67 |

## Steps

1. **Find your overhead for an hour.** Truck, insurance, phone, rent, software, office pay for a month. Divide by the hours you billed that month.
2. **Put the job in the calculator.** It's [on this page](https://automationsquad.ai/learn/ai-for-plumbers-electricians-hvac/job-pricing/#tool). Count driving and parts runs as hours.
3. **Compare it with your last three quotes.** Were you under? Now you know by how much.
4. **Build a price list.** Your ten most common jobs in the [price list sheet](https://automationsquad.ai/learn-files/ai-for-plumbers-electricians-hvac/price-list.csv). Update it when parts go up.

## Prompt: Find the costs I forgot

AI is good at the forgotten bits. Leave the price to you.

```text
I run a [trade] business with [number] trucks. I'm working out my overhead for each billable hour. Here's what I've counted for a month: [list costs, rough numbers are fine]
Hours billed that month: [number]

1. List costs a shop like mine usually has that I left out. Ask me about each one, don't guess an amount.
2. Show the math for overhead divided by billable hours.
3. Tell me which costs change when I add a second truck.
4. Then do the same math if I bill 20% fewer hours in a slow month.

Don't tell me what to charge or what others charge.
```

## How to tell it worked

- Driving time and callbacks are in the price.
- You can say your hourly cost without looking.
- You picked the price, with the math in front of you.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened. We checked the math.

```text
Did you leave these out?
- Truck repairs and tires: what do you spend?
- Accounting: what does it cost you?
- Card fees: what do they add up to?
- Warranty trips: do you track them?

Overhead for each billable hour:
$8,600 / 215 hours = $40.00

Costs that go up with another truck: truck payments and fuel. Shop rent usually stays the same.

A slow month, 20% fewer hours:
- 215 - 43 = 172 hours
- $8,600 / 172 = $50.00

So 20% fewer hours means 25% more overhead in every hour.
```

## If you get stuck

The number scares you? Check the hours first. Most people forget the drive and the second trip.

## More, when you need it

### Can I ask AI what other shops charge?

It'll give you a number, and it may be years old or made up. And don't agree on prices with other shops, in a chat or anywhere else. That's price fixing, and it's a crime. Set yours from your own costs.

### The customer says you're too high

Explain, don't shrink.

```text
A customer says my price is too high. Help me answer without dropping it.
The job: [one line]. What's included: [list, such as permit, haul-away, warranty length]
Give me two short replies: one text, one to say out loud. Friendly, no pressure.
Then give me one smaller option I could offer that costs less because it does less. Mark it as my call.
```

## Sources

- JobTread: markup and margin, with formulas: https://www.jobtread.com/blog/markup-versus-profit-margin

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the FTC, trade publications and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't trade training, safety or legal advice. Your license, your code book and the inspector win.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the FTC, trade publications and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't trade training, safety or legal advice. Your license, your code book and the inspector win. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-plumbers-electricians-hvac/job-pricing/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

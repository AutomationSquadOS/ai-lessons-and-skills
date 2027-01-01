# What a mile costs you

**Lesson page:** [automationsquad.ai/learn/ai-for-logistics/cost-per-mile/](https://automationsquad.ai/learn/ai-for-logistics/cost-per-mile/)  
**Course:** [AI for logistics](../README.md), lesson 3

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to know your own cost per mile, with the empty miles counted.

**Have ready:** last month's bills and your odometer miles.

## Your number, not the national one

In 2025 it cost US fleets $2.336 to run a truck one mile, the most ever recorded. Without fuel it was $1.854. That's an average of other people's trucks. Yours could be paid off, or brand new and thirsty. You need your own number, and it takes one month of bills.

| What it goes on | US average for a mile, 2025 |
| --- | --- |
| Driver pay and benefits | $1.03 |
| Fuel | $0.48 |
| Truck and trailer payments | $0.40 |
| Repairs and service | $0.22 |
| Insurance | $0.11 |
| Tires | $0.05 |
| Tolls | $0.04 |

## Steps

1. **Write down the bills that come anyway.** Truck payment, insurance, permits, phone, parking. The [cost sheet](https://automationsquad.ai/learn-files/ai-for-logistics/cost-per-mile.csv) has the list.
2. **Get your real miles.** Odometer at the end, minus the start. All of them, loaded or not.
3. **Fill in the calculator.** It's [on this page](https://automationsquad.ai/learn/ai-for-logistics/cost-per-mile/#tool).
4. **Send the request below.** For what you forgot, not for the sums.
5. **Do it again in three months.** Fuel and repairs move.

## Prompt: What did I leave out of my cost per mile?

Paste your list as it is.

```text
Here are my trucking costs for one month: [paste the list with amounts]

My truck: [year, paid off or not]. Miles last month: [ ], empty miles: [ ]. What I haul: [ ].
From a calculator, my cost is [ ] a mile.

1. List costs an owner like me often has that aren't on my list. Most likely first. Don't put a dollar amount on them
2. Point out anything that comes once a year and should be split over 12 months
3. Ask if I paid myself, and if that money also covers my own taxes and health insurance
4. Ask me about the next big repair, and if I'm saving for it
5. Ask me three questions about the number I'm least sure of

Don't redo my math. Don't guess fuel prices or rates, and don't tell me what other carriers charge.
```

## How to tell it worked

- You used all your miles.
- You paid yourself.
- You know the rate you need on a loaded mile.

An example written by Automation Squad, not a real result:

```text
Often missing, most likely first:
1. Money put away for the next set of tires
2. Your phone, load board and bookkeeping
3. Meals and showers
4. The days the truck sat in the shop

Once a year: heavy use tax and plates. You put all of it in August. Split it by 12.

Your pay: $0.70 a mile. Is that before your own taxes?

Least sure: empty miles. You said "not many." Can you check one week of logs?
```

## If you get stuck

First month in business? Use quotes and your best guess, mark the guesses, and redo it after 30 days.

## More, when you need it

### What's a good cost per mile?

One that's lower than what you're paid, with the empty miles counted. The US average for fleets in 2025 was $2.336. By region it went from $2.23 in the South-Central states to $2.52 in the Northeast.

### Why count empty miles?

The truck burns fuel either way. If 15 of every 100 miles are empty, the other 85 have to pay for all 100. So a $2.11 mile needs about $2.49 on a loaded one.

### Is there money in this?

Not a lot right now. ATRI says truckload fleets kept less than 1 cent of each dollar in 2025, and flatbed fleets lost money on average. That's why a few cents a mile matters.

## Sources

- ATRI: trucking costs report, July 2026: https://truckingresearch.org/2026/07/new-atri-report-details-accelerating-costs-and-low-profitability-despite-cuts/
- FleetOwner: ATRI costs line by line: https://www.fleetowner.com/operations/article/55392569/atri-report-breaks-down-class-8-truck-operating-costs-by-region-and-expense-category

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the FMCSA, the American Transportation Research Institute, state tax offices and the other sources listed at the end of each lesson. The prompts and examples are ours, the companies and numbers in them are invented, and the prompts have not been run. It isn't legal, tax, safety or financial advice.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the FMCSA, the American Transportation Research Institute, state tax offices and the other sources listed at the end of each lesson. The prompts and examples are ours, the companies and numbers in them are invented, and the prompts have not been run. It isn't legal, tax, safety or financial advice. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-logistics/cost-per-mile/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

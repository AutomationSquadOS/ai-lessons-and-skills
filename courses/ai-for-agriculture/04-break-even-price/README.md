# What a crop must sell for

**Lesson page:** [automationsquad.ai/learn/ai-for-agriculture/break-even-price/](https://automationsquad.ai/learn/ai-for-agriculture/break-even-price/)  
**Course:** [AI for agriculture](../README.md), lesson 4

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to know the price you need before somebody offers you one.

**Have ready:** last season's bills for one crop, and what you harvested.

## A good yield can still lose money

Say an acre costs you $520 in seed, fertilizer and fuel, $310 in land and machines, and $60 for your own time. It gives you 180. That's $4.94 for each one. Sell at $4.60 and you lose $62 an acre, on a crop that looked fine from the road.

## Steps

1. **Pick one crop and one acre.** Growing in beds? Use one bed as your "acre".
2. **Add up the bills.** The [crop cost sheet](https://automationsquad.ai/learn-files/ai-for-agriculture/crop-costs.csv) lists what people forget.
3. **Fill in the calculator.** It's [on this page](https://automationsquad.ai/learn/ai-for-agriculture/break-even-price/#tool). Then try a bad year.
4. **Send the request below.** For missing costs, not for the sums.

## Prompt: What did I leave out of this crop?

Paste your cost list as it is.

```text
Here are my costs for one acre of [crop] in [state]: [paste the list with amounts]

How I grow and sell it: [a few words: irrigated, hand-picked, sold by the box]
From a calculator: it costs me [ ] for each [bushel, pound, box]

1. List costs a farm like this often has that aren't on my list. Put the ones I most likely have first. Don't put a dollar amount on them
2. Point out anything that looks like it belongs to the whole farm and should be split between crops
3. Ask if I paid myself. If I didn't, ask how many hours
4. Ask me three questions about the number I'm least sure of
5. Give me two things to write down this season so next year's number is real

Don't redo my math. Don't guess next year's price or yield, and don't tell me what to plant.
```

## How to tell it worked

- You know your number for one crop.
- You counted your own time.
- You know how bad a bad year is.

An example written by Automation Squad, not a real result:

```text
Often missing, most likely first:
1. Boxes, labels and ties
2. The cooler's power
3. What you threw away after market
4. Repairs on the transplanter

Whole farm: insurance. You put all of it on tomatoes. Split it.

Your time: you said "evenings." How many, from May to September?

Least sure: yield. Did you count what you picked or what you sold?

Write down this year: boxes sold each week, and hours picking.
```

## If you get stuck

Don't know how to split the tractor? Split it by acres for now. A rough share beats leaving it out.

## More, when you need it

### What's a break-even price?

Everything an acre costs you, divided by what the acre gives you. University budgets also take off any government payment first, so do that if you get one. Below that price you pay people to take your crop.

### Why would I ever sell below it?

Because it's already grown. Once the seed and the land are paid for, anything over the cost of picking and hauling is better than leaving it in the field. It's a reason to change next year, not a plan.

### Where do I find costs to compare with?

Your state university probably publishes crop budgets each year. Search for your state, your crop and "enterprise budget". Use theirs to spot what you missed. Use yours to decide.

### What should I charge at market?

Start from your cost, then look at what others charge. Cornell's small farms guide adds your costs, your fixed bills and the profit you need, and divides by how many you'll sell. Then check if [the market itself pays](https://automationsquad.ai/learn/ai-for-agriculture/market-day/).

## Sources

- farmdoc daily: budgets and break-even prices: https://farmdocdaily.illinois.edu/2015/10/using-enterprise-budgets-compute-crop-breakeven.html
- Cornell Small Farms: pricing farm products: https://smallfarms.cornell.edu/resources/guide-to-farming/pricing-farm-products/

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the USDA, Purdue, Cornell, UC Davis, the University of Illinois and the other sources listed at the end of each lesson. The prompts and examples are ours, the farms and numbers in them are invented, and the prompts have not been run. It isn't agronomy, veterinary, legal or financial advice.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the USDA, Purdue, Cornell, UC Davis, the University of Illinois and the other sources listed at the end of each lesson. The prompts and examples are ours, the farms and numbers in them are invented, and the prompts have not been run. It isn't agronomy, veterinary, legal or financial advice. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-agriculture/break-even-price/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

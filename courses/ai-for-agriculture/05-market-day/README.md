# Is Saturday worth it?

**Lesson page:** [automationsquad.ai/learn/ai-for-agriculture/market-day/](https://automationsquad.ai/learn/ai-for-agriculture/market-day/)  
**Course:** [AI for agriculture](../README.md), lesson 5

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to see what a farmers market really pays you for an hour.

**Have ready:** last Saturday: what you took, what you paid and how long it took.

## $900 in the cash box isn't $900

Say you sold $900. Growing and packing it took 40% of that. The stall was $60, the trip $35 and your helper $80. That leaves $365 for 12 hours, counting Friday night. It's $30.42 an hour. Is that good? You're the one who was up at four.

## Steps

1. **Count all your hours.** Packing on Friday, driving, standing, unloading.
2. **Fill in the calculator.** It's [on this page](https://automationsquad.ai/learn/ai-for-agriculture/market-day/#tool). Do your best and worst Saturday.
3. **Do each market on its own.** One may be carrying the other.
4. **Send the request below.** It asks what you'd do with the day instead.

## Prompt: Should I keep this market?

Run the calculator first.

```text
Help me decide about a farmers market. Ask, don't tell.

The market: [day, how far, how long the season is]
From a calculator, a normal day: sales [ ], left over [ ], [ ] hours, [ ] an hour. Best day: [ ]. Worst day: [ ]
What I bring: [list]   What comes home with me: [list]
What else the market gives me: [box sign-ups, restaurant buyers, people I like]
What I'd do with that day: [ ]

1. Ask me up to five questions, one at a time
2. Lay out three choices next to each other: keep it, change it, drop it. For each, what would have to be true
3. Give me one change to test for three Saturdays, and the number to watch
4. Tell me what I seem to have decided already

Don't redo my math. Don't tell me what other farms earn. Don't promise more sales.
```

## How to tell it worked

- You know your hourly number.
- You're testing one thing.
- You picked the date you'll decide.

An example written by Automation Squad, not a real result:

```text
Keep it: true if the eight box sign-ups you got there stay another year. That's worth more than the lettuce.

Change it: true if you can leave at noon. You said the last hour sells $40.

Drop it: true if the restaurant takes what you'd have brought.

Test: no herbs for three Saturdays. Half of them come home. Watch your packing hours on Friday, not your sales.

You seem to have decided: you talked about the people for longer than the money. That counts.
```

## If you get stuck

Don't know what it costs to grow? Use 40% for now, which is only our example, and fix it with the [break-even calculator](https://automationsquad.ai/learn/ai-for-agriculture/break-even-price/#tool).

## More, when you need it

### How do I set my prices at market?

Know your own cost first. Oregon State's guide says a price has to cover at least what one more unit costs you, and that bigger sizes can cost less each: one pint for $4, six for $22.50. When something sells out first every week, try a higher price on that one.

### Should I drop prices at the end of the day?

It empties the truck, and it teaches people to come late. Try a "soup box" of odds and ends at one price instead.

### Can AI make my signs?

Yes, for the words: what it is, the price, one thing to cook. Keep it true. "Picked yesterday" only if it was. Words like "organic" have rules, so check before you print them.

## Sources

- Oregon State: how much can I charge for my farm products?: https://extension.oregonstate.edu/catalog/pub/em-9361-how-much-can-i-charge-my-farm-products

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the USDA, Purdue, Cornell, UC Davis, the University of Illinois and the other sources listed at the end of each lesson. The prompts and examples are ours, the farms and numbers in them are invented, and the prompts have not been run. It isn't agronomy, veterinary, legal or financial advice.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the USDA, Purdue, Cornell, UC Davis, the University of Illinois and the other sources listed at the end of each lesson. The prompts and examples are ours, the farms and numbers in them are invented, and the prompts have not been run. It isn't agronomy, veterinary, legal or financial advice. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-agriculture/market-day/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

# What isn't selling

**Lesson page:** [automationsquad.ai/learn/ai-for-retail/sell-through/](https://automationsquad.ai/learn/ai-for-retail/sell-through/)  
**Course:** [AI for retail](../README.md), lesson 4

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to see how fast an item sells, and how much will be left when you need the space.

**Have ready:** one item you suspect, how many came in and how many are left.

## 60 came in. 24 sold. Is that bad?

That's a sell-through of 40%. Six weeks in, you're selling 4 a week, so the other 36 need nine more weeks. If the spring stock lands in six, you'll still have 12 of them, and $216 of your money inside them. Now it's a decision, not a feeling.

## Steps

1. **Count the shelf and the back room.** The till's number is often wrong. Your eyes aren't.
2. **Fill in the calculator.** It's [on this page](https://automationsquad.ai/learn/ai-for-retail/sell-through/#tool).
3. **Do your ten slowest.** Write them on the [stock check sheet](https://automationsquad.ai/learn-files/ai-for-retail/stock-check.csv).
4. **Send the request below.** For reasons and things to try, not for the sums.

## Prompt: Why isn't this selling?

One item at a time.

```text
An item in my shop is slow. Help me work out why before I cut the price.

What it is: [plain words]
Price: [ ]   Where it sits in the shop: [ ]
From a calculator: sell-through [ ]%, [ ] sold a week, [ ] left, [ ] weeks until I need the space
What people say when they pick it up and put it back: [ ]
What sells well next to it: [ ]

1. Ask me up to five questions, one at a time. Start with things I can see: is it at eye level, is there a price on it, is there one open to touch?
2. Then give me three things to try this week that cost nothing, and what I should see if each one works
3. Tell me the one test to do first, and for how many days
4. Say when to stop trying and mark it down

Don't redo my numbers. Don't tell me what other shops sell, and don't say a fix will work.
```

## How to tell it worked

- You have a number for each slow item.
- You changed one thing, not four.
- You wrote down the date you'll look again.

An example written by Automation Squad, not a real result:

```text
Question 1: can people smell it without opening the box?

(You say no, they're sealed.)

Try this week:
1. Open one and put a "smell me" card on it. If that's the problem, people will pick it up more
2. Move six to the counter
3. Put it next to the matches you said sell well

First test: number 1, for seven days. Count how many sell. Last week it was 4.

Stop on the 20th. If it's still about 4 a week, mark it down.
```

## If you get stuck

New delivery in the middle? Count everything you've had in since you started, and use the date of the first one.

## More, when you need it

### What's a good sell-through rate?

It depends on the thing. Shopify's guide calls 70% to 80% good for goods you mean to sell in that period, and 40% to 60% a month or a quarter fine for things you always stock. Compare candles with candles, not with coats.

### Is it the same as inventory turnover?

Close cousins. Sell-through looks at one batch: how much of it has gone? Turnover looks at the whole shop over a year: how many times did you sell through your average stock? Use sell-through on Monday and turnover once a quarter.

### The number is good but I'm always out of stock

Then a high sell-through is bad news. You sold all ten in three days and had an empty hook for four weeks. Look at how long it took, not only the percent.

## Sources

- Shopify: sell-through rate, December 2026: https://www.shopify.com/retail/sell-through-rate

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the FTC, New York City, Google, Square, Shopify, the National Retail Federation and the other sources listed at the end of each lesson. The prompts and examples are ours, the shops and numbers in them are invented, and the prompts have not been run. It isn't legal, tax or accounting advice.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the FTC, New York City, Google, Square, Shopify, the National Retail Federation and the other sources listed at the end of each lesson. The prompts and examples are ours, the shops and numbers in them are invented, and the prompts have not been run. It isn't legal, tax or accounting advice. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-retail/sell-through/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

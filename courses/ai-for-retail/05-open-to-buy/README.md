# How much you can buy

**Lesson page:** [automationsquad.ai/learn/ai-for-retail/open-to-buy/](https://automationsquad.ai/learn/ai-for-retail/open-to-buy/)  
**Course:** [AI for retail](../README.md), lesson 5

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to know how much you can spend on new stock before the rep calls.

**Have ready:** next month's sales guess, what your stock is worth today and your open orders.

## Cash in the bank isn't a buying budget

Say you plan to sell $20,000 and mark down $1,000 next month. You have $42,000 on the shelves, $5,000 already on order, and you want to end with $38,000. That leaves $12,000 at your shelf prices, which is about $6,000 you'd pay. Spend more and it ends up in the back room.

## Steps

1. **Get four numbers.** Planned sales, stock today, stock you want at the end, and orders not yet here. All at shelf price.
2. **Fill in the calculator.** It's [on this page](https://automationsquad.ai/learn/ai-for-retail/open-to-buy/#tool).
3. **Keep some back.** For the thing that sells out. The example holds 15%, which is our pick, not a rule.
4. **Write the order, then send the request below.** Before you hit send, not after.

## Prompt: Argue with my order

Paste the order with supplier names and prices you've agreed to keep private taken out.

```text
I'm about to order stock for my shop. Be the careful friend who talks me out of bad buys.

What I can spend, from a calculator: [amount at cost]. I want to hold back: [amount]
The order: [item, how many, what I pay in total for each line]
What I know about sales of things like these: [paste units sold by item, no customer names]
What's already in the back room that's similar: [ ]

1. Add up my lines and show the total, so I can check it
2. Mark each line: "repeat" (I have sales to show for it), "test" (new to us) or "habit" (we always buy it and I gave you no numbers)
3. For each test line, ask how small the first order could be
4. Point at anything that looks like what I'm already stuck with
5. Ask me the three questions I seem to be avoiding

Don't tell me what's trending unless you can show me where and when you read it. Don't guess sales.
```

## How to tell it worked

- The order fits inside your number.
- Every new item is a small test.
- You can say why for each line.

An example written by Automation Squad, not a real result:

```text
Your lines add up to $5,480. Your limit after holding back is $5,100. You're $380 over.

Repeat: beeswax candles, cards.
Test: ceramic planters. Nothing like it in your sales.
Habit: tea towels. You gave me no numbers.

Looks familiar: you said 40 small vases are still in the back. Planters go to the same shelf and the same buyer.

Questions:
1. Can you order 6 planters, not 24?
2. When did you last count the tea towels?
3. Is the free shipping worth $380 of stock?
```

## If you get stuck

Got a minus number? You've already bought too much for the sales you planned. Cancel or delay an order, or clear something first.

## More, when you need it

### What does open to buy mean?

The money left for new stock in a period, after what you have and what's already coming. It's usually worked out at shelf prices, by month and by kind of product. Do it for the whole shop first.

### How do I guess next month's sales?

Start with the same month last year and ask what's different: a holiday that moved, a closed road, a new price. New shop? Use last month. A rough number you check beats no number.

### Can AI forecast it for me?

It can lay out last year next to this year and ask what changed. It doesn't know your street. Big chains feed years of sales from hundreds of stores into special software. Don't expect that from a chat.

### What about my cash?

Check it too. This tells you what the shelves can take. Your bank balance tells you what you can pay, and when the supplier wants it. The smaller one wins.

## Sources

- Shopify: open-to-buy plans: https://www.shopify.com/retail/open-to-buy-plans

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the FTC, New York City, Google, Square, Shopify, the National Retail Federation and the other sources listed at the end of each lesson. The prompts and examples are ours, the shops and numbers in them are invented, and the prompts have not been run. It isn't legal, tax or accounting advice.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the FTC, New York City, Google, Square, Shopify, the National Retail Federation and the other sources listed at the end of each lesson. The prompts and examples are ours, the shops and numbers in them are invented, and the prompts have not been run. It isn't legal, tax or accounting advice. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-retail/open-to-buy/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

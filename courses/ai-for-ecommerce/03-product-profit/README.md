# Check the profit first

**Lesson page:** [automationsquad.ai/learn/ai-for-ecommerce/product-profit/](https://automationsquad.ai/learn/ai-for-ecommerce/product-profit/)  
**Course:** [AI for ecommerce](../README.md), lesson 3

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to know what one order really leaves you, before you buy stock or ads.

**Have ready:** one product, and its real costs. Guesses are fine to start.

## Price minus cost isn't profit

You buy it for $12 and sell it for $40. That's $28, right? Now pay for the box, the postage, the card fee and the ad that brought them. Then one buyer in ten sends it back. In the example on this page, that $28 ends up as $6.94.

## Steps

1. **Fill in the calculator.** It's [on this page](https://automationsquad.ai/learn/ai-for-ecommerce/product-profit/#tool). Change every number to yours.
2. **Look at the ad line.** That's the most you can pay for one sale before you lose money.
3. **Make it worse on purpose.** Double the returns. Raise postage by $2. Still above zero?
4. **Then send the request below.** Use AI for the questions you forgot, not for the sums.

## Prompt: Talk me out of this product

Run the calculator first and paste the result.

```text
I'm thinking of selling this: [product, in plain words]
Who would buy it: [person and reason]

My numbers for one order, from a calculator: price [ ], product cost [ ], shipping I pay [ ], fees [ ], ads [ ], returns per 100 orders [ ], what's left [ ].

Act like a careful shop owner who has been burned before. Don't redo my math. Do this:
1. Name the three numbers above that I'm most likely to have wrong, and how to check each one this week
2. List costs I may have missed for this kind of product: breakage, storage, samples, duties, safety testing, insurance
3. Tell me why a buyer might send it back
4. Give me the cheapest test I can run before I order in bulk, and the result that should make me stop

If you need a fact you don't have, such as a duty rate or a safety rule, tell me where to look it up. Don't guess it, and don't tell me what demand is.
```

## How to tell it worked

- What's left is above zero after ads and returns.
- You know your break-even price.
- You wrote down what would make you stop.

An example written by Automation Squad, not a real result:

```text
Most likely wrong:
1. Shipping. You used one price, but a boxed lamp may be charged by size, not weight. Pack one and get a quote.
2. Returns. You put 3 in 100. Glass arrives broken. Ask your supplier for their breakage rate.
3. Ads at $5. You haven't run one yet, so that's a hope.

Missed: spare boxes, a safety listing for the plug, and replacing broken shades.

Cheapest test: buy six, sell them at full price, and mail two to friends in other states.
Stop if: more than one arrives broken, or what's left drops under $4.
```

## If you get stuck

Don't know your ad cost? Divide last month's ad spend by the orders it brought. No ads yet? Look at the "most you could spend" number and ask if you'd get a buyer for that.

## More, when you need it

### What fees should I use?

Use the ones on your own statement. As a guide, Shopify's US page listed these for online card payments on December 31, 2026:

| Shopify plan | Card fee online |
| --- | --- |
| Basic | 2.9% + 30 cents |
| Grow | 2.7% + 30 cents |
| Advanced | 2.5% + 30 cents |

### How many returns should I expect?

The National Retail Federation estimated that 19.3% of online sales would come back in 2025. That's across all stores. Clothes run differently from candles, so use your own number as soon as you have one.

### Can AI tell me what will sell?

It can suggest ideas. It can't see demand unless it looks something up, and it will sound sure either way. Selling a few is better proof than any chat.

### When should I reorder?

That's a different sum. Use our [reorder calculator](https://automationsquad.ai/tasks/ecommerce/#reorder).

## Sources

- Shopify: US plans and card rates: https://www.shopify.com/pricing
- National Retail Federation: 2025 returns: https://nrf.com/media-center/press-releases/consumers-expected-to-return-nearly-850-billion-in-merchandise-in-2025

This course was written with AI help, using Claude, which Anthropic makes. The facts come from Shopify, Google, OpenAI, Etsy, the FTC and the other sources listed at the end of each lesson. The prompts and examples are ours, the stores in them are invented, and the prompts have not been run. It isn't legal or tax advice.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from Shopify, Google, OpenAI, Etsy, the FTC and the other sources listed at the end of each lesson. The prompts and examples are ours, the stores in them are invented, and the prompts have not been run. It isn't legal or tax advice. Facts checked December 31, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-ecommerce/product-profit/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

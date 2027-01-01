# How much to order

**Lesson page:** [automationsquad.ai/learn/ai-for-supply-chain/how-much-to-order/](https://automationsquad.ai/learn/ai-for-supply-chain/how-much-to-order/)  
**Course:** [AI for supply chain](../README.md), lesson 9

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to pick an order size on purpose, and see what the supplier's minimum costs you.

**Have ready:** how many you sell in a year, and what one costs you when it's here.

## The big order has a price too

Small orders cost you in fees and freight. Big ones cost you in shelf space, dust and money you can't use. In the middle is the cheapest size, and it's called the economic order quantity. The good part: the cost hardly moves when you're near it. So you don't need the perfect number. You need to not be way off.

## Steps

1. **Find last year's sales for one product.** Real ones. If it's growing, use the last three months times four.
2. **Get your [landed cost](https://automationsquad.ai/learn/ai-for-supply-chain/landed-cost/).** Not the price on the quote.
3. **Fill in the calculator.** It's [on this page](https://automationsquad.ai/learn/ai-for-supply-chain/how-much-to-order/#tool). Put in the supplier's minimum.
4. **Look at how long it lasts.** More than it will keep, or more than you dare? Order less.
5. **Send the request below.** It looks for reasons the number is wrong.

## Prompt: Argue with my order size

It asks questions. The calculator does the number.

```text
I'm about to order stock. Don't tell me how many to buy. Help me find out if my number is wrong.

Product: [ ]. Sold last year: [ ]. Sold in each of the last six months: [list]. In stock now: [ ]. Already on order: [ ].
From a calculator: cheapest order size [ ], supplier's minimum [ ], money tied up in one order [ ], and it lasts [ ] months.

1. Look at the six months. Is it steady, going up, going down or seasonal? Show me the numbers that say so
2. Ask me five questions, one at a time, about what could make next year different. Check: one big customer, a season, a new version, shelf life, a price rise, slow suppliers
3. List three ways I'd end up with too many, and the first sign of each one
4. List two ways I'd run out, and the first sign of each one
5. Write a polite email asking the supplier for a smaller first order, two deliveries from one order, or a mix of colors to reach the minimum

Don't make a forecast. Don't round my numbers.
```

## How to tell it worked

- You know how many months one order lasts.
- You know what the minimum costs you.
- You asked for a smaller one.

An example written by Automation Squad, not a real result:

```text
Going down, a little: 230, 224, 215, 205, 190, 186.

First question: who buys the most, and what share is that?

(You said one chain buys 40%.)

Too many, if: the chain changes its range. First sign: they skip one order.

Run out, if: the ship is three weeks late in spring. First sign: no ship date by February 1.

"We'd like to order 1,000. Could you make them all now and send 600 first, then 400 in eight weeks?"
```

## If you get stuck

Don't know what it costs to keep stock? Start with 25% of its cost a year. That's a guess for rent, insurance, damage and money, so put in yours when you have it.

## More, when you need it

### How do I work out EOQ by hand?

Two times yearly sales, times the cost of placing one order. Divide that by the cost of keeping one piece for a year. Then take the square root. It assumes steady sales, so don't use it for Christmas lights.

### Which products should I do first?

Sort your list by yearly sales in dollars, biggest first. Usually a few products at the top make most of the money. Call those A and check them often. The long tail is C, and a rough number is fine. That's ABC analysis, and now you've done it.

### When should I place the order?

Before you run out, by as long as it takes to arrive, plus some spare. The [reorder calculator](https://automationsquad.ai/tasks/ecommerce/#reorder) does that one.

### Why not let AI choose?

Researchers gave chatbots a classic stock problem. Where people order too many of a low-profit item, GPT-4 ordered even more. It explains itself nicely, and it's still off.

### I already have too much

See [when to mark it down](https://automationsquad.ai/learn/ai-for-retail/markdowns/). Or ask the supplier to swap it, or sell it as a bundle with something that moves.

## Sources

- University of Houston: inventory management (PDF): https://www.bauer.uh.edu/egardner/3301H%20Operations%20Management/OM%20Text/3INVENTORY%20MANAGEMENT-1.pdf
- AI chatbots making stock decisions, 2025 study: https://arxiv.org/html/2512.12552v1

This course was written with AI help, using Claude, which Anthropic makes. The facts come from US customs law and guidance, the FBI, a university operations text, published studies and the other sources listed at the end of each lesson. The prompts and examples are ours, the companies and numbers in them are invented, and the prompts have not been run. It isn't customs, legal, tax or financial advice. A licensed customs broker can give you that.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from US customs law and guidance, the FBI, a university operations text, published studies and the other sources listed at the end of each lesson. The prompts and examples are ours, the companies and numbers in them are invented, and the prompts have not been run. It isn't customs, legal, tax or financial advice. A licensed customs broker can give you that. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-supply-chain/how-much-to-order/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

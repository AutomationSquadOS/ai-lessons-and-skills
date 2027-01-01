# A purchase order with no blanks

**Lesson page:** [automationsquad.ai/learn/ai-for-supply-chain/purchase-order/](https://automationsquad.ai/learn/ai-for-supply-chain/purchase-order/)  
**Course:** [AI for supply chain](../README.md), lesson 7

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to send an order nobody can read two ways.

**Have ready:** an order you're about to place.

## "The blue one" isn't an order

Which blue? Packed how? Here by when? A purchase order is the page you both point at when something goes wrong. Once the supplier says yes, it may be a contract. So let AI play the supplier who takes everything the wrong way, before the real one does.

## Steps

1. **Fill in the [purchase order](https://automationsquad.ai/learn-files/ai-for-supply-chain/purchase-order.md).** The boxes are there. Leave none empty.
2. **Send the request below.** With names and prices off if you like. It looks for holes.
3. **Fix the top three.** Then send it, and ask for a yes in writing.
4. **Compare the answer with your order.** Use part two of the request. Suppliers change dates in the confirmation and don't mention it.
5. **Put the ship date in your calendar.** And a reminder two weeks before.

## Prompt: Find the holes in my purchase order

Part one before you send it. Part two when they answer.

```text
PART ONE. Here is a purchase order I'm about to send: [paste]

Read it like a tired supplier who will take the easy way if it isn't written down.
1. List everything that's missing or can be read two ways. Check: item, size, color, material, quantity and unit, price and currency, packaging, labels, ship date or arrival date, delivery term and place, how it's shipped, payment terms, what counts as a bad piece, what happens if it's late, who to ask
2. For each one, write the exact line I should add, with a [blank] for anything only I know
3. Put the three most expensive ones first

PART TWO. Here is their confirmation: [paste when you have it]
Compare it with my order, line by line: item, quantity, price, dates, terms, address. Write SAME, CHANGED or MISSING, with the exact words from both. Then write a short, friendly email about each change.

Don't add terms I didn't ask for. Don't call it legal advice. If a line belongs in front of a lawyer, say so.
```

## How to tell it worked

- A stranger could fill the order from the page.
- The date says ship or arrive.
- You have their yes in writing.

An example written by Automation Squad, not a real result:

```text
Most expensive first:
1. "Deliver March 10." Ships on March 10, or here on March 10? Add: "Goods arrive at [ADDRESS] by March 10."
2. No limit for bad pieces. Add: "If more than [ ]% fail our check, you replace them at your cost."
3. "Navy" has no color number. Add: "Color: [NUMBER], same as the sample we approved on [DATE]."

Their answer:
| Quantity | 1,000 | 1,000 | SAME
| Ship date | February 3 | "on or about Feb 17" | CHANGED

"Thanks for confirming. Your note says February 17 and our order says February 3. Which one can you promise?"
```

## If you get stuck

Does it want 40 changes? Say: "Only the ones that could cost me more than $100."

## More, when you need it

### What has to be on a purchase order?

A number, the date, who's buying and selling, where to send it and the bill, what, how many, the price, shipping, the date you need it, payment terms, and a name that approves it. The [template](https://automationsquad.ai/learn-files/ai-for-supply-chain/purchase-order.md) has them all.

### What does net 30 mean?

You pay within 30 days of the invoice date. Ask if it starts from the invoice, the shipping date or the day it arrives. With a ship in the middle, that's a month of difference.

### How much should I pay up front?

That's between you and them. Many factories want part now and the rest before it ships. Try to hold the last part until somebody has checked the goods. Whatever you agree on, write it on the order.

### Purchase order or invoice?

You send the order to buy. They send the invoice to be paid. When the invoice comes, its numbers should match the order. Here's [how to check that by hand or with automation](https://automationsquad.ai/tasks/finance/).

## Sources

- US Chamber of Commerce: how to write a purchase order: https://www.uschamber.com/co/grow/sales/how-to-write-purchase-order

This course was written with AI help, using Claude, which Anthropic makes. The facts come from US customs law and guidance, the FBI, a university operations text, published studies and the other sources listed at the end of each lesson. The prompts and examples are ours, the companies and numbers in them are invented, and the prompts have not been run. It isn't customs, legal, tax or financial advice. A licensed customs broker can give you that.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from US customs law and guidance, the FBI, a university operations text, published studies and the other sources listed at the end of each lesson. The prompts and examples are ours, the companies and numbers in them are invented, and the prompts have not been run. It isn't customs, legal, tax or financial advice. A licensed customs broker can give you that. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-supply-chain/purchase-order/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

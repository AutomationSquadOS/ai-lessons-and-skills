# Compare quotes that don't match

**Lesson page:** [automationsquad.ai/learn/ai-for-supply-chain/compare-quotes/](https://automationsquad.ai/learn/ai-for-supply-chain/compare-quotes/)  
**Course:** [AI for supply chain](../README.md), lesson 4

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to ask three suppliers the same thing and put the answers side by side.

**Have ready:** one product, and two or three suppliers to ask.

## $4.20 and $4.65 can be the same price

One quote is for the product at the factory door. The other one has the box, the printing and the trip to the port in it. Now the cheap one isn't cheap. You can fix half of this before it starts: send everybody the same page, with the same blanks.

## Steps

1. **Fill in the [quote request](https://automationsquad.ai/learn-files/ai-for-supply-chain/quote-request.md).** Also called an RFQ. Same page for everyone.
2. **Give one date for answers.** And one person to send them to.
3. **Send the request below.** Paste the quotes as Supplier A, B and C.
4. **Check each number against the quote.** AI reads "per carton" as "per piece" now and then.
5. **Ask about the blanks.** Then copy the numbers into the [comparison sheet](https://automationsquad.ai/learn-files/ai-for-supply-chain/quote-comparison.csv).

## Prompt: Put these quotes side by side

Take the company names off first.

```text
Here are quotes for the same product from [number] suppliers. Names are taken off.

What I asked for: [paste your request]
Supplier A: [paste]
Supplier B: [paste]
Supplier C: [paste]

Make a table with one column for each supplier and these rows: price, what the price is for (piece, pack, carton), smallest order, price at [my quantity], what's in the price (packaging, printing, testing), tooling or setup fees, samples, delivery term and place, days to make it, payment terms, currency, how long the quote is good.

Copy the exact words from each quote. If it isn't there, write NOT STATED. Don't work out a price yourself. If two quotes use different units, say so and leave the sum to me.

Then:
1. List where a supplier quoted something different from what I asked for
2. Write one short email to each supplier that asks only for what's missing
3. Write one honest line I can use to ask each one for a better price, such as a bigger order or a later date

Don't pick a winner. Don't tell me what the product should cost.
```

## How to tell it worked

- Every supplier has the same rows.
- No blanks are left.
- All the prices are for the same unit and the same place.

An example written by Automation Squad, not a real result:

```text
| | A | B | C |
| Price | $4.20 | $4.65 | $50.40 |
| For | piece | piece | carton of 12 |
| Smallest order | 1,000 | 500 | 100 cartons |
| Box and printing | NOT STATED | "included" | NOT STATED |
| Delivery term | EXW factory | FOB port | FOB port |

Not what you asked for: C quoted a 500 ml bottle. You asked for 600.

To A: "Thanks for the quote. Is the gift box in the $4.20? And what's the price FOB, please?"

To ask for less: "If we order 2,000 and take them in March, what can you do?"
```

## If you get stuck

Is it mixing up two suppliers? Do one quote at a time, then ask for the table.

## More, when you need it

### What do EXW, FOB and DDP mean?

They're Incoterms, short codes that say who handles which part of the trip. EXW: you collect it at their door. FOB: they get it onto the ship, and you take it from there. DDP: they bring it to you with import clearance done. Always write the place after the code.

### RFQ, RFP, RFI?

An RFQ asks for a price on something you can describe. An RFP asks for a plan. An RFI asks what's out there. Buying bottles? It's an RFQ.

### Somebody sent us an RFQ

Then you need [how to read an RFQ](https://automationsquad.ai/learn/ai-for-manufacturing/rfq-review/), from our manufacturing course.

### Is the cheapest one a bad idea?

Not always. Put all of them through the [landed cost calculator](https://automationsquad.ai/learn/ai-for-supply-chain/landed-cost/#tool) first. Then ask the cheap one why.

## Sources

- International Trade Administration: Incoterms: https://trade.gov/know-your-incoterms
- UPS: what each Incoterm covers: https://www.ups.com/us/en/supplychain/resources/incoterms-2020

This course was written with AI help, using Claude, which Anthropic makes. The facts come from US customs law and guidance, the FBI, a university operations text, published studies and the other sources listed at the end of each lesson. The prompts and examples are ours, the companies and numbers in them are invented, and the prompts have not been run. It isn't customs, legal, tax or financial advice. A licensed customs broker can give you that.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from US customs law and guidance, the FBI, a university operations text, published studies and the other sources listed at the end of each lesson. The prompts and examples are ours, the companies and numbers in them are invented, and the prompts have not been run. It isn't customs, legal, tax or financial advice. A licensed customs broker can give you that. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-supply-chain/compare-quotes/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

# Three papers, one story

**Lesson page:** [automationsquad.ai/learn/ai-for-supply-chain/shipping-papers/](https://automationsquad.ai/learn/ai-for-supply-chain/shipping-papers/)  
**Course:** [AI for supply chain](../README.md), lesson 8

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to catch a wrong number on the invoice before customs does.

**Have ready:** the order, the invoice and the packing list for one shipment.

## 1,000 on one page, 980 on the next

The order, the commercial invoice and the packing list have to tell the same story. When they don't, your box can sit at the port while you pay for the parking. Ask your supplier for the papers before the goods leave. A typo is easy to fix on a Tuesday, and hard to fix on a ship.

- **Commercial invoice:** who, what, how many, the price, the currency, where it was made.
- **Packing list:** what's in each box, how many boxes, weight and size.
- **Purchase order:** what you really asked for.

## Steps

1. **Ask for drafts before they ship.** Or send them our blank [invoice](https://automationsquad.ai/learn-files/ai-for-supply-chain/commercial-invoice.md) and [packing list](https://automationsquad.ai/learn-files/ai-for-supply-chain/packing-list.csv).
2. **Send the request below.** With the three papers, bank details blacked out.
3. **Count one thing yourself.** Add up the pieces on the packing list. It should be the number on the invoice.
4. **Show your customs broker.** They see what customs will stop at.
5. **Send the fixes in one email.** Ask for new papers, not for a promise.

## Prompt: Do these three papers match?

Black out bank details first.

```text
Attached are a purchase order, a commercial invoice and a packing list for one shipment to [country]. Compare them. Don't fix anything yourself.

1. Make a table with these rows: seller, buyer, ship-to address, each item, quantity, unit, price for one, total, currency, country of origin, delivery term and place, number of boxes, weight, dates, order number. One column for each paper. Copy what each one says, word for word
2. Mark each row MATCH, DIFFERENT or NOT ON THIS PAPER. If you can't read something, write CAN'T READ. Never guess a number
3. List descriptions a stranger wouldn't understand, such as "parts" or "samples", and what fact is missing
4. Check if freight and insurance are on their own lines
5. Write one email to the supplier with each fix, numbered, and ask for corrected papers before the goods leave

Don't tell me the value or the country to put down. Those have to be the true ones. Don't say it will clear customs.
```

## How to tell it worked

- The piece count is the same on all three.
- A stranger knows what's in the box.
- The fixes were done before it shipped.

An example written by Automation Squad, not a real result:

```text
| | Order | Invoice | Packing list |
| Bottles | 1,000 | 1,000 | 980 | DIFFERENT
| Price | $4.20 | $4.20 | not on this paper | MATCH
| Made in | not stated | CAN'T READ | not stated |
| Order number | PO-118 | PO-113 | PO-118 | DIFFERENT

Too short: "Bottles, steel." Add the size, what they're for and how many walls.

"Hello, please fix these before the goods leave:
1. Packing list says 980 pieces. We ordered 1,000. Which is right?
2. Invoice shows order PO-113. Ours is PO-118.
3. Please write the country of origin clearly."
```

## If you get stuck

Blurry photo? Ask the supplier for the original file. AI fills in blurry numbers, and it does it with confidence.

## More, when you need it

### What does US customs want on the invoice?

Among other things: where it's going in, who bought and sold it and when, a full description, quantities, the price and currency of each item, every charge by name, and the country of origin. It has to be in English or have a translation.

### They offered to write a lower price

Say no. The value has to be the true one, and it's you who answers for it. A false number can mean penalties that make the duty look small.

### I gave the factory a mold. Does that count?

It can. US rules ask for the value of things you supplied to make the goods, if it isn't in the price. Tell your broker about molds, designs and materials you paid for.

### What about the bill of lading?

That's the carrier's paper for the trip. Our logistics course has [a template and a check](https://automationsquad.ai/learn/ai-for-logistics/bill-of-lading/).

## Sources

- US rule on import invoices: 19 CFR 141.86: https://www.ecfr.gov/current/title-19/chapter-I/part-141/subpart-F/section-141.86
- Foley: what importers answer for, December 2026: https://www.foley.com/insights/publications/2026/12/customs-101-part-2-what-every-importer-should-know-about-exercising-reasonable-care-in-import-operations/

This course was written with AI help, using Claude, which Anthropic makes. The facts come from US customs law and guidance, the FBI, a university operations text, published studies and the other sources listed at the end of each lesson. The prompts and examples are ours, the companies and numbers in them are invented, and the prompts have not been run. It isn't customs, legal, tax or financial advice. A licensed customs broker can give you that.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from US customs law and guidance, the FBI, a university operations text, published studies and the other sources listed at the end of each lesson. The prompts and examples are ours, the companies and numbers in them are invented, and the prompts have not been run. It isn't customs, legal, tax or financial advice. A licensed customs broker can give you that. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-supply-chain/shipping-papers/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

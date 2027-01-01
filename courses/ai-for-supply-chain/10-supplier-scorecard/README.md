# Keep them or drop them

**Lesson page:** [automationsquad.ai/learn/ai-for-supply-chain/supplier-scorecard/](https://automationsquad.ai/learn/ai-for-supply-chain/supplier-scorecard/)  
**Course:** [AI for supply chain](../README.md), lesson 10

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to score a supplier on what happened, not on how nice they are.

**Have ready:** your last five to ten orders from one supplier.

## "Always late" turned out to be 3 in 10

We remember the bad order and forget the nine that were fine. Or the other way around, because they send a card at New Year. Four numbers fix that. Write them down for ten orders and you'll know if it's time to talk, to thank them, or to find a second one.

| What to score | How | Weight to start with |
| --- | --- | --- |
| On time | Orders that came by the promised date, out of all | 40 |
| Nothing wrong with it | Good pieces, out of all you got | 30 |
| Complete | Orders with the right items and number, out of all | 20 |
| Answers | Questions answered within two days, out of all | 10 |

## Steps

1. **Get the last ten orders.** Promised date, real date, how many, how many bad.
2. **Fill in the [scorecard](https://automationsquad.ai/learn-files/ai-for-supply-chain/supplier-scorecard.csv).** The sheet adds it up. Change the weights if something matters more to you.
3. **Send the request below.** It writes the email, with facts and no temper.
4. **Agree on one thing to fix.** With a number and a date.
5. **Score again in three months.** Same sheet, next column.

## Prompt: Write to my supplier about their score

Say "Supplier A" in the chat. Put the name in later.

```text
Here are the facts about one supplier's last [number] orders: [paste the rows, no company name]
Their score from my sheet: on time [ ]%, good pieces [ ]%, complete [ ]%, answers [ ]%.
What I did that may have caused some of it: [late payment, changed the order, rushed it]
What I want: [for example: ship dates they can keep]

1. Tell me what the orders show, and what they don't. Ten orders isn't many
2. Say if there's a pattern: one product, one month, one kind of mistake
3. List what might be my fault. Be honest
4. Write an email under 150 words. Start with something true that they do well. Then two facts with dates. Then one thing I want, with a number and a date. End with a question
5. Write three questions for a call, in case the real reason is one I can't see

No threats. No "we value our partnership". Simple words, because English may not be their first language. Don't change my numbers.
```

## How to tell it worked

- The score comes from orders, not from memory.
- You asked for one thing.
- You checked your own part first.

An example written by Automation Squad, not a real result:

```text
What it shows: 3 of 10 were late, all with the printed box. Plain boxes were on time.

Your part: in two of the three, you approved the print four days late.

"Hello,

The bottles are good. Only 6 of 4,000 had a problem this year.

Three orders came late: May 12 (9 days), July 3 (6 days) and September 20 (11 days). All had the printed box.

From February, I'd like 9 of 10 orders to ship on the promised date. I will approve the print within one day.

What do you need from us to do that?"
```

## If you get stuck

No promised dates to compare with? That's the first thing to fix. Put one on your next [purchase order](https://automationsquad.ai/learn/ai-for-supply-chain/purchase-order/).

## More, when you need it

### What's a good score?

There's no official one. Score all your suppliers the same way and compare them with each other, and with their own last score. The direction tells you more than the number.

### Should I show it to them?

Yes, if it's fair. Most want to know. Show the orders behind it, not only the total.

### When should I look for somebody else?

Sooner than you need to. Having a second supplier for your top product is a lot calmer than finding one in a hurry. Start with [a quote request](https://automationsquad.ai/learn/ai-for-supply-chain/compare-quotes/).

## Sources

- Amazon Business: building a vendor scorecard: https://business.amazon.com/en/blog/vendor-scorecard

This course was written with AI help, using Claude, which Anthropic makes. The facts come from US customs law and guidance, the FBI, a university operations text, published studies and the other sources listed at the end of each lesson. The prompts and examples are ours, the companies and numbers in them are invented, and the prompts have not been run. It isn't customs, legal, tax or financial advice. A licensed customs broker can give you that.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from US customs law and guidance, the FBI, a university operations text, published studies and the other sources listed at the end of each lesson. The prompts and examples are ours, the companies and numbers in them are invented, and the prompts have not been run. It isn't customs, legal, tax or financial advice. A licensed customs broker can give you that. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-supply-chain/supplier-scorecard/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

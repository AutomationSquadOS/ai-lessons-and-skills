# What it costs when it gets here

**Lesson page:** [automationsquad.ai/learn/ai-for-supply-chain/landed-cost/](https://automationsquad.ai/learn/ai-for-supply-chain/landed-cost/)  
**Course:** [AI for supply chain](../README.md), lesson 5

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to know what one piece really costs by the time it's on your shelf.

**Have ready:** a quote, a freight price and a duty rate from your broker.

## The $4.20 bottle costs $6.43

You buy 1,000 bottles at $4.20. Then there's the ship, the duty, two customs fees, the broker and the truck. Now each bottle costs $6.43. Nobody tricked you. It's only that the quote shows the first number, and your shelf price needs the last one.

| US customs fee | How much |
| --- | --- |
| Duty | A percent of the value. It depends on the code, the country and the day |
| Merchandise processing fee | 0.3464%, from $34.58 up to $670.86 a shipment, until September 30, 2027 |
| Harbor maintenance fee | 0.125%, if it comes by sea to a port that has it |

## Steps

1. **Get the duty rate from a person.** Your customs broker, for your code and country, with every extra tariff in it.
2. **Fill in the calculator.** It's [on this page](https://automationsquad.ai/learn/ai-for-supply-chain/landed-cost/#tool).
3. **Send the request below.** It finds costs that aren't on your list.
4. **Change the duty and look again.** Add 10 points. Would you still buy it?
5. **Write it on the [cost sheet](https://automationsquad.ai/learn-files/ai-for-supply-chain/landed-cost.csv).** When the real bills come in, fill in the next column.

## Prompt: What did I leave out of my landed cost?

Use the calculator for the sum.

```text
I import [product] from [country] to [city]. I buy [quantity] at a time. Delivery term on the quote: [for example FOB and the port].

Costs I have so far: [paste the list with amounts]
From a calculator: one piece costs me [ ] when it gets here, and I sell it for [ ].

1. List costs importers like me often have that aren't on my list, most likely first. Say who usually sends that bill. Don't put a dollar amount on them
2. Look at the delivery term. Which parts of the trip am I paying for that the quote doesn't include?
3. List what could make this shipment cost more after it leaves, such as storage, an exam or a wrong form
4. Write six questions for my customs broker. One must ask for the full duty rate today, with every added tariff, for this code and country
5. Write three questions for the freight company about what their price leaves out

Don't give me a duty rate or a tariff code. Don't redo my math.
```

## How to tell it worked

- The duty rate came from a person, with a date on it.
- You know what's left on one piece.
- You know how big a duty rise you could take.

An example written by Automation Squad, not a real result:

```text
Often missing, most likely first:
1. Unloading and a pallet fee. The warehouse bills it
2. A customs exam, if they pick your box. Your broker passes it on
3. The bank's fee for sending money abroad
4. Pieces that arrive broken

FOB: you pay for everything after it's on the ship. The quote stops there.

Ask your broker: "What's the full duty rate today for this code from this country, with every added tariff, and is a change already planned?"

Ask the freight company: "Does this price get it to my door, or to the port?"
```

## If you get stuck

No duty rate yet? Try 0, 10, 25 and 50 and see where it stops being worth it. Then go ask.

## More, when you need it

### Why not ask AI for the duty rate?

Because it changes. A 10% duty on most imports ended on July 24, 2026, and a new one started that same day on goods from about 60 economies. More rates changed on January 1, 2027. A chatbot may be reading last spring's news.

### Is duty charged on the shipping too?

In the US, usually not. The value for duty leaves out international freight and insurance if they're listed separately. So ask your supplier to put them on their own lines. Other countries do it differently.

### I only bring in small packages

The US used to let in packages worth $800 or less with no duty. Customs ended that for now, for every country, and made it open-ended on June 24, 2026. Count duty on small ones too.

### Can I get old tariffs back?

Maybe. In February 2026 the Supreme Court threw out the tariffs that used emergency powers. In December a trade court told customs to open its refund process to importers who never sued. Customs has until about February 16, 2027 to build it. Ask your broker which of your shipments count.

## Sources

- CargoTrans: customs fees for fiscal year 2027: https://cargotransinc.com/blog/merchandise-processing-fee/
- US law on customs value: 19 USC 1401a: https://www.law.cornell.edu/uscode/text/19/1401a
- Argents: US tariff updates, December 2026: https://argents.com/us-tariff-updates/
- KPMG: the end of the $800 rule: https://kpmg.com/us/en/taxnewsflash/news/2026/06/cbp-suspends-de-minimis-exemption.html
- Steptoe: tariff refunds, December 2026: https://www.steptoe.com/en/news-publications/global-trade-and-investment-law-blog/tariff-litigation-update-cit-expands-access-to-ieepa-tariff-refunds-and-state-of-play-in-other-tariff-appeals.html

This course was written with AI help, using Claude, which Anthropic makes. The facts come from US customs law and guidance, the FBI, a university operations text, published studies and the other sources listed at the end of each lesson. The prompts and examples are ours, the companies and numbers in them are invented, and the prompts have not been run. It isn't customs, legal, tax or financial advice. A licensed customs broker can give you that.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from US customs law and guidance, the FBI, a university operations text, published studies and the other sources listed at the end of each lesson. The prompts and examples are ours, the companies and numbers in them are invented, and the prompts have not been run. It isn't customs, legal, tax or financial advice. A licensed customs broker can give you that. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-supply-chain/landed-cost/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

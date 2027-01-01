# Parts prices from one table

**Lesson page:** [automationsquad.ai/learn/ai-for-auto-repair-and-dealers/parts-markup/](https://automationsquad.ai/learn/ai-for-auto-repair-and-dealers/parts-markup/)  
**Course:** [AI for auto repair shops and car dealers](../README.md), lesson 9

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to price a $3 bulb and a $900 alternator without guessing.

**Have ready:** five parts you sold this week, with cost and price.

## 50% on top is not 50%

Buy for $60, add 50%, sell for $90. You keep $30 of $90, and that's 33%. To keep half, you'd have to charge $120. Markup counts from your cost, margin counts from the price. Mixing them up is an expensive mistake, and everybody has made it.

| Add to your cost | You keep |
| --- | --- |
| 25% | 20% |
| 50% | 33% |
| 100%, so double it | 50% |
| 150% | 60% |
| 200% | 67% |

## Steps

1. **Try a part in the calculator.** It's [on this page](https://automationsquad.ai/learn/ai-for-auto-repair-and-dealers/parts-markup/#tool).
2. **Set up the [price table](https://automationsquad.ai/learn-files/ai-for-auto-repair-and-dealers/parts-price-table.csv).** Small parts get more on top, big parts less.
3. **Send the request below.** With last month's parts.
4. **Everybody uses the same table.** Then nobody sets a price by looking at the customer's shoes.

## Prompt: Find the odd prices in my parts

Export last month's parts: name, cost, price, how many.

```text
Look at the parts my shop sold last month and find prices that don't fit.

My table: [paste: cost from, cost to, multiply by]
Parts: [paste: part, cost, price, quantity]

1. For each part work out price ÷ cost, and compare it with my table. List only the ones that are off by more than 10%, biggest dollar loss first
2. Work out margin for the month: (sales − cost) ÷ sales. Show the sum
3. What share of my parts dollars comes from parts under $20?
4. Which big parts would a customer look up online? What could I say when they ask about the price?
5. Ask me before you call something a mistake. It may be a warranty part or a favor

Use a script or a table for the sums if you can, and show three lines as an example. Don't invent what other shops charge.
```

## How to tell it worked

- You know your margin, not only your markup.
- One table hangs where parts get ordered.
- You can explain a price without getting red.

An example written by Automation Squad, not a real result:

```text
OFF THE TABLE
Alternator: cost $210, sold $230. Your table says $357. That's $127 on one part.

THE MONTH
(14,200 − 7,900) ÷ 14,200 = 44%

THEY'LL LOOK IT UP
Batteries. You could say: "Ours is in the car today, and if it fails we deal with it, not you."

ASK YOU
Three parts at zero. Warranty?
```

## If you get stuck

Afraid customers will walk? Most ask about the total, and if they can trust you. Show both clearly.

## More, when you need it

### What margin on parts is normal?

AutoZone's handbook for shops calls 50 to 59% average and 60% or more good. Tire Review shows a table that doubles parts from $50 to $100, adds half above that, and only 30% on an engine. Yours has to fit your town.

### The customer wants to bring their own part

You can say no. If you say yes, say first that you can't stand behind the part, only your work, and that your hours may cost more. Write it on the invoice.

### Should I show my cost?

No shop has to, and no store does it. Show the price, the brand and the guarantee.

## Sources

- Tire Review: markup or margin: https://www.tirereview.com/mark-up-vs-margin-knowing-the-difference-makes-a-difference-in-profits/
- AutoZone: handbook of shop numbers (PDF): https://www.autozone.com/cdn/images/B2B/Content/LandingPage/GYB/AutoZone_KPI_Handbook.pdf

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the FTC, NHTSA, California's Bureau of Automotive Repair and DMV, Cox Automotive, AutoZone, ALLDATA and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, the shop and the cars in the examples are invented, and the prompts have not been run. It isn't legal advice, and nothing here tells you that a car is safe to drive.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the FTC, NHTSA, California's Bureau of Automotive Repair and DMV, Cox Automotive, AutoZone, ALLDATA and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, the shop and the cars in the examples are invented, and the prompts have not been run. It isn't legal advice, and nothing here tells you that a car is safe to drive. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-auto-repair-and-dealers/parts-markup/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

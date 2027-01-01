# How big is it, really?

**Lesson page:** [automationsquad.ai/learn/ai-for-startups/market-size/](https://automationsquad.ai/learn/ai-for-startups/market-size/)  
**Course:** [AI for startups](../README.md), lesson 5

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to size your market by counting customers, and defend the number.

**Have ready:** a price, even a rough one.

## Count customers, not billions

"It's a $50 billion market and we only need 1%" is the line everybody has heard. Build it from the bottom: how many customers are there, and what would one pay in a year? Y Combinator's Michael Seibel likes that way better too, because it stops you from counting people who'd never buy.

| Letters | In plain words | How |
| --- | --- | --- |
| TAM | Everyone who has the problem | All customers × yearly price |
| SAM | The ones you can serve now | The right size, place or system |
| SOM | The ones you could win soon | People you can talk to × how many say yes |

## Steps

1. **Find a real count.** A census table, a trade group or a public list. Save the link.
2. **Fill in the calculator.** It's [on this page](https://automationsquad.ai/learn/ai-for-startups/market-size/#tool).
3. **Send the request below.** It hunts for the weak number.
4. **Say it as a sentence.** "There are 30,000 of them, and we can serve 12,000 today."

## Prompt: Attack my market number

Do the sums in the calculator first. AI checks the thinking.

```text
Check my market size like an investor who has heard a thousand of these. Don't redo the math.

Who has the problem: [who], count: [number], from: [link and year]
Share we can serve now: [ ]%, because: [reason]
Price per customer per month: $[ ], because: [what they pay today, or "a guess"]
New customers we talk to each month: [ ]
How many say yes: [ ]%, from: [real sales, or "a guess"]
My results: TAM $[ ], SAM $[ ], SOM after three years $[ ]

1. Mark each number FACT, FAIR GUESS or HOPE, with one reason
2. Say which one changes the answer most if it's wrong
3. Tell me where to find a better source for the count. Name the kind of source and what to search. Don't give me the number yourself unless you can link to it
4. Write the three questions an investor would ask about this slide
5. Write it as two spoken sentences, with no letters like TAM

Don't make the market bigger. If it's small, say what kind of company it would be a good size for.
```

## How to tell it worked

- The count has a link and a year.
- Your price comes from what people pay now.
- You can say it without the letters.

An example written by Automation Squad, not a real result:

```text
Price, $100 a month: FAIR GUESS. Two clinics said they pay about that for reminders.

Yes rate, 10%: HOPE. You haven't sold one.

Changes the answer most: the yes rate. At 5% you'd have half the customers.

Say it like this: "About 30,000 clinics have this problem, and 12,000 use a system we can plug into today. At $100 a month that's $14 million a year, so we'd need a second product."
```

## If you get stuck

No count anywhere? Count one town by hand, then multiply by how many towns like it there are. Show your work.

## More, when you need it

### My market looks small. Now what?

Some big investors look for a market over $1 billion, and Carta calls that a rough rule. Yours may still be a fine business. It just may not need that kind of money.

### Can I use a report's number?

As a second opinion. "A report says $4 billion" is weak by itself, because you can't explain how they got it. Your own count comes first.

### What growth should I show?

Show how many people you can talk to and how many say yes. The calculator does it that way on purpose. "We'll get 1%" skips the hard part.

## Sources

- Carta: TAM, SAM and SOM: https://carta.com/uk/en/learn/startups/metrics/market-size/
- Y Combinator: how to pitch your company: https://www.ycombinator.com/blog/how-to-pitch-your-company/

This course was written with AI help, using Claude, which Anthropic makes. The facts come from Y Combinator, Carta, CB Insights, DocSend, the IRS, the companies' own credit pages and the other sources listed at the end of each lesson. The prompts and examples are ours, the startup in them is invented, and the prompts have not been run. It isn't legal, tax or investment advice. Have a startup lawyer read anything about shares before you sign.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from Y Combinator, Carta, CB Insights, DocSend, the IRS, the companies' own credit pages and the other sources listed at the end of each lesson. The prompts and examples are ours, the startup in them is invented, and the prompts have not been run. It isn't legal, tax or investment advice. Have a startup lawyer read anything about shares before you sign. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-startups/market-size/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

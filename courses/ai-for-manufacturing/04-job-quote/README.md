# What a job really costs

**Lesson page:** [automationsquad.ai/learn/ai-for-manufacturing/job-quote/](https://automationsquad.ai/learn/ai-for-manufacturing/job-quote/)  
**Course:** [AI for manufacturing](../README.md), lesson 4

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to price a job so the setup, the scrap and your profit are all in it.

**Have ready:** one job you've already finished, with its real hours.

## Setup doesn't shrink with the order

In the example on this page, 100 parts come to $22.11 each. Cut the order to 50 and each part has to cost $27.70, because the three-hour setup is still three hours. Give the buyer both prices and let them choose.

## Steps

1. **Fill in the calculator.** It's [on this page](https://automationsquad.ai/learn/ai-for-manufacturing/job-quote/#tool). Change every number.
2. **Use your real shop rate.** Pay, benefits, rent, power and the machine, not only the wage.
3. **Run an old job through it.** Did you make money? That tells you which number you guess badly.
4. **Send the request below.** For the costs you forgot, not for the sums.

## Prompt: What did I leave out of this quote?

Run the calculator first and paste the result.

```text
I'm quoting a job. What it is, in plain words: [no customer name or part number]. Steps in order: [saw, mill, deburr, outside finish, inspect, pack].

From a calculator: good parts [ ], setup hours [ ], run minutes each [ ], shop rate [ ], material each [ ], scrap [ ]%, tooling and outside work [ ], margin [ ]%, price each [ ].

Be a careful estimator who has lost money on a job like this. Don't redo my math and don't tell me a market price. Do this:
1. List costs this kind of job often has that aren't above, such as programming, a fixture, a first article, gauges, certificates, packing, freight, a minimum charge at the finisher, or a second setup
2. Say which of my numbers is most likely too low, and how to check it on the floor today
3. Give me three questions for the person who'll run it
4. Write the quote as a short note: what's included, what isn't, our assumptions, how long the price is good for. Leave the numbers as blanks

If you're not sure about something, say so.
```

## How to tell it worked

- You know your price before you look at theirs.
- The quote says what isn't included.
- You compared one old job with what really happened.

An example written by Automation Squad, not a real result:

```text
Often missed: two hours of programming, soft jaws, and the finisher's minimum charge.

Most likely too low: 6 minutes each. That may be spindle time only. Time ten parts from pick-up to put-down.

Ask the operator:
1. How many can you load at once?
2. Where do you stop to measure?
3. What went wrong last time?

Not included: freight, and any change to the drawing after the order. Price good for [30] days.
```

## If you get stuck

Don't know your shop rate? Add a year of shop costs: pay, benefits, rent, power, machine payments, insurance and office. Divide by the hours you really bill, not the hours you're open. Your accountant can check it.

## More, when you need it

### Why can't I use the wage as my rate?

Because it's only part of the cost. In September 2026 the average US manufacturing employer paid $32.74 an hour in wages and another $16.19 in benefits. That's before rent, power or the machine.

### Is margin the same as markup?

No, and it costs shops money. The example costs $1,768.50. Add 20% and you charge $2,122.20, but you keep 16.7%. To keep 20%, you divide by 0.8 and charge $2,210.63. This calculator uses margin.

### How does it count scrap?

It makes enough extra to end up with your good parts. At 4% scrap, 100 good parts means starting 105. The extra parts use material and machine time, and both are in the price.

### Can AI give me a market price?

It'll give you a number, and it has no idea. It hasn't seen your machines or your buyer's other quotes. Your own old jobs are the best price guide you have.

## Sources

- BLS: employer costs, September 2026: https://www.bls.gov/news.release/archives/ecec_12162026.htm
- The Fabricator: estimating basics: https://www.thefabricator.com/thefabricator/article/shopmanagement/estimating-basics-and-quoting-jobs-in-custom-metal-fabrication

This course was written with AI help, using Claude, which Anthropic makes. The facts come from OSHA, the Bureau of Labor Statistics, ASQ, NIST, the federal rules and the other sources listed at the end of each lesson. The prompts and examples are ours, the shops and parts in them are invented, and the prompts have not been run. It isn't legal, export or safety advice.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from OSHA, the Bureau of Labor Statistics, ASQ, NIST, the federal rules and the other sources listed at the end of each lesson. The prompts and examples are ours, the shops and parts in them are invented, and the prompts have not been run. It isn't legal, export or safety advice. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-manufacturing/job-quote/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

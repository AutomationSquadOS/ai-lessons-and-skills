# Take it or pass?

**Lesson page:** [automationsquad.ai/learn/ai-for-logistics/is-the-load-worth-it/](https://automationsquad.ai/learn/ai-for-logistics/is-the-load-worth-it/)  
**Course:** [AI for logistics](../README.md), lesson 4

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to see what a load leaves you before you say yes.

**Have ready:** your [cost per mile](https://automationsquad.ai/learn/ai-for-logistics/cost-per-mile/) and one load you're looking at.

## $2.98 a mile, until you drive to it

A load pays $1,850 for 620 miles. That's $2.98 a mile, and it looks fine. But it's 110 miles away, so you drive 730. Now it's $2.53. Take off your costs, $45 in tolls and a 3% fee, and $209.20 is left for 16 hours of your day. Still yes? Maybe. Now you're deciding, not hoping.

## Steps

1. **Count the miles to get there.** And the miles home, if there's no load out of that town.
2. **Fill in the calculator.** It's [on this page](https://automationsquad.ai/learn/ai-for-logistics/is-the-load-worth-it/#tool). It shows the lowest pay that covers your costs.
3. **Send the request below.** It gives you the questions to ask on the phone.
4. **Decide before you call.** Write your lowest number down. It's harder to drop once it's on paper.

## Prompt: What should I ask about this load?

Run the calculator first.

```text
I'm looking at a load. Help me ask the right questions before I say yes. Don't tell me to take it.

The posting: [paste it, without names or phone numbers]
From a calculator: [ ] left after costs, [ ] an hour, and the lowest pay I can take is [ ]
My truck: [type, length, anything special]. Where I need to be after: [ ]

1. List what the posting doesn't say that could cost me money or time. Check: appointment times, who loads, weight, tarps or straps, pallet swaps, detention, layover, lumper fees, tracking apps, how and when they pay
2. Turn those into at most seven short questions, most costly first
3. Write one polite line that asks for more money. Give a true reason from what I told you, such as the empty miles
4. Write one line for turning it down and staying on good terms
5. Tell me if anything in the posting looks odd

Don't make up a market rate. If I need one, tell me to look it up.
```

## How to tell it worked

- You counted every mile.
- You know your lowest number.
- You asked about waiting before you agreed.

An example written by Automation Squad, not a real result:

```text
Ask:
1. Is the pickup a set time, or first come, first served?
2. When does detention start, and how much an hour?
3. Who unloads? If there's a lumper, who pays?
4. What does it weigh?
5. How many days until I'm paid?

For more money: "I'm 110 miles out, so I'm really running 730. Can you do 2,050?"

To pass: "I can't make it work at that. I'm in the area every Thursday, so keep my number."

Odd: it pays more than the others you showed me and says "call only." Check who they are first.
```

## If you get stuck

Every load comes out under your cost? Check your empty miles and your own number before you blame the market.

## More, when you need it

### Should I ever take a load under my cost?

Sometimes, to get out of a dead spot or get home. The truck payment is due if you sit, too. So compare it with fuel and wear for the trip, and with waiting. Just know you're doing it, and don't make it every week.

### How do I count waiting time?

Put all your hours in, not only driving. In a 2024 study, drivers were held up at nearly 4 in 10 stops, and only 55% of the bills for it got paid. The [rate confirmation lesson](https://automationsquad.ai/learn/ai-for-logistics/rate-confirmation/) has a log for it.

### Can AI tell me the going rate?

No. It may give you one, and it'll sound sure. Use your load board's rate tool, other carriers and your own past loads.

## Sources

- ATRI: truck driver detention study, September 2024: https://truckingresearch.org/wp-content/uploads/2024/09/ATRI-Costs-and-Consequences-of-Truck-Driver-Detention-09-2024.pdf

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the FMCSA, the American Transportation Research Institute, state tax offices and the other sources listed at the end of each lesson. The prompts and examples are ours, the companies and numbers in them are invented, and the prompts have not been run. It isn't legal, tax, safety or financial advice.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the FMCSA, the American Transportation Research Institute, state tax offices and the other sources listed at the end of each lesson. The prompts and examples are ours, the companies and numbers in them are invented, and the prompts have not been run. It isn't legal, tax, safety or financial advice. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-logistics/is-the-load-worth-it/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

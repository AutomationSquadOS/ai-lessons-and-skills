# An event budget with no surprises

**Lesson page:** [automationsquad.ai/learn/ai-for-events/event-budget/](https://automationsquad.ai/learn/ai-for-events/event-budget/)  
**Course:** [AI for events and venues](../README.md), lesson 4

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to know what it costs per guest, and how many tickets break even.

**Have ready:** a guess at the number of guests, and the quotes you have.

## Two kinds of cost, and a cushion

Some costs stay the same if ten people come or two hundred: the hall, the band. Others grow with each guest: food, chairs, drinks. Mix them up and your budget lies to you. Add a cushion on top. One guide for event organizers says 5 to 10%, set aside first.

- **Service charge and tax** can add a lot to a catering quote. Ask for the total.
- **Overtime** starts when the party is going well. Ask for the price per hour.
- **Everybody you feed counts,** the band and the photographer too.

## Steps

1. **Sort your costs in two piles.** Stays the same, or grows with guests.
2. **Put them in the calculator.** It's [on this page](https://automationsquad.ai/learn/ai-for-events/event-budget/#tool). Free event? Put 0 for the ticket.
3. **Move the lines into the [budget sheet](https://automationsquad.ai/learn-files/ai-for-events/event-budget.csv).** Quote, paid, still owed.
4. **Send the request below.** With your quotes. Take out the sellers' names.
5. **Look at it every time you say "oh, just add it".** That's how it grows.

## Prompt: What's missing from these quotes?

Call the sellers A, B and C.

```text
Read my event quotes and find what isn't in them. Don't add anything up. I have a calculator for that.

Event: [type], [number] guests, [start] to [end], [indoors or outdoors]
Quotes, sellers as A, B, C:
[paste the text]
What I think is included: [list]

1. For each quote: what's in it, in plain words
2. What's NOT in it that usually costs extra at an event like mine: service charge, tax, delivery, setup, cleanup, overtime, cake cutting, corkage, power, parking, staff meals, deposits
3. Lines I may be paying twice, because two sellers both list them
4. Words that let the price go up later. Quote them exactly
5. A short email to each seller with my questions. Ask for one number: the total, with everything

If a quote is unclear, say "not clear". Don't guess a price and don't tell me what's normal in my town.
```

## How to tell it worked

- Every seller gave you one total.
- Service charge and tax are in your budget.
- You know how many guests you can't go over.

An example written by Automation Squad, not a real result:

```text
SELLER A (food)
In it: dinner, two servers, plates.
Not in it: service charge, tax, cake cutting.
Can go up: "menu prices subject to change until 30 days prior".

PAYING TWICE?
Tablecloths are in A and in C.

EMAIL TO A
"Could you send one total for 120 guests, with service, tax and anything else we'd see on the last bill? Who pays if we run an hour late?"
```

## If you get stuck

Over budget? Cut guests before you cut food. Each person you don't invite takes a meal, a chair and drinks with them.

## More, when you need it

### What does a wedding cost?

The Knot asked 10,474 US couples who married in 2025. The average was $34,000 for 117 guests, or $292 each. Averages are pulled up by big weddings, so don't treat it as a goal.

### Do I have to show fees in the ticket price?

For concerts, games, theater and other live shows in the US, yes. Since May 12, 2025, the price you show has to include every fee people can't avoid.

### Service charge or tip?

They aren't the same. A service charge may stay with the company. Ask who gets it before you tip on top.

## Sources

- The Knot Worldwide: 2026 Real Weddings Study: https://www.theknotww.com/press-releases/the-knot-worldwide-unveils-2026-real-weddings-study
- TickPick: event budgets and the cushion: https://www.tickpick.com/blog/organizer/event-budget-guide
- FTC: fees on live-event tickets: https://www.ftc.gov/business-guidance/resources/rule-unfair-or-deceptive-fees-frequently-asked-questions

This course was written with AI help, using Claude, which Anthropic makes. The facts come from The Knot, Cvent, Amadeus, PCMA, the ADA National Network, the NIAAA, Ohio's attorney general and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, Copperline Events is invented, and the prompts have not been run. It isn't legal, insurance or medical advice.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from The Knot, Cvent, Amadeus, PCMA, the ADA National Network, the NIAAA, Ohio's attorney general and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, Copperline Events is invented, and the prompts have not been run. It isn't legal, insurance or medical advice. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-events/event-budget/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

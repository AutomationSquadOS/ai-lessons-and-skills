# How much to drink? I mean, to buy

**Lesson page:** [automationsquad.ai/learn/ai-for-events/drink-calculator/](https://automationsquad.ai/learn/ai-for-events/drink-calculator/)  
**Course:** [AI for events and venues](../README.md), lesson 11

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to buy the right drinks, and get people home safe.

**Have ready:** how many guests drink, and for how many hours.

## About one drink an hour, for the people who drink

That's the rule of thumb The Knot gives. So count the drinkers, not the guest list. 90 drinkers for five hours is about 450 drinks. Add 10%, split it between wine, beer and liquor, and round up. [The calculator](https://automationsquad.ai/learn/ai-for-events/drink-calculator/#tool) does the sums.

| Container | Drinks in it |
| --- | --- |
| Wine, 750 ml | 5, at 5 ounces each |
| Beer, 12 ounces | 1 |
| Liquor, 750 ml | 16, at 1.5 ounces each |

## Steps

1. **Count who drinks.** Leave out children, drivers and people who don't.
2. **Put it in the calculator.** It's [on this page](https://automationsquad.ai/learn/ai-for-events/drink-calculator/#tool).
3. **Ask the shop if you can return closed bottles.** Get the answer in writing. Keep the receipt.
4. **Plan good drinks without alcohol.** Something nice, not only warm soda. And lots of water.
5. **Decide who stops the bar.** One person, an hour before the end.

## Prompt: Plan our bar for the crowd we have

The calculator gave you the amounts. This plans the rest.

```text
Help me plan the bar for an event. I already have the amounts from a calculator, so don't change them or work out new ones.

Event: [type], [season], [indoors or outdoors], [start] to [end]
Amounts I'm buying: [wine, beer, liquor]
Guests who don't drink alcohol: [number]
Food: [what, and when]
Who serves: [a hired bartender, friends, guests pour their own]
Place: [home, rented hall, restaurant]

1. Suggest two simple mixed drinks that use one kind of liquor, and a shopping list for them without amounts
2. Suggest three drinks without alcohol that feel special
3. Say what else people forget: openers, ice, cups, napkins, a bin for bottles
4. Write a short plan for the end of the night: when food comes out, when the bar closes, how people get home
5. List the questions I must ask the venue, my insurance and the city about serving alcohol

Rules: no drinking games, no shots, nothing that hides how strong a drink is. Don't tell me what the law is. Tell me who to ask.
```

## How to tell it worked

- You counted drinkers, not guests.
- There's water on every table.
- Somebody knows how everybody gets home.

An example written by Automation Squad, not a real result:

```text
WITHOUT ALCOHOL
Cold ginger and lime, with mint. Iced tea with peach. Sparkling water in the nice glasses.

PEOPLE FORGET
A second bottle opener. More ice than you think.

THE END
9:00 pizza comes out. 9:30 last call. 10:00 two drivers at the door, numbers on the wall.

ASK YOUR INSURANCE
"Am I covered if a guest drinks here and has an accident?"
```

## If you get stuck

Not sure how they'll split? Look at the last family party. Or buy half wine and half beer and skip liquor. It's simpler, and calmer.

## More, when you need it

### Can I get in trouble for a guest who drank too much?

In many states, yes, in some cases. Most of all if you served somebody under 21. Ask your insurance before the party. A trained bartender who can say no is worth the money.

### How strong is one drink?

In the US, one standard drink is 12 ounces of beer at 5%, 5 ounces of wine at 12%, or 1.5 ounces of liquor at 40%. A strong craft beer can be two.

### And champagne for a toast?

The Knot counts six toast glasses in a bottle. So 120 guests is 20 bottles. Plenty of people only take a sip, so offer something without alcohol too.

## Sources

- The Knot: stocking the bar: https://www.theknot.com/content/how-to-stock-the-bar-at-your-wedding
- NIAAA: what is a standard drink?: https://www.niaaa.nih.gov/alcohols-effects-health/what-standard-drink

This course was written with AI help, using Claude, which Anthropic makes. The facts come from The Knot, Cvent, Amadeus, PCMA, the ADA National Network, the NIAAA, Ohio's attorney general and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, Copperline Events is invented, and the prompts have not been run. It isn't legal, insurance or medical advice.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from The Knot, Cvent, Amadeus, PCMA, the ADA National Network, the NIAAA, Ohio's attorney general and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, Copperline Events is invented, and the prompts have not been run. It isn't legal, insurance or medical advice. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-events/drink-calculator/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

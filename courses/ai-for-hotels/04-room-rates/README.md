# Set a rate you can defend

**Lesson page:** [automationsquad.ai/learn/ai-for-hotels/room-rates/](https://automationsquad.ai/learn/ai-for-hotels/room-rates/)  
**Course:** [AI for hotels](../README.md), lesson 4

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to know what a discount must earn back before you give it.

**Have ready:** your usual rate, and what it costs to clean and restock one sold room.

## A small discount needs a lot of extra guests

Say you sell 14 rooms at $140. Booking sites take 15%, and a sold room costs you $30 to clean and restock. Drop to $120 and you need 18 rooms to end up with at least the same money. Four more, every night. [The calculator](https://automationsquad.ai/learn/ai-for-hotels/room-rates/#tool) does it with your numbers.

- **Before you discount,** ask who would have come anyway.
- **Try a reason first:** two nights, Sunday, breakfast included.
- **When you're nearly full,** the last rooms are worth more, not less.

## Steps

1. **Find your cost per sold room.** Cleaning pay, laundry, soap, coffee, card fees.
2. **Try your discount in the calculator.** It's [on this page](https://automationsquad.ai/learn/ai-for-hotels/room-rates/#tool).
3. **Mark the big dates for the next 90 days.** In the [rate calendar](https://automationsquad.ai/learn-files/ai-for-hotels/rate-calendar.csv). Games, graduations, fairs, school breaks.
4. **Send the request below.** It looks for dates you missed.
5. **You set the rate.** Write down why. Next year you'll want to know.

## Prompt: What did I miss in my rate calendar?

An app that can search the web works best.

```text
Check my rate calendar for the next 90 days. You find dates and ask questions. I set the prices.

My place: [type and number of rooms], in [town, state]
Usual rate: weekday $[x], weekend $[x]
My lowest rate, ever: $[x]
Dates I already know about:
[paste: date, event, my rate]
Rooms already booked for those dates: [list]

1. Search for events within 30 miles: games, graduations, festivals, conferences, school breaks, road works. Give the date, the source and a link for each. If you can't find a source, leave it out
2. Mark dates where I look too cheap, and say why
3. Mark quiet stretches, and suggest something other than a lower price first
4. Mark dates where I'm already filling up early

Don't look up what other hotels charge, don't suggest I agree on anything with them, and don't give me a price. End with three questions I should answer before I change anything.
```

## How to tell it worked

- Every event has a link you opened.
- You know how many rooms the discount must sell.
- Nobody gets a different price because of who they are.

An example written by Automation Squad, not a real result:

```text
You may be too cheap: May 9. The college's graduation is that Saturday (link). You have it at the normal weekend rate, and 15 of 24 rooms are gone.

Quiet stretch: March 2 to 12. Before you cut: could you sell two nights with a late checkout?

I left out the "spring music festival". I found no date for this year.

Ask yourself: would the March guests have come anyway?
```

## If you get stuck

Don't know the cost of a sold room? Add up last month's cleaning pay, laundry and supplies, and divide by rooms sold.

## More, when you need it

### Is software that sets prices for me legal?

Often yes, but the rules got tighter. Since January 1, 2026, California bans using a shared pricing tool as part of a deal that hurts competition, or pushing others to take its price. In New York, if a price was set with a person's own data, you have to say so next to it, in words the law gives you. Ask the seller if the tool uses your rivals' private numbers. Then ask a lawyer.

### Can I ask other hotels what they charge?

Looking at public prices is normal. Agreeing on prices is against the law. Don't trade plans, not even as friends.

### What is hotel revenue management?

Selling the right room, to the right guest, at the right time and price. For a small place it's this page: know your floor, know your dates, and check [RevPAR](https://automationsquad.ai/learn/ai-for-hotels/revpar/) every month.

## Sources

- Skadden: New York and California pricing laws: https://www.skadden.com/insights/publications/2026/01/new-york-algorithmic-pricing-law

This course was written with AI help, using Claude, which Anthropic makes. The facts come from CoStar, Google, Airbnb, the FTC, ADA.gov, the EPA, Mews, Alchemer and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, Larkstone Inn is invented, and the prompts have not been run. It isn't legal advice. Rules for hotels and short stays change from town to town, so check yours.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from CoStar, Google, Airbnb, the FTC, ADA.gov, the EPA, Mews, Alchemer and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, Larkstone Inn is invented, and the prompts have not been run. It isn't legal advice. Rules for hotels and short stays change from town to town, so check yours. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-hotels/room-rates/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

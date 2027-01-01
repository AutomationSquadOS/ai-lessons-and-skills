# A maintenance log the customer keeps

**Lesson page:** [automationsquad.ai/learn/ai-for-auto-repair-and-dealers/vehicle-maintenance-log/](https://automationsquad.ai/learn/ai-for-auto-repair-and-dealers/vehicle-maintenance-log/)  
**Course:** [AI for auto repair shops and car dealers](../README.md), lesson 10

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to give every car a memory, and a reason to come back.

**Have ready:** the owner's manual, open at the maintenance pages.

## One sheet in the glove box

Nobody remembers when the coolant was changed. A log does. It also protects the owner: the FTC says a warranty company can ask for the records, and may say no without them. And the dealer can't refuse a warranty just because you did the oil change.

| Write down | Because |
| --- | --- |
| Date and miles | Both count. A car that stands still ages too |
| What was done | "Service" says nothing |
| Oil and part used | The warranty may ask |
| Next time: miles or date | Whatever comes first |
| Receipt kept? Yes or no | That's the proof |

## Steps

1. **Open the [log](https://automationsquad.ai/learn-files/ai-for-auto-repair-and-dealers/vehicle-maintenance-log.csv).** One sheet for each car. Delivery vans too.
2. **Send the request below with the manual's pages.** It makes the plan from that, not from memory.
3. **Fill in the last service you know.** Leave the rest empty. Don't guess.
4. **Hand a copy to the customer.** With your number at the top.

## Prompt: Make a service plan from the manual

Upload the maintenance pages for this exact car.

```text
Make a maintenance plan from the attached pages of the owner's manual. Use only those pages.

Car: [year, make, model, engine]. Miles now: [number]. About [number] miles a year
How it's driven: [short trips, towing, heat, dust, mostly highway]
Done so far: [paste: what, date, miles]

1. Which schedule in the manual fits this driving, normal or severe? Quote the line that decides it
2. Table: job, every how many miles or months, last done, next due. Write "not in these pages" where you can't find it
3. What's due now, and what in the next six months?
4. What did I list that the manual doesn't ask for? That's fine, just say so
5. Write two sentences for the owner

No intervals from memory, even if you're sure. Give the page number for each one.
```

## How to tell it worked

- Every interval has a page number.
- Empty boxes stay empty.
- The next date is on the sheet.

An example written by Automation Squad, not a real result:

```text
SCHEDULE
Severe. Page 412: "repeated short trips of less than 5 miles".

DUE NOW
Oil and filter. Last one at 61,200, every 5,000 (p. 413). You're at 66,900.

NOT IN THESE PAGES
Brake fluid. Send me page 415?

NOT ASKED FOR
Fuel system cleaning. The manual doesn't mention it.
```

## If you get stuck

Bought a car without records? Start today. Look at every fluid once, write down what you see, and go on from there.

## More, when you need it

### Can I log a few delivery vans with this?

Yes, one sheet for each. For trucks that need federal records, use [AI for trucking](https://automationsquad.ai/learn/ai-for-logistics/), because the rules are different.

### How do I remind customers?

Ask at pickup: "Shall I text you when the next one is due?" Then it's their wish, not your ad. Send one, by name of the job.

### Does it raise the price of a used car?

It helps a buyer believe you. Put a photo of the log in the [car ad](https://automationsquad.ai/learn/ai-for-auto-repair-and-dealers/used-car-listing/).

## Sources

- FTC: auto warranties and service contracts: https://consumer.ftc.gov/articles/auto-warranties-and-auto-service-contracts

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the FTC, NHTSA, California's Bureau of Automotive Repair and DMV, Cox Automotive, AutoZone, ALLDATA and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, the shop and the cars in the examples are invented, and the prompts have not been run. It isn't legal advice, and nothing here tells you that a car is safe to drive.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the FTC, NHTSA, California's Bureau of Automotive Repair and DMV, Cox Automotive, AutoZone, ALLDATA and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, the shop and the cars in the examples are invented, and the prompts have not been run. It isn't legal advice, and nothing here tells you that a car is safe to drive. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-auto-repair-and-dealers/vehicle-maintenance-log/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

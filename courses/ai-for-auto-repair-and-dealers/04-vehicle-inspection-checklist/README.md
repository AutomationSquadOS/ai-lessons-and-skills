# A vehicle inspection checklist to print

**Lesson page:** [automationsquad.ai/learn/ai-for-auto-repair-and-dealers/vehicle-inspection-checklist/](https://automationsquad.ai/learn/ai-for-auto-repair-and-dealers/vehicle-inspection-checklist/)  
**Course:** [AI for auto repair shops and car dealers](../README.md), lesson 4

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to look at every car the same way, and show what you saw.

**Have ready:** one car on the lift.

## Green, yellow, red, and a number

"Brakes are low" sounds like a sales line. "Front pads 3 mm, new ones are about 11" is a fact. Write a number or take a photo wherever you can. And mark the good things too. A page of only red scares people off.

| Color | It means | Say it like this |
| --- | --- | --- |
| Green | Fine today | "Nothing to do." |
| Yellow | Wearing. Plan it | "Good until about spring. We'll look again." |
| Red | Not safe, or it will break something else | "I wouldn't drive it like this. Here's why." |

## Steps

1. **Print the [checklist](https://automationsquad.ai/learn-files/ai-for-auto-repair-and-dealers/vehicle-inspection-checklist.md).** 40 points, one page and a bit. Used cars have their own part.
2. **Same order every time.** Outside, under the hood, wheels, under the car, drive.
3. **Photo of every yellow and red.** With something in it that shows it's their car.
4. **Send the request below.** Two or three things come out on top, not twelve.

## Prompt: Turn my inspection into a short list

Type or paste the results. Leave out the name and plate.

```text
Here are the results of an inspection. I'm the technician, and I decide what's safe. You only help me sort and word it.

Car: [year, make, model, mileage]. It came in for: [reason]
How they use it: [school run, long trips, sells it soon]
Results: [paste each point with color, reading and note]

1. List every red first, in my words, with my reading. Don't change a color
2. Sort the yellows: next visit, within a year, just watch
3. Which yellows are cheaper to do together with a red, because the same parts come off? Ask me if you aren't sure
4. Which of my notes has no number or photo? List them so I can go back
5. Write five lines for the customer. Start with what's good

Don't add problems I didn't write down. Don't invent wear limits or miles left. No scare words.
```

## How to tell it worked

- Every red has a number or a photo.
- The first line says something good.
- A tech chose the colors, not AI.

An example written by Automation Squad, not a real result:

```text
GOOD NEWS FIRST
Engine, battery and tires are fine.

DO NOW
Front brake pads, 2 mm. Photo 1.

NEXT VISIT
Wiper blades. Cabin filter.

NO NUMBER YET
"Rear brakes ok." How many mm?
```

## If you get stuck

Techs skip it on a busy day? Let them do the ten that matter: tires, brakes, lights, leaks, belts, battery, steering, wipers, fluids, horn.

## More, when you need it

### Is this the state inspection?

No. States that have one use their own form and rules. This is for your shop, or for somebody who wants to buy a used car.

### How long should it take?

Twenty minutes if the car is already up. Don't rush the brakes.

### What should a buyer check on a used car?

All of it, plus rust underneath, mismatched paint, water marks in the trunk, a cold start and every button. Better still, pay a shop you picked to look at it. The FTC's window sticker tells buyers to do that.

## Sources

- FTC: dealer's guide to the Used Car Rule: https://ftc.gov/business-guidance/resources/dealers-guide-used-car-rule

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the FTC, NHTSA, California's Bureau of Automotive Repair and DMV, Cox Automotive, AutoZone, ALLDATA and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, the shop and the cars in the examples are invented, and the prompts have not been run. It isn't legal advice, and nothing here tells you that a car is safe to drive.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the FTC, NHTSA, California's Bureau of Automotive Repair and DMV, Cox Automotive, AutoZone, ALLDATA and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, the shop and the cars in the examples are invented, and the prompts have not been run. It isn't legal advice, and nothing here tells you that a car is safe to drive. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-auto-repair-and-dealers/vehicle-inspection-checklist/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

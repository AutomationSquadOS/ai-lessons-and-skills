# A used car ad that tells the truth

**Lesson page:** [automationsquad.ai/learn/ai-for-auto-repair-and-dealers/used-car-listing/](https://automationsquad.ai/learn/ai-for-auto-repair-and-dealers/used-car-listing/)  
**Course:** [AI for auto repair shops and car dealers](../README.md), lesson 11

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to write an ad that brings people who buy.

**Have ready:** the car, washed, and its papers.

## Say what's wrong with it. Nobody else does

Every ad says "clean, runs great, must see". Yours says the air is cold, the left mirror is cracked, and the timing belt was done at 90,000. That's the one people drive an hour for. And the price has to be the price: in March 2026 the FTC warned 97 dealer groups about ads that left out fees.

| In the ad | The rule behind it |
| --- | --- |
| The whole price, with every fee they must pay | FTC letters, March 2026 |
| No discount that only some people get | FTC letters, March 2026 |
| A car you really have | FTC letters, March 2026 |
| Buyers Guide in the window | FTC Used Car Rule, if you sell more than five in 12 months |
| In California: total price, and three days to bring it back | CARS Act, since October 1, 2026, for used cars up to $50,000 |

## Steps

1. **Fill in the [ad sheet](https://automationsquad.ai/learn-files/ai-for-auto-repair-and-dealers/used-car-listing.md).** Walk around the car with it. Good and bad.
2. **Take 20 photos in the shade.** Every scratch gets one. So do the tires and the miles.
3. **Send the request below.** Only facts from your sheet go in.
4. **Answer the first message within the hour.** One question back: "What will you use it for?" [More on follow-ups](https://automationsquad.ai/learn/ai-for-sales/follow-ups-and-proposals/).

## Prompt: Write my car ad without the fluff

From your ad sheet. No VIN and no plate needed.

```text
Write an ad for a used car. Use only what's in this sheet.

[paste: year, make, model, trim, miles, owners, title, what works, what doesn't, work done with dates, tires, smells, keys]
Price they pay with every required fee, before tax and registration: [amount]
I'm a [dealer / private seller] in [state]

1. Headline: year, model, miles, and the one fact that matters most
2. Who it's right for, in one sentence. Who should skip it, in one more
3. Good things, five lines, each with a fact
4. What's wrong with it, every item on my sheet, in plain words
5. What happens next: when they can see it, and that they can bring a mechanic
6. Then list what a buyer will ask that isn't on my sheet

Don't use: clean, gem, must see, runs great, priced to sell, like new. Don't say certified, accident-free or safe unless my sheet says it with a paper. Don't describe the kind of person who should buy it by age, family, religion or where they come from.
```

## How to tell it worked

- The price is the price.
- At least one bad thing is in it.
- Nothing is in it that you can't show.

An example written by Automation Squad, not a real result:

```text
2016 HONDA CR-V, 118,000 MILES, NEW FRONT BRAKES IN DECEMBER

Right for somebody who wants a car that starts every day. Skip it if a dent bothers you.

GOOD
Cold air. Two keys. Tires at 7/32. Oil every 5,000, with receipts.

NOT SO GOOD
Dent in the left rear door, photo 9. Back-up camera is foggy in rain. Small oil leak, we wipe it once a year.

$14,900 with our fees. Tax and registration come on top.
Bring your mechanic.
```

## If you get stuck

Lots of clicks, no calls? The price, or the first photo. Change one, wait a week.

## More, when you need it

### What's the Buyers Guide?

The FTC's window sticker. It says "as is" or what you guarantee, and how much of a repair you pay. Use the FTC's own form, and the Spanish one if you sell in Spanish. It goes into the sales contract. Some states don't allow "as is". Each missing one can cost up to $53,088.

### Can AI touch up the photos?

Crop and brighten, yes. Taking out a dent or a warning light is lying with a picture.

### Should a bot answer buyers?

It can say when you're open and if the car is still there. Let a person talk about price, trade-ins and loans, because what the bot promises may count as yours. See [what AI may promise](https://automationsquad.ai/learn/ai-for-customer-service/what-ai-may-promise/).

## Sources

- FTC: warning letters to 97 dealer groups, March 2026: https://ftc.gov/news-events/news/press-releases/2026/03/ftc-warns-97-auto-dealership-groups-about-deceptive-pricing
- FTC: dealer's guide to the Used Car Rule: https://ftc.gov/business-guidance/resources/dealers-guide-used-car-rule
- California DMV: the CARS Act: https://www.dmv.ca.gov/portal/?p=340247

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the FTC, NHTSA, California's Bureau of Automotive Repair and DMV, Cox Automotive, AutoZone, ALLDATA and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, the shop and the cars in the examples are invented, and the prompts have not been run. It isn't legal advice, and nothing here tells you that a car is safe to drive.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the FTC, NHTSA, California's Bureau of Automotive Repair and DMV, Cox Automotive, AutoZone, ALLDATA and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, the shop and the cars in the examples are invented, and the prompts have not been run. It isn't legal advice, and nothing here tells you that a car is safe to drive. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-auto-repair-and-dealers/used-car-listing/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

# A vehicle bill of sale to fill in

**Lesson page:** [automationsquad.ai/learn/ai-for-auto-repair-and-dealers/vehicle-bill-of-sale/](https://automationsquad.ai/learn/ai-for-auto-repair-and-dealers/vehicle-bill-of-sale/)  
**Course:** [AI for auto repair shops and car dealers](../README.md), lesson 12

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to sell a car with a page that protects both of you.

**Have ready:** the title, the VIN and the miles.

## It proves who sold what, when, and for how much

Three weeks later a parking ticket comes, or a phone call: "You said it was fine." The bill of sale is your answer. It doesn't replace the title. Some states want their own form or a notary, so look at your DMV's site first.

| Put in | Watch out |
| --- | --- |
| Date, and the time | From then on it's their car |
| Year, make, model, VIN | Copy the VIN from the car, not from memory |
| Miles | For most cars from model year 2011 on, the title needs them too, for 20 years |
| Price, and how it was paid | The real one. A lower number for taxes is fraud |
| "As is", or what you promise | Dealers have more rules here than neighbors |
| What you know is wrong | It protects you more than silence |
| Names, addresses, two signatures | One copy for each |

## Steps

1. **Look for your state's own form.** Search for your DMV and "bill of sale". If there is one, use it.
2. **Otherwise print [this one](https://automationsquad.ai/learn-files/ai-for-auto-repair-and-dealers/vehicle-bill-of-sale.md).** Two copies.
3. **Compare the VIN in three places.** Dashboard, door frame, title.
4. **Money first, then keys and title.** Meet at the buyer's bank. They count it, you sign.
5. **Tell the DMV that you sold it.** In many states you can do it online the same day.

## Prompt: Check my bill of sale before we sign

Write BUYER and SELLER. Leave out the VIN, addresses and license numbers.

```text
Check a bill of sale for a used car before both sides sign. You're not a lawyer. Look for holes.

State: [state]. I'm the [seller / buyer], and a [private person / dealer]
The text, without private details: [paste]
What we agreed on out loud: [list, like "new tires are included" or "he fixes the light"]
What I know is wrong with the car: [list]

1. What did we say that isn't on the page?
2. Is it clear when the car changes hands, and how it gets paid?
3. Does "as is" fight with any promise on the page? Quote both
4. Which known problem isn't written down?
5. Are the miles there, with the word "actual" or a note if they aren't?
6. List what to look up at the DMV of my state: own form, notary, title, notice of sale, plates

Don't tell me it's valid. Don't write the price lower. If something looks like a scam, say it first.
```

## How to tell it worked

- The VIN matches in three places.
- Every promise is on the page.
- You both have a signed copy.

An example written by Automation Squad, not a real result:

```text
SAID, BUT NOT ON THE PAGE
"The winter tires come with it." Add it.

FIGHTS WITH ITSELF
"Sold as is" and "seller will fix the back light". Write a date and what happens if not.

NOT WRITTEN DOWN
The oil leak.

LOOK UP AT YOUR DMV
Notary? Do the plates stay with you?
```

## If you get stuck

The buyer wants to pay with a check and hurry? Slow down. Go to their bank together, or don't sell.

## More, when you need it

### Is a bill of sale the same as the title?

No. The title says who owns the car. You sign it over as well. Without the title, don't pay.

### Which cars need the miles in writing?

Under the federal rule, model year 2011 and newer, for the first 20 years. So a 2011 car needs it until 2031. Older cars are past the old ten-year rule. Heavy trucks and a few others are different. Write the miles down anyway.

### Can a dealer use this?

No. Dealers need their state's contract, the FTC's Buyers Guide, and a lawyer who knows both. This one is for two people and a driveway.

### Does "as is" protect me from everything?

No. If you know about something dangerous and hide it, two words won't save you. Write it down.

## Sources

- NerdWallet: how to write a bill of sale for a car: https://www.nerdwallet.com/article/loans/auto-loans/how-to-write-a-bill-of-sale-for-a-car
- NHTSA: which cars need an odometer statement: https://www.nhtsa.gov/press-releases/consumer-alert-changes-odometer-disclosure-requirements

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the FTC, NHTSA, California's Bureau of Automotive Repair and DMV, Cox Automotive, AutoZone, ALLDATA and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, the shop and the cars in the examples are invented, and the prompts have not been run. It isn't legal advice, and nothing here tells you that a car is safe to drive.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the FTC, NHTSA, California's Bureau of Automotive Repair and DMV, Cox Automotive, AutoZone, ALLDATA and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, the shop and the cars in the examples are invented, and the prompts have not been run. It isn't legal advice, and nothing here tells you that a car is safe to drive. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-auto-repair-and-dealers/vehicle-bill-of-sale/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

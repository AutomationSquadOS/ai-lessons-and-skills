# Fuel tax without the shoebox

**Lesson page:** [automationsquad.ai/learn/ai-for-logistics/ifta/](https://automationsquad.ai/learn/ai-for-logistics/ifta/)  
**Course:** [AI for logistics](../README.md), lesson 8

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to work out your IFTA fuel tax and find the missing miles first.

**Have ready:** one quarter's miles by state and your fuel receipts.

## You pay where you drive, not where you fill up

Each state wants fuel tax for the miles you drove there. If you bought more fuel in a state than you burned in it, you get some back. If you bought less, you owe. The math is easy once the miles are right. The miles are never right in a shoebox.

| Miles in | Due |
| --- | --- |
| January to March | April 30 |
| April to June | July 31 |
| July to September | October 31 |
| October to December | January 31 |

## Steps

1. **Fill in the [trip record](https://automationsquad.ai/learn-files/ai-for-logistics/trip-record.csv).** One line for each state on each trip.
2. **Send the request below.** It looks for gaps and trips that don't add up.
3. **Get this quarter's rates.** From the [official IFTA site](https://www.iftach.org) or your state. They change, so don't take them from AI.
4. **Try the calculator.** It's [on this page](https://automationsquad.ai/learn/ai-for-logistics/ifta/#tool). It's for checking, not for filing.
5. **File with your home state.** Even if you didn't drive a mile.

## Prompt: Find the gaps in my trip records

Paste the rows. Leave out fuel card numbers.

```text
Here are my trip records and fuel receipts for one quarter: [paste both tables]

Don't work out the tax. Look for problems I should fix first.

1. Trips where the end odometer doesn't match the next start. Show both numbers
2. Trips where the state miles don't add up to the total. Show the two numbers and let me check the sum
3. States I bought fuel in but have no miles for
4. Trips between two states that don't touch, with no miles in the middle
5. Receipts missing a date, seller, gallons, fuel type, price or truck
6. Dates with fuel but no trip

List each problem with the row it came from, most serious first. Then give me the questions I need to ask a driver, one line each.

If a number is missing, don't fill it in. Don't tell me a tax rate.
```

## How to tell it worked

- The odometer runs on from trip to trip.
- Every state with fuel has miles.
- The rates came from the official list.

An example written by Automation Squad, not a real result:

```text
1. Row 7 ends at 412,380. Row 8 starts at 412,655. That's 275 miles with no trip
2. Row 11: the states add up to 612, and you wrote 642
3. You bought fuel in Arkansas on May 9. No Arkansas miles all quarter
4. Row 15 goes from Texas to Missouri with nothing in between

Ask the driver:
- Where were you between May 3 and May 5?
- On May 9, did you come up through Arkansas or Oklahoma?
```

## If you get stuck

Is your total way off? Look at your miles per gallon first. If it says 11, you're missing receipts.

## More, when you need it

### How do you work out IFTA by hand?

Divide all your miles by all your gallons to get miles per gallon. For each state, divide its miles by that number to get the gallons you burned there. Take off the gallons you bought there. Multiply what's left by the state's rate. Add up the states.

### How long do I keep the records?

Four years after the return was due or filed, whichever is later. Keep the trip records and itemized receipts. A card statement with no details isn't enough.

### What if I'm late?

In California, for example, it's $50 or 10% of the tax, whichever is more, plus interest. File on time even if you can't pay it all, and call your state.

### Why does the real form not match?

Some states add a surcharge on a separate line. California's guide names Kentucky and Virginia. Rounding is a little different too. The form wins.

## Sources

- Iowa DOT: IFTA records to keep: https://iowadot.gov/motor-carriers/ifta-international-fuel-tax-agreement/ifta-record-keeping-requirements
- California: IFTA returns and dates: https://cdtfa.ca.gov/formspubs/pub50/tax-reporting-requirements.htm
- Arizona: IFTA reporting: https://azdot.gov/mvd/services/motor-carrier-services/motor-carrier-licensing/ifta-reporting-requirements

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the FMCSA, the American Transportation Research Institute, state tax offices and the other sources listed at the end of each lesson. The prompts and examples are ours, the companies and numbers in them are invented, and the prompts have not been run. It isn't legal, tax, safety or financial advice.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the FMCSA, the American Transportation Research Institute, state tax offices and the other sources listed at the end of each lesson. The prompts and examples are ours, the companies and numbers in them are invented, and the prompts have not been run. It isn't legal, tax, safety or financial advice. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-logistics/ifta/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

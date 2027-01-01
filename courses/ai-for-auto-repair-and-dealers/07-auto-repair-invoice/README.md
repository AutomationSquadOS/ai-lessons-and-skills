# An invoice that answers the next question

**Lesson page:** [automationsquad.ai/learn/ai-for-auto-repair-and-dealers/auto-repair-invoice/](https://automationsquad.ai/learn/ai-for-auto-repair-and-dealers/auto-repair-invoice/)  
**Course:** [AI for auto repair shops and car dealers](../README.md), lesson 7

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to send a repair invoice with nothing missing.

**Have ready:** one finished job with its estimate.

## They'll read it again in six months

When something rattles in June, out comes January's invoice. It should say what you did, with which parts, for how long you stand behind it, and what they turned down. It should also match the estimate. If it doesn't, the second yes belongs on it.

- **Your shop:** name, address, and the registration number if your state gives you one.
- **The car:** year, make, model, plate, miles in and miles out.
- **The work:** each job with what you found, also the free ones.
- **The parts:** new, used or rebuilt, one line each.
- **The money:** labor, parts, tax, total, apart.
- **The rest:** who said yes and when, your guarantee, and what they said no to.

## Steps

1. **Open the [invoice](https://automationsquad.ai/learn-files/ai-for-auto-repair-and-dealers/repair-invoice.csv).** Change the rate and the tax at the top.
2. **Copy the jobs from the estimate.** Same words, so they recognize them.
3. **Send the request below.** It compares the two.
4. **Go through it with them at the counter.** One minute. It saves a phone call.

## Prompt: Does my invoice match the estimate?

Take out the name, plate and card details.

```text
Compare a repair invoice with its estimate. Be picky.

Estimate: [paste]
Invoice: [paste]
Approvals we wrote down: [paste, with date, time and how]

1. List every line that's new, missing or has another price. Is there a yes for it?
2. Add up parts, labor and tax again. Show the sum. Is tax on the right lines? If you don't know my state's rule, say so
3. Which part doesn't say new, used or rebuilt?
4. Which job says what we did but not what we found?
5. What will the customer ask when they get home?
6. Write the "what we did" lines again in plain words. Same facts

Don't change numbers. Don't fill in a guarantee I didn't give.
```

## How to tell it worked

- Every extra line has a yes.
- The sum is right.
- What they turned down is on it.

An example written by Automation Squad, not a real result:

```text
NO YES FOR THIS
Rotors, $148. They're not on the estimate, and there's no approval.

SUM
Parts 212 + labor 195 = 407. Tax on parts at 7% = 14.84. Total 421.84. You wrote 424.18.

THEY'LL ASK
"How long are the brakes good for?" You wrote no guarantee.

PLAIN WORDS
"Front brakes: pads were at 2 mm. We put in new pads and cleaned and greased the moving parts."
```

## If you get stuck

Writing them by hand? Keep doing it, but use the same order every time. Half the trouble comes from the line you forgot.

## More, when you need it

### Do I charge tax on labor?

It depends on the state. Many tax only the parts, some tax the labor too. Ask your state's tax office or your accountant once, and set up the sheet to match. AI isn't the right place for that answer.

### Do I have to give old parts back?

In California, if the customer asked for them when they approved the job. Parts you send back for a core or a warranty are different. They may look at those.

### How long should I keep invoices?

Ask your accountant and check your state. They protect you in a fight about a repair, so longer is better.

## Sources

- California Bureau of Automotive Repair: Write It Right: https://bar.ca.gov/wir

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the FTC, NHTSA, California's Bureau of Automotive Repair and DMV, Cox Automotive, AutoZone, ALLDATA and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, the shop and the cars in the examples are invented, and the prompts have not been run. It isn't legal advice, and nothing here tells you that a car is safe to drive.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the FTC, NHTSA, California's Bureau of Automotive Repair and DMV, Cox Automotive, AutoZone, ALLDATA and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, the shop and the cars in the examples are invented, and the prompts have not been run. It isn't legal advice, and nothing here tells you that a car is safe to drive. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-auto-repair-and-dealers/auto-repair-invoice/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

# An estimate nobody argues about

**Lesson page:** [automationsquad.ai/learn/ai-for-auto-repair-and-dealers/auto-repair-estimate/](https://automationsquad.ai/learn/ai-for-auto-repair-and-dealers/auto-repair-estimate/)  
**Course:** [AI for auto repair shops and car dealers](../README.md), lesson 5

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to put the price, the parts and the yes on one page.

**Have ready:** your rate, your tax and one job.

## Most fights are about a yes nobody wrote down

The work was fine. The customer says, "I never said you could do that." So write it down: what, how much, who said yes, when, and how they said it. Many states have rules for this. California's are strict, and they make a good habit anywhere.

| On the estimate | Why |
| --- | --- |
| The problem in the customer's words | You fix what they came for |
| Each part: new, used or rebuilt | California treats it as new unless you say otherwise |
| Labor and parts apart | They can see what they pay for |
| Tests have their own line | Finding it costs money too |
| A yes with date, time and name | It's your proof |
| Extra work: new price, new yes | Before you touch it, not after |

## Steps

1. **Open the [estimate](https://automationsquad.ai/learn-files/ai-for-auto-repair-and-dealers/repair-estimate.csv).** Put your rate and tax at the top once.
2. **Fill in parts and hours.** From your labor guide, not from AI.
3. **Send the request below.** It reads it like a suspicious customer.
4. **Get the yes in writing.** A text is fine in many places. Save it with the job.
5. **Found more? Stop and ask again.** Add a line, new total, new yes.

## Prompt: Read my estimate like a worried customer

Take out the name, phone and plate.

```text
You know nothing about cars, and you've been burned by a garage before. Read this estimate.

[paste: the problem, parts, labor, totals]

1. Tell me what you think you're paying for, in two sentences
2. List every word you'd have to look up, and give a plain one
3. Which line would make you suspicious? What would calm you down?
4. What isn't said: is the test included, could it cost more, are parts new, how long is the guarantee, when is it ready?
5. Add up the lines and compare them with my total. Show the sum
6. Write the text I send with it, under 60 words, that asks for a clear yes or no

Don't change any price or hour. Don't tell me what the law in my state says. List what I should look up instead.
```

## How to tell it worked

- Somebody outside the trade understands it.
- There's a date, a time and a name next to the yes.
- Nothing extra started without a second yes.

An example written by Automation Squad, not a real result:

```text
I THINK I'M PAYING FOR
New brakes in front, and a test I already agreed to.

I'D BE SUSPICIOUS OF
"Shop supplies $28". What's that?

NOT SAID
If the rotors are bad too, what will it cost?

TEXT
"Hi, the front brakes on your CR-V come to $412 with tax, ready tomorrow at 4. If we find more, we stop and ask first. OK to go ahead? Please answer yes or no."
```

## If you get stuck

Can't know the price until you take it apart? Write an estimate for taking it apart. Say what it costs to put it back together if they say no.

## More, when you need it

### Estimate or quote?

People hear a quote as a fixed price. An estimate can change, but only with a new yes. Some states limit how far you can go over, so look up yours.

### Is a yes on the phone enough?

In California it can be, if you write down the date, the time, the name and the number you called. A text is easier to show later.

### May I add "shop supplies"?

Not as a vague line in California. Put the cost into the job, or name what it is. Customers everywhere like that better.

## Sources

- California Bureau of Automotive Repair: Write It Right: https://bar.ca.gov/wir

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the FTC, NHTSA, California's Bureau of Automotive Repair and DMV, Cox Automotive, AutoZone, ALLDATA and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, the shop and the cars in the examples are invented, and the prompts have not been run. It isn't legal advice, and nothing here tells you that a car is safe to drive.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the FTC, NHTSA, California's Bureau of Automotive Repair and DMV, Cox Automotive, AutoZone, ALLDATA and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, the shop and the cars in the examples are invented, and the prompts have not been run. It isn't legal advice, and nothing here tells you that a car is safe to drive. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-auto-repair-and-dealers/auto-repair-estimate/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

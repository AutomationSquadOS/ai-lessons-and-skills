# A code is a question, not an answer

**Lesson page:** [automationsquad.ai/learn/ai-for-auto-repair-and-dealers/check-engine-codes/](https://automationsquad.ai/learn/ai-for-auto-repair-and-dealers/check-engine-codes/)  
**Course:** [AI for auto repair shops and car dealers](../README.md), lesson 3

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to turn a check engine code into a short list of tests.

**Have ready:** the code, the freeze frame and what the driver told you.

## It names the complaint, not the part

P0420 says the exhaust isn't getting cleaned well enough. It doesn't say "buy a converter". ALLDATA lists four codes that customers often get wrong. Each has cheaper causes that come first.

| Code | People think | Look here first |
| --- | --- | --- |
| P0300, misfires | Coils | Fuel, a vacuum leak, valves, compression |
| P0420 or P0430 | New converter | Oxygen sensor, exhaust leak, injector, a misfire |
| P0171, too lean | Oxygen or air sensor | Cracked hoses, intake gasket, fuel pressure |
| P0455, big vapor leak | Loose gas cap | If it comes back: purge valve, canister, lines |

## Steps

1. **Write down what the driver said.** When, how often, hot or cold. In their words.
2. **Look for known problems first.** Use your repair information system, and [NHTSA's recall search](https://www.nhtsa.gov/recalls).
3. **Send the request below.** It plans tests. It may not name a winner.
4. **Test, and write the reading down.** On the [test notes](https://automationsquad.ai/learn-files/ai-for-auto-repair-and-dealers/test-notes.md). The customer pays for that, so show it.

## Prompt: Plan my tests

For a tech. Check every number in your service manual.

```text
I'm a technician. Help me plan tests, cheapest and quickest first. Don't tell me which part to replace.

Car: [year, make, model, engine, mileage]
Codes: [paste, with pending ones]
Freeze frame: [paste]
What the driver said: [their words]
What I've checked already: [list, with readings]
Tools I have: [scan tool, smoke machine, scope, gauges]

1. Explain in two sentences what this code watches
2. List what could cause it, in groups: air, fuel, spark, mechanical, wiring, sensor
3. Give me the next five tests. For each: what I do, what a good result tells me, what a bad one tells me
4. After which test would you stop and think again?
5. What did I not tell you that matters?

Rules: for every spec, torque, pressure or wire color write "look it up", never a number. If you think you know a bulletin, say "search for it", don't quote one. If something could hurt me or the driver, say that first.
```

## How to tell it worked

- Each test rules something out.
- No part was named before a reading.
- Every number came from the manual.

An example written by Automation Squad, not a real result:

```text
WHAT IT WATCHES
The second oxygen sensor should be calm. Yours is moving as much as the first.

NEXT
1. Listen and smoke-test for an exhaust leak ahead of that sensor. Leak: fix it, then drive again.
2. Look at the misfire counters. Anything there: that comes first.
3. Fuel trims at idle and at speed: look up what's normal.

YOU DIDN'T SAY
Does it use oil?
```

## If you get stuck

AI is sure and your meter says no? Believe the meter.

## More, when you need it

### I'm the driver. Can I use this?

Yes, to ask better questions. A flashing light means stop soon and call somebody. Brakes, steering, fuel smell or smoke: don't drive it.

### Why charge for finding the fault?

Because it's the skilled part. Say the price before you start, say what it covers, and hand over the readings. People pay for proof.

### Can AI read my wiring diagram?

It can explain one you upload. It also mixes up pins and colors with a straight face. Follow the wire yourself.

## Sources

- ALLDATA: four codes customers often get wrong: https://www.alldata.com/ca/en/BLG/four-dtcs-customers-often-get-wrong

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the FTC, NHTSA, California's Bureau of Automotive Repair and DMV, Cox Automotive, AutoZone, ALLDATA and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, the shop and the cars in the examples are invented, and the prompts have not been run. It isn't legal advice, and nothing here tells you that a car is safe to drive.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the FTC, NHTSA, California's Bureau of Automotive Repair and DMV, Cox Automotive, AutoZone, ALLDATA and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, the shop and the cars in the examples are invented, and the prompts have not been run. It isn't legal advice, and nothing here tells you that a car is safe to drive. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-auto-repair-and-dealers/check-engine-codes/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

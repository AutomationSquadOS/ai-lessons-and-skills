# Say it so they get it

**Lesson page:** [automationsquad.ai/learn/ai-for-auto-repair-and-dealers/explain-the-repair/](https://automationsquad.ai/learn/ai-for-auto-repair-and-dealers/explain-the-repair/)  
**Course:** [AI for auto repair shops and car dealers](../README.md), lesson 6

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to send a text that gets an answer before lunch.

**Have ready:** the last text you sent from the shop.

## What's wrong, what happens if you wait, what it costs

A customer at work reads your text in ten seconds. Three things have to be in it, in that order. If there's no danger, say so. People trust the shop that tells them what can wait.

| The tech wrote | You send |
| --- | --- |
| LF CV boot torn, slinging grease | A rubber cover on the left front axle is torn. It's fine this week. Leave it, and the whole axle goes. |
| Frt pads 2mm, rotors lipped | The front brakes are nearly used up. I wouldn't wait on this one. |
| NPF, could not dup | We drove it 15 miles and couldn't make the noise happen. Can you show us? |

## Steps

1. **Copy the [eight texts](https://automationsquad.ai/learn-files/ai-for-auto-repair-and-dealers/repair-texts.md).** Put them in your phone or shop software.
2. **Send the request below for anything unusual.** With the tech's notes.
3. **Let the tech read it.** Ten seconds. "Is that right?"
4. **Add one photo.** Of their car, not one from the internet.

## Prompt: Turn tech notes into a text

No name, plate or phone number.

```text
Turn a technician's notes into a text to a customer who knows nothing about cars and is at work.

Notes: [paste]
Car: [year, make, model]
Price with tax: [amount], ready: [time]
The tech says: [dangerous now / soon / can wait]

Write it under 70 words:
1. What's wrong, with something they know from home if that helps
2. What happens if they wait, exactly as strong as the tech said. Not stronger
3. What it costs and when it's ready
4. One question they can answer with yes, no or call me

Then list: words I should ask the tech about, and anything you had to guess.

Don't add problems. Don't call something unsafe unless the tech did. Don't call it safe either.
```

## How to tell it worked

- Under 70 words.
- The tech read it and nodded.
- It's as serious as the car is, no more.

An example written by Automation Squad, not a real result:

```text
"Hi, it's Two Creeks Auto. A rubber cover on your left front axle is torn, so the grease is getting out. You can drive it this week. If we leave it for months, the whole axle has to go, and that costs about three times as much. Today: $186 with tax, done by 3. Shall we? Yes, no, or call me."

ASK THE TECH
"Three times as much": is that right for this car?
```

## If you get stuck

Nobody answers the texts? Put the question first, then the reason. And write "yes, no or call me".

## More, when you need it

### Can I text customers ads too?

A text about their car today is one thing. "20% off this week" is an ad, and for that you need their OK in writing first, and a way to stop it. Ask when they drop off the car.

### What if they say no to a safety repair?

Stay kind, and write it down: what you found, that you told them, that they said no, with the date. Put it on the invoice. Ask your insurance agent or a lawyer what wording they want.

### How do I ask for a review?

Two days later, once. "How's it running?" If the answer is good, send the link. [More on reviews](https://automationsquad.ai/learn/ai-for-small-business/reviews/).

## Sources

- Our lesson on AI calls, with the FCC rules: https://automationsquad.ai/learn/ai-for-call-centers/ai-phone-agent/

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the FTC, NHTSA, California's Bureau of Automotive Repair and DMV, Cox Automotive, AutoZone, ALLDATA and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, the shop and the cars in the examples are invented, and the prompts have not been run. It isn't legal advice, and nothing here tells you that a car is safe to drive.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the FTC, NHTSA, California's Bureau of Automotive Repair and DMV, Cox Automotive, AutoZone, ALLDATA and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, the shop and the cars in the examples are invented, and the prompts have not been run. It isn't legal advice, and nothing here tells you that a car is safe to drive. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-auto-repair-and-dealers/explain-the-repair/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

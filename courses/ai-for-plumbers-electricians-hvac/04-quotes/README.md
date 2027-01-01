# Quotes that get a yes

**Lesson page:** [automationsquad.ai/learn/ai-for-plumbers-electricians-hvac/quotes/](https://automationsquad.ai/learn/ai-for-plumbers-electricians-hvac/quotes/)  
**Course:** [AI for plumbers, electricians and HVAC](../README.md), lesson 4

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to send a clear quote with choices before you leave the driveway.

**Have ready:** your notes from the visit, and your own prices.

## Same day, plain words, three choices

People often go with whoever they understand first. Give them fix it, fix it better and replace it. Say what each one includes and what it doesn't. Then say which one you'd do in your own house, and mean it.

## Steps

1. **Decide the options yourself.** Two is fine. Don't invent a third to fill the page.
2. **Send the request below.** Prices stay as blanks until the end.
3. **Check what isn't included.** Drywall, permits, old wiring behind the wall.
4. **Fill in the prices and send it.** From the driveway, if you can.

## Prompt: Turn my notes into three choices

No name, no address. Your prices go in last.

```text
Write a quote a homeowner will understand. I'm a [trade].

What I found: [facts]
Option 1: [what I'd do]. Option 2: [what I'd do]. Option 3, if there is one: [what I'd do]
Warranty on each: [length]. Permit needed: [yes / no / checking]
Which I'd pick and why: [one honest line]

For each option write:
- A plain name, such as "Fix the leak"
- What we do, in two lines
- What you get
- What isn't included
- Price: [PRICE]

Rules:
- Under 250 words in all. No jargon, no fear, no "act now"
- Don't make the cheap one sound bad
- Don't add work, brands or warranties I didn't list
- End with how to say yes and how long the price is good for: [days]
```

## How to tell it worked

- Someone who's never met you can tell the options apart.
- What's not included is in writing.
- You'd give your own mother the same advice.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened.

```text
What we found
Your kitchen drain is backing up. Our camera inspection found grease buildup in the first 20 feet of pipe and a cracked section of pipe in the crawl space.

Option 1: Clean the Drain
- You get: improved drainage and a 30-day warranty on cleaning
- Not included: repair or replacement of the cracked pipe
- Price: [PRICE]

Option 2: Clean the Drain and Replace the Cracked Pipe
- You get: the cleaning, a new 6-foot section, and a 2-year warranty on the new pipe
- Not included: replacement of any other pipe
- Price: [PRICE]

We recommend Option 2. Option 1 leaves the existing crack in place.

Permit: we are checking whether one is required.
This quote is valid for 14 days.
```

## If you get stuck

Too long? Ask for a version that fits in one text message, with the full quote attached.

## More, when you need it

### Follow up without nagging

Two messages, then let it go.

```text
Write two follow-ups to a quote I sent for [job]. No reply yet.
First one, two days later: offer to answer one question, under 40 words.
Second one, a week later: say the price is good until [date] and that no is a fine answer, under 40 words.
No pressure, no fake deadlines.
```

### Explain repair or replace

Use what you measured. Don't let AI guess how long it'll last.

```text
Help me explain repair or replace to a homeowner. Equipment: [type, age]. What failed: [part]. Repair cost: [amount]. New cost: [amount]. What I found when I looked: [facts]
Write a fair case for each in three lines. Say what nobody can know, such as how long the repair will last.
End with two questions that help them decide, such as how long they plan to stay.
Don't invent energy savings or tax credits.
```

## Sources

- FTC: how to avoid a home improvement scam, what customers are told to look for: https://consumer.ftc.gov/articles/how-avoid-home-improvement-scam

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the FTC, trade publications and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't trade training, safety or legal advice. Your license, your code book and the inspector win.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the FTC, trade publications and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't trade training, safety or legal advice. Your license, your code book and the inspector win. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-plumbers-electricians-hvac/quotes/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

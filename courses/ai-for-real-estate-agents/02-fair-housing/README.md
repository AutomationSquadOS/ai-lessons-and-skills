# Fair housing, and what to keep out of AI

**Lesson page:** [automationsquad.ai/learn/ai-for-real-estate-agents/fair-housing/](https://automationsquad.ai/learn/ai-for-real-estate-agents/fair-housing/)  
**Course:** [AI for real estate agents](../README.md), lesson 2

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to spot the phrases that describe a buyer instead of a home, and keep client details private.

**Have ready:** a listing or ad that's live right now.

## Describe the property, never the person

Federal rules say a housing ad can't show a preference or a limit based on race, color, religion, sex, disability, family status or national origin. That covers words, photos and symbols. Your state or city may protect more groups.

AI learned from old listings, so it repeats old habits such as "perfect for a young family". You're the one who answers for it.

| AI may write | Write this instead |
| --- | --- |
| Perfect for a young family | Three bedrooms, fenced yard |
| Safe, quiet neighborhood | On a dead-end street |
| Close to St. Mark's church | 0.4 miles to Main Street shops |
| Ideal for empty nesters | One level, no steps from garage |

## Steps

1. **Paste a live listing into the checker.** It's [on this page](https://automationsquad.ai/learn/ai-for-real-estate-agents/fair-housing/#tool). Nothing you type leaves your browser.
2. **Swap each phrase for a fact.** A feature, a distance, a measurement.
3. **Look at the photos too.** People in ads count, including AI-made ones.
4. **Get your broker's eyes on it.** The checker only knows its own list. It can't clear an ad.

## Prompt: Turn people words into property words

Use it on your own ad text.

```text
Review this property ad for language that describes a buyer or renter instead of the property.

Flag anything that could suggest a preference or limit based on race, color, religion, sex, disability, family status, national origin, age, income source or any similar group. Include hints, such as "exclusive", "safe", or naming a church or school.

For each: quote it, say why in one line, and suggest a neutral fact about the property. If you'd need a fact I didn't give, write [FACT NEEDED].

Don't tell me the ad is legal. My broker will review it.

Ad:
[paste]
```

## How to tell it worked

- Every line is about the home, the land or a distance.
- You could swap the reader for anyone and nothing would change.
- Your broker has seen it.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened from ten flags. We planted the problems. It isn't legal advice.

```text
- "Perfect for a young family": suggests a preference by age and family. Try: "3 bedrooms and a fenced yard."
- "Ideal bachelor pad downstairs": suggests sex and marital status. Try: "Lower-level space with [FACT NEEDED]."
- "St. Anne's Church": naming one church could suggest a religious preference.
- "Safe": can hint at who lives nearby. Try: "Exterior lighting: [FACT NEEDED]."
- "No Section 8": shuts people out by source of income.
- "Exclusive street": could suggest who's welcome.

Fine to keep: walk-in closet, fenced yard, new roof in 2023, 1,850 square feet.

It said it was strict on purpose. Not every phrase it flagged is a problem.
```

## If you get stuck

Listing feels flat without the people words? Add what a person can do there: "room for a table for ten".

## More, when you need it

### What should never go in my own AI account?

Client details, and anything that weakens their position:

- Names, phone numbers and addresses of buyers
- Pre-approval letters and bank details
- The lowest price a seller would take
- Why someone is moving, such as a divorce or illness
- Signed contracts and inspection reports, unless your broker approved the tool

### Are "walking distance" and "mother-in-law suite" banned?

No. Under HUD's own guidance, as Oregon Realtors sums it up, phrases such as "walking distance to bus stop", "mother-in-law suite" and "master bedroom" don't break the federal rule. They describe the property. Your MLS may still prefer other words, such as "primary bedroom".

### Can AI tell a buyer which area is safe?

Don't ask it, and don't pass it on. Steering people toward or away from an area can break fair housing law. Point buyers to public sources and let them judge: police crime maps, school district sites, a visit at night.

### What about ads aimed at certain people online?

Who sees an ad can matter as much as what it says. Meta, Google and others limit targeting for housing ads. Mark the ad as housing when the platform asks.

## Sources

- Federal rule on discriminatory housing ads, 24 CFR 100.75: https://www.ecfr.gov/current/title-24/subtitle-B/chapter-I/part-100/subpart-B/section-100.75
- Oregon Realtors: phrases HUD treats as acceptable: https://oregonrealtors.org/news/tip-of-the-week/permissible-advertisements-under-the-fair-housing-act/

This course was written with AI help, using Claude, which Anthropic makes. The facts come from federal rules, a California law, the National Association of Realtors and trade press, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't legal advice. Your broker, MLS and state rules win.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from federal rules, a California law, the National Association of Realtors and trade press, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't legal advice. Your broker, MLS and state rules win. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-real-estate-agents/fair-housing/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

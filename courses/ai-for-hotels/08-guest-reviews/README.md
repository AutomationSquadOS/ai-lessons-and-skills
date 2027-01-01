# Reviews: answer them, then fix one thing

**Lesson page:** [automationsquad.ai/learn/ai-for-hotels/guest-reviews/](https://automationsquad.ai/learn/ai-for-hotels/guest-reviews/)  
**Course:** [AI for hotels](../README.md), lesson 8

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to reply to a bad review in four lines and find the pattern.

**Have ready:** your last ten reviews, with the names taken out.

## You're writing for the next guest

The unhappy one has gone home. The next one is reading your answer with a card in their hand. In a 2026 survey, 57% of guests who gave feedback got any reply at all. Only 22% saw something change. Do both and you stand out.

- **Line 1:** thank them, and name the thing. "The shower ran cold."
- **Line 2:** sorry. No "but".
- **Line 3:** what you did about it. Only if it's true.
- **Line 4:** how to reach a person.

## Steps

1. **Take out names, dates and room numbers.** Yours and theirs.
2. **Find out what really happened.** Ask the shift, and look in the log.
3. **Send the request below.** With all ten reviews.
4. **Change one sentence in each reply.** So they don't all sound alike.
5. **Fix the thing that came up most.** Then say so in the next reply.

## Prompt: Reply to these reviews and find the pattern

No names, dates or room numbers.

```text
Help me answer hotel reviews and learn from them.

How we sound: [two or three words]
Our last reviews, without names:
1. [paste]
2. [paste]
(and so on)
What really happened, where I know it: [notes by number]
What we've already fixed: [list, only true things]

PART 1. Write a reply to each. Two to four sentences. Name the exact thing they said. If it was our fault, say sorry without "but". Mention a fix only if it's on my list. Never argue, never hint the guest is lying, and never give away anything about their stay that they didn't write themselves. No two replies may start the same way.

PART 2. Count what came up, good and bad. Show the number of reviews for each and quote a few words. Don't call it a pattern if it's only one review.

PART 3. Pick ONE thing to fix first, and say why that one.

If a review mentions injury, bugs, theft, a threat or discrimination, don't write a reply. Put it on top of the list and tell me to call the owner or a lawyer.
```

## How to tell it worked

- Each reply names the real problem.
- You only claim fixes you made.
- You picked one thing to fix.

An example written by Automation Squad, not a real result:

```text
REPLY 3
"Thank you for telling us the shower ran cold. That's a bad start to a day, and I'm sorry. We replaced the valve this week. If you come back, ask for me at the desk."

WHAT CAME UP (10 reviews)
Friendly staff: 7
Hot water: 3 ("lukewarm", "ran cold", "five minutes")
Parking: 1. Not a pattern yet.

FIX FIRST: hot water. It's in the worst three.

CALL THE OWNER: review 8 mentions a fall on the stairs.
```

## If you get stuck

Angry while you write? Save it and send it tomorrow. Nobody ever lost a booking by waiting a night.

## More, when you need it

### The review is a lie

Stay calm in public: "We can't find this stay. Please call me." Then report it to the site with your facts. Don't post their details to prove it.

### Can AI write a few good reviews for us?

No. Fake reviews are against US law, whoever writes them. So is hiding bad ones on your own site. More in [the small business lesson](https://automationsquad.ai/learn/ai-for-small-business/reviews/).

### Is it worth answering the good ones?

Yes, in one line. Name what they liked. The next guest reads that too.

## Sources

- Alchemer: feedback and follow-up, 2026: https://www.alchemer.com/resources/e-guide/2026-hospitality-benchmarks-hotels-vs-rentals/
- FTC: rules on fake reviews: https://www.ftc.gov/business-guidance/resources/consumer-reviews-testimonials-rule-questions-answers

This course was written with AI help, using Claude, which Anthropic makes. The facts come from CoStar, Google, Airbnb, the FTC, ADA.gov, the EPA, Mews, Alchemer and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, Larkstone Inn is invented, and the prompts have not been run. It isn't legal advice. Rules for hotels and short stays change from town to town, so check yours.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from CoStar, Google, Airbnb, the FTC, ADA.gov, the EPA, Mews, Alchemer and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, Larkstone Inn is invented, and the prompts have not been run. It isn't legal advice. Rules for hotels and short stays change from town to town, so check yours. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-hotels/guest-reviews/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

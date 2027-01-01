# The rules on claims, reviews and copyright

**Lesson page:** [automationsquad.ai/learn/ai-for-marketing/claims-and-reviews/](https://automationsquad.ai/learn/ai-for-marketing/claims-and-reviews/)  
**Course:** [AI for marketing](../README.md), lesson 2

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to back up every claim before it runs, and stay clear of fake reviews.

**Have ready:** one ad or page that's live now.

## No proof, no claim

The FTC says a company needs a reasonable basis for its claims before an ad runs. That includes what the ad implies. AI writes "trusted by thousands" because ads do, not because it's true for you.

| Topic | What to know |
| --- | --- |
| Claims | Have the proof first. Happy customers' letters usually aren't enough for claims that need testing |
| Fine print | It can't undo a misleading headline |
| Reviews | Fake ones are banned, AI-made ones included. So is paying for a review that must be positive |
| Your own staff | If they post about you, they have to say they work there |
| Copyright | A prompt alone doesn't make the result yours. The human part can be protected |

## Steps

1. **Run a live page through the checker.** It's [on this page](https://automationsquad.ai/learn/ai-for-marketing/claims-and-reviews/#tool). It finds words that need proof.
2. **Fill in the claims sheet.** Download the [claims sheet](https://automationsquad.ai/learn-files/ai-for-marketing/claims-sheet.csv). One row per claim, with where the proof lives.
3. **Cut or reword what has no proof.** "Our fastest model" may be provable. "The fastest" is much harder.
4. **Have someone else read the sheet.** For health, money, safety or kids, that someone is a lawyer.

## Prompt: List every claim, even the hidden ones

Use your public copy or a draft that's okay to share.

```text
Read this marketing copy as a careful regulator would.

Make a table:
1. Every claim, quoted, including ones a reasonable reader would take from it even if it isn't said outright
2. Type: a fact, a comparison, a result, or just opinion
3. What proof I'd need to have before running it
4. A reworded version that needs less proof

Put health, safety, money and "best" or "only" claims first.
Don't tell me the copy is legal. Don't invent proof.

Copy:
[paste]
```

## How to tell it worked

- Each claim has a row, and each row has a link or a file.
- Nothing important is hiding in fine print.
- No quote came from AI.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened from 15 claims. It isn't legal advice.

```text
1. "The best pillow for neck pain."
Type: comparison. Proof: clinical tests against other pillows.
Safer: "A pillow designed with comfort in mind."

2. "This pillow reduces neck pain." (not said, but implied)
Type: result. Proof: scientific evidence for this exact pillow.
Safer: "Designed for nighttime comfort."

3. "From the first night."
Type: result. Proof: a study that shows better sleep after one night.
Safer: "Refresh your bedtime routine."

4. "Nine out of ten customers would buy it again."
Type: fact. Proof: a fair customer survey, with the questions and the sums.

5. "Made with all-natural foam."
Type: fact. Proof: the full list of what's in the foam.
Safer: "Made with foam."
```

## If you get stuck

Nothing left after cutting? Replace the claim with a detail. "Sewn in Ohio by nine people" beats "premium quality".

## More, when you need it

### Can AI write a testimonial?

No. Not even a "typical" one. You can use AI to shorten a real one, if the customer approves the shorter words and the meaning is the same.

### Ask for honest reviews

Ask everyone, not just the happy ones, and don't tie a reward to a good score.

```text
Write a short message asking a customer for an honest review of [product].
Under 60 words. Say that good and bad are both welcome. Suggest two things they could mention, as questions.
No reward, no pressure, no hint about how many stars.
```

### Do we own a picture AI made?

In 2025 the US Copyright Office said protection covers only parts where a person decided enough of the creative expression. Typing a prompt isn't enough by itself. For a logo or a mascot, have a person design it.

## Sources

- FTC: advertising FAQs for small business: https://www.ftc.gov/business-guidance/resources/advertising-faqs-guide-small-business
- FTC: final rule banning fake reviews: https://www.ftc.gov/news-events/news/press-releases/2024/08/federal-trade-commission-announces-final-rule-banning-fake-reviews-testimonials
- US Copyright Office: AI and what can be protected: https://www.copyright.gov/newsnet/2025/1060.html

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the FTC, the US Copyright Office, Google and a HubSpot survey, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't legal advice, and we don't promise results.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the FTC, the US Copyright Office, Google and a HubSpot survey, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't legal advice, and we don't promise results. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-marketing/claims-and-reviews/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

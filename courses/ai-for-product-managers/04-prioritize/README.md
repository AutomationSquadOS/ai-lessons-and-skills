# Prioritize without fooling yourself

**Lesson page:** [automationsquad.ai/learn/ai-for-product-managers/prioritize/](https://automationsquad.ai/learn/ai-for-product-managers/prioritize/)  
**Course:** [AI for product managers](../README.md), lesson 4

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to see which items on your list are really a tie.

**Have ready:** five to ten items you're choosing between.

## A 412 doesn't beat a 398

RICE takes four guesses, multiplies and divides them, and hands you a number that looks exact. It isn't. If your guess on effort could be off by half, a lot of your ranking is a tie. Knowing that is useful. You can stop arguing about the math and pick on strategy.

## Steps

1. **Score your list in the tool.** It's [on this page](https://automationsquad.ai/learn/ai-for-product-managers/prioritize/#tool). It marks the ties.
2. **Send the request below for the shaky guesses.** It asks where each number came from.
3. **Fix one number.** The one that would change the order.
4. **Then decide.** Write down why in one sentence. You'll be asked.

## Prompt: Question my scores

It doesn't get to pick numbers.

```text
Here's my priority list with RICE scores: reach, impact, confidence, effort. [paste]
Goal this quarter: [one line]

Don't change or suggest any number. Ask me:
- For each reach: measured or guessed? Over what time?
- For each impact: on which metric, and what would I see if I were wrong?
- Any confidence over 80%: what's the proof?
- For each effort: who said so, and does it cover testing, launch and support?

One item at a time, worst guess first. Then tell me which single number, if it moved, would change my top three. List anything on here that doesn't serve the goal at all.
```

## How to tell it worked

- You found a tie you'd been treating as a ranking.
- One guess became a fact.
- Your reason fits in a sentence.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. This is its first reply, shortened. It then waits for your answers.

```text
1. New logo page
I'm starting here because it has 100% confidence despite having no obvious connection to reducing cancellations in the first 60 days.

- Reach, 9,000: measured or guessed? Over what time period?
- Impact, 0.25: on which metric? What would you observe if you were wrong?
- Confidence, 100%: what's the proof that justifies complete confidence?
- Effort, 0.5: who provided this estimate? Does it cover testing, launch and support?

How does a new logo page help prevent customers from cancelling within their first 60 days?
```

## If you get stuck

Everything's a tie? Then the scores can't help you. Which one would you be sorry to have skipped a year from now?

## More, when you need it

### Can AI score my backlog for me?

It will, and the numbers will look sensible. It's never met your users or your code, so they're made up. In Mixpanel's survey, only 11.5% said that AI made them more confident about these calls.

### Say no to a big customer

Kind, clear, no false hope.

```text
Help me say no to a feature request. What they asked for: [general]. The problem behind it: [what they told me]. Why not now: [the honest reason I can share]
Under 130 words. First show I understood the problem. Then the no, in one plain sentence. Then what they can do today.
No "we'll add it to our roadmap", no "great idea", no date.
```

## Sources

- Mixpanel: AI and the prioritization call, December 2026: https://mixpanel.com/blog/ai-for-product-leaders-report
- Intercom: RICE, by the team that made it: https://www.intercom.com/blog/rice-simple-prioritization-for-product-managers/

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the Nielsen Norman Group, Mixpanel's survey and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the Nielsen Norman Group, Mixpanel's survey and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-product-managers/prioritize/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

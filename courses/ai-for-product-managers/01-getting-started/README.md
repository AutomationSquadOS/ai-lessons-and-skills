# Get started: argue with it

**Lesson page:** [automationsquad.ai/learn/ai-for-product-managers/getting-started/](https://automationsquad.ai/learn/ai-for-product-managers/getting-started/)  
**Course:** [AI for product managers](../README.md), lesson 1

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to find the hole in your idea before your engineers do.

**Have ready:** an idea you like a bit too much.

## Nobody needs a longer PRD

AI will happily write nine pages. Nobody will read them, and you'll feel done. Use it for the thing people are too polite to do: tell you why this won't work.

| Good job for AI | Keep it with you |
| --- | --- |
| Poke holes in an idea | Decide if it's worth building |
| Sort 400 comments into groups | Know which customer is worth calling |
| Turn notes into a first draft | The sentence that says why |
| Mock up a rough screen | Watch a real person use it |

## Steps

1. **Write your idea in three sentences.** Who, what's hard for them, what you'd change.
2. **Send the request below.** In [ChatGPT](https://chatgpt.com), [Claude](https://claude.ai) or [Gemini](https://gemini.google.com).
3. **Pick the objection that stings.** That's the one to go and check.
4. **Find out this week.** One call or one query. Not a workshop.

## Prompt: Make the case against it

Leave out names and anything not announced.

```text
Here's a product idea. [who it's for, what's hard for them today, what we'd change]

Don't improve it. Argue against it as four people:
1. The customer who already has a workaround they like
2. The engineer who'll maintain it
3. The salesperson who has to explain it in one line
4. Me, a year from now, turning it off

Two sentences each. Be specific to this idea.

Then tell me:
- The one belief that, if it's wrong, sinks the whole thing
- The cheapest way to check that belief this week, without building anything
- What result would make me stop

Don't invent data, users or competitors.
```

## How to tell it worked

- One objection made you wince.
- You know what you'd have to see to stop.
- You checked something real.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened. The idea was a button that texts every late payer at a small gym once a week.

```text
1. The customer: "Your button saves me typing but takes away my judgment about who needs chasing."
2. The engineer: "Making sure someone who paid this morning doesn't receive a late-payment text this afternoon is the hard part."
3. The salesperson: "I'm selling fewer administrative steps, not necessarily more money collected."
4. You, a year from now: "Every exception became a support issue."

The belief that sinks it: gym owners text people one by one because they have to, not because they prefer to.

Cheapest check this week: ask five owners to walk you through their last late payment. Would they have sent everyone the same text?

Stop if: four of the five still want to look at each name first.
```

## If you get stuck

The objections are bland? Add a fact it can bite: "We tried this in 2024 and 3% used it."

## More, when you need it

### Will AI replace product managers?

It's taking over a lot of the writing. In Mixpanel's survey, few people used it to choose which problems to work on. Deciding, and living with the decision, is still the job.

### Which app should I use?

Whichever one your company has approved for its data. After that, try the same prompt in two. Here's how to [test two apps](https://automationsquad.ai/learn/ai-basics/test-two-ais/).

## Sources

- Mixpanel: AI and the prioritization call, December 2026: https://mixpanel.com/blog/ai-for-product-leaders-report

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the Nielsen Norman Group, Mixpanel's survey and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the Nielsen Norman Group, Mixpanel's survey and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-product-managers/getting-started/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

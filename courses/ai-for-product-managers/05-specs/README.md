# A spec people finish reading

**Lesson page:** [automationsquad.ai/learn/ai-for-product-managers/specs/](https://automationsquad.ai/learn/ai-for-product-managers/specs/)  
**Course:** [AI for product managers](../README.md), lesson 5

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to write one page that answers what engineers will ask.

**Have ready:** an idea that survived lesson 1.

## The best part is what you're not building

Engineers don't need your vision again. They need to know what happens when the card is declined, the list is empty, or two people press save. Let AI be the engineer who asks. You answer, it writes down what you said.

## Steps

1. **Send the request below.** Let it interview you before it writes a word.
2. **Write the "why" line yourself.** If you can't, stop here.
3. **Cut it to one page.** Use the [one-page spec](https://automationsquad.ai/learn-files/ai-for-product-managers/one-page-spec.md).
4. **Read it with an engineer.** Together, for 15 minutes. Every question they ask goes in.

## Prompt: Interview me, then write one page

It asks like an engineer who's been burned before.

```text
Help me write a one-page spec. Don't write yet.

The idea: [three sentences]

Ask me one question at a time, up to ten. Go after what breaks: empty, full, slow, offline, no permission, two people at once, someone changes their mind halfway, old data, and who gets the support call.

Then write one page:
- Problem, with the proof I gave you
- Who it's for, and who it's not for
- What changes, as short "when... then..." lines
- What we're NOT doing
- Edge cases and what should happen
- How we'll know it worked: one number, where it is today, and when we'll look
- Open questions, each with an owner

Use my words. Mark anything I didn't answer as OPEN. Don't fill the gaps for me.
```

## How to tell it worked

- It fits on a page.
- Your engineer found less to ask.
- "Not doing" has at least three things in it.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. The feature was letting customers pause their plan. This is its whole first reply. It asks one question at a time.

```text
Question 1 of 10: Eligibility

Who should be allowed to pause their plan, and who shouldn't? Think about customers on free trials, annual plans, overdue payments, or customers who have already paused before.
```

## If you get stuck

It keeps growing? Say: "Cut anything an engineer wouldn't do differently because of."

## More, when you need it

### Split it into tickets

After the spec is agreed.

```text
Split this spec into small tickets. [paste]
Each one should be something a user could notice, or a step that has to come first. For each: a title that says what changes, "done when" lines I can check by hand, and what it depends on.
Put the riskiest one first, not the easiest. Don't add scope, and don't estimate. List any part of the spec you couldn't turn into a ticket.
```

### The spec is going to a coding agent, not a person

The same page works, plus the rules of the codebase. See how to [brief an agent](https://automationsquad.ai/learn/ai-for-developers/brief-the-agent/). Someone who can read the code still has to review what comes back.

## Sources

- Mixpanel: how product teams use AI, December 2026: https://mixpanel.com/blog/ai-for-product-leaders-report

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the Nielsen Norman Group, Mixpanel's survey and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the Nielsen Norman Group, Mixpanel's survey and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-product-managers/specs/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

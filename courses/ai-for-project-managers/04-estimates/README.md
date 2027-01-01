# Estimates with a range

**Lesson page:** [automationsquad.ai/learn/ai-for-project-managers/estimates/](https://automationsquad.ai/learn/ai-for-project-managers/estimates/)  
**Course:** [AI for project managers](../README.md), lesson 4

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to turn best, likely and worst cases into a date range you can defend.

**Have ready:** your task list, and ten minutes with whoever does the work.

## Ask for three numbers, not one

Ask "how long?" and you get the best case. Ask for the best, the likely and the worst, and people tell you what could go wrong. The calculator on this page blends the three into one figure and a range.

## Steps

1. **Ask the person doing the work.** Best case, likely case, worst case, in working days. Write down the reason for the worst.
2. **Paste them into the calculator.** It's [on this page](https://automationsquad.ai/learn/ai-for-project-managers/estimates/#tool). One task on each line.
3. **Look at the widest task.** A big gap means someone doesn't know something yet. Find out what.
4. **Give the range.** "18 to 25 working days" is honest. Say what would push it to the far end.

## Prompt: Better questions about time

AI writes the questions. Your team gives the numbers.

```text
I'm about to ask a [role] how long some tasks will take. Don't estimate for them.

Tasks: [list]

For each task, give me:
1. One question that brings out what could make it slow
2. One question about what has to be true for the best case
3. A question to check we mean the same thing by "done"

Then give me one line I can say if they answer with a single number, and one line if they seem nervous about giving a worst case.
Keep it friendly. This isn't a trap.
```

## How to tell it worked

- Every number came from a person who'll do the work.
- You gave a range and said why.
- The widest task has a next step to make it narrower.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened to one of three tasks.

```text
Add a gift card option
- What could slow it down? "Is there anything about how gift cards are purchased, delivered or redeemed that could make this more complicated?"
- Best case: "What would need to be true for this to be a straightforward addition?"
- Done: "Are we calling this done when customers can successfully buy, receive and redeem gift cards?"

If they give you one number:
"Thanks, that's helpful. What would the best-case and realistic worst-case timelines look like around that?"

If they seem nervous:
"Don't worry, I'm not holding you to these numbers. I'd just like to leave enough room for things we can't predict."
```

## If you get stuck

The range is huge? That's news, not failure. Do a two-day test on the riskiest task, then ask again.

## More, when you need it

### How does the calculator work?

For each task it takes (best + 4 × likely + worst) ÷ 6. That's the common three-point formula. The spread is (worst − best) ÷ 6. It adds the tasks as if they happen one after another, and the range is two spreads either side. If tasks overlap, put in only the chain that decides your end date.

### Can I trust the range?

It's a guide. It assumes the tasks don't affect each other, and real delays often come in groups. If one late supplier would hit four tasks, go wider.

### Explain it to a sponsor who wants one date

Give the date and the reason in the same breath.

```text
Help me explain a range to a sponsor who wants one date.
Range: [18 to 25 working days]. Main reason for the far end: [such as waiting on permits]. What would shorten it: [list]
Write what I'd say in 45 seconds. Plain, calm, no jargon.
Then give me an answer for "just tell me it'll be the 14th".
```

## Sources

- ProjectManagement.com: three-point estimating formulas: https://www.projectmanagement.com/wikis/368763/3-Points-Estimating

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the Association for Project Management, a state law survey, NPR and a project management reference, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. Your company's method and contracts win.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the Association for Project Management, a state law survey, NPR and a project management reference, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. Your company's method and contracts win. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-project-managers/estimates/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

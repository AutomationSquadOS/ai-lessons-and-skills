# Feedback you can count

**Lesson page:** [automationsquad.ai/learn/ai-for-product-managers/feedback-and-interviews/](https://automationsquad.ai/learn/ai-for-product-managers/feedback-and-interviews/)  
**Course:** [AI for product managers](../README.md), lesson 3

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to turn a pile of comments into numbers you can defend.

**Have ready:** 50 to 200 comments, with names and emails taken out.

## "Users love it" isn't a finding

Ask AI for themes and you'll get five neat ones, whatever you paste. Ask it to tag every comment, and you can count. Then check 20 tags by hand. If you disagree with four of them, don't trust the chart.

## Steps

1. **Send the request below.** In your approved tool.
2. **Check 20 random rows yourself.** Cover its tag. Write yours. Compare.
3. **Look at "other".** New problems hide there.
4. **Call three people from the biggest group.** The comment tells you what. The call tells you why.

## Prompt: Tag every comment

One row in, one row out.

```text
Tag this customer feedback. [paste rows with an ID, names removed]

Step 1. Read all of it. Suggest up to eight tags that describe the problem, not the feature they asked for. Add "praise", "other" and "can't tell". Stop and let me edit the list.

Step 2. Return a table with every row: ID, one main tag, a second tag if needed, a quote of up to ten words, and sure or unsure.

Step 3. Count the rows for each tag. The total must match the number I gave you. If it doesn't, say so.

Rules: don't merge rows, don't skip rows, don't fix their words. Then show me five rows that don't fit any tag well.
```

## How to tell it worked

- Every row has a tag and the count adds up.
- You agree with it on most of your 20.
- You talked to a real customer about the top one.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened. This is step 1, from 12 made-up rows. It stopped so we could edit the tags.

```text
I've read all 12 rows. Suggested tags:
- Poor discoverability: hard to find a setting or action
- Session instability: logged out too often
- Data loss: work disappears
- Functionality failure: something is broken
- Incorrect output: it works, but the result is wrong
- Date/time inconsistency: dates shift, or the time zone is wrong
- Visual discomfort: hard on the eyes
- Limited usability: something needed isn't there
- Praise, other, can't tell

"Broken" and "wrong result" are separate on purpose.

I'll stop here as requested. You can rename, remove or merge any of these before I go on.
```

## If you get stuck

It skips rows? Send 50 at a time, with the same tag list.

## More, when you need it

### Can I interview an AI user instead?

To practice your questions, yes. To learn what people want, no. The Nielsen Norman Group compared AI users with three of its own studies of real people. It found many of the answers too shallow to be useful. The AI users liked every idea, too. Real people push back. That's the useful part.

### Fix my interview questions

Do this before the call.

```text
Here are my interview questions. [paste] What I'm trying to learn: [one thing]
Mark each one: leading, about the future, two questions in one, or fine. Rewrite the bad ones so that they ask about the last time it really happened.
Cut it to seven. Then play a polite customer who gives short, vague answers, and let me practice following up.
```

## Sources

- Nielsen Norman Group: synthetic users: https://www.nngroup.com/articles/synthetic-users/
- Interaction Design Foundation: what that study found: https://ixdf.org/literature/article/ai-vs-researched-personas

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the Nielsen Norman Group, Mixpanel's survey and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the Nielsen Norman Group, Mixpanel's survey and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-product-managers/feedback-and-interviews/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

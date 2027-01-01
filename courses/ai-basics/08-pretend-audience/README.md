# Test an idea on a pretend audience

**Lesson page:** [automationsquad.ai/learn/ai-basics/pretend-audience/](https://automationsquad.ai/learn/ai-basics/pretend-audience/)  
**Course:** [AI basics](../README.md), lesson 8

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to hear where people may get bored or confused before you post.

**Have ready:** a draft: a post, an ad, a video script, or screenshots of a page.

## What you get out of it

Real people scroll past and never say why. Made-up readers will tell you the exact line where they would stop. They can't tell you what will sell or go viral, because they are the AI's guess at a person. Use them to fix a draft, then show it to real people.

## Steps

1. **Describe five real types of customer.** Give each one a job, a worry and a reason to say no. Use what customers have told you, without their names.
2. **Make at least one hard to please.** AI likes to be nice. A reader who is busy and doubtful tells you more.
3. **Paste the draft and run the prompt.** Ask where each one stops. "Do you like it?" only gets you a yes.
4. **Fix what two or more trip over.** One complaint is an opinion. The same line twice is worth a rewrite.
5. **Try it on one real person.** Send the new version to a customer or friend, and ask the same question.

## Prompt: Five readers, one draft

Fill in the people first. The more real the details, the better the answers.

```text
Read my draft as five different people, one at a time. Don't let them agree with each other to be polite.

People:
1. [age, job, what worries them, why they'd say no]
2. [...]
3. [...]
4. Someone in a hurry who sees 50 of these a day
5. Someone who doubts every claim

For each one, tell me:
- the exact line where they'd stop, copied word for word
- what they were thinking at that moment
- one question the draft didn't answer

Then list the lines that lost two or more people, worst first.
Don't tell me how many people will like it or buy. You can't know that.

Draft: [paste it here]
```

## How to tell it worked

- Each reader points at a line that is really in your draft.
- The five don't all say the same thing.
- You changed something, and a real person saw it too.

## If you get stuck

Everyone loves it? Add "This draft failed with real readers. Explain why" and run it again.

## More, when you need it

### Can I test a sign-up page this way?

Yes. Attach one screenshot for each step, in order.

```text
These screenshots show my sign-up, in order.
Go through it as [a type of customer] who found it today and has two minutes.
At each screen, say what you think it wants, what makes you unsure, and whether you go on.
Stop at the first screen where you'd give up and tell me why.
Don't suggest a redesign. Give me the smallest change that would keep you going.
```

### How close are made-up people to real ones?

Close on some things and wrong on others, so check before you spend money.

| Who looked | What they found |
| --- | --- |
| Nielsen Norman Group, comparing with its own user research | The AI users were too positive. They said they had finished courses that real people often gave up on |
| Nielsen Norman Group, a review of three studies | AI copies of real people did best when built from long interviews. The made-up answers varied less than real ones |
| A study of one Google ad campaign, November 2026 | It guessed click rates better than simple methods, but changing the wording of the prompt moved the results by 8 to 30% |

### What should I never decide this way?

- A price
- Whether to launch, or drop, a product
- Anything about health, safety or the law
- What a group of people you don't know thinks or needs

### Can I show the answers as customer feedback?

No. Nobody real said it. Never use a made-up quote as a review or a testimonial, and tell your team where the comments came from.

### Are there tools made for this?

Microsoft has a free research project called TinyTroupe that plays out groups of made-up people, for example to look at an ad. It needs Python and an AI key, and Microsoft says it is for research and simulation only. The prompt above is enough to start. We have not run TinyTroupe.

## Sources

- Nielsen Norman Group: Synthetic users: https://nngroup.com/articles/synthetic-users/
- Nielsen Norman Group: What studies of simulated people found: https://www.nngroup.com/articles/ai-simulations-studies/
- Study: persona simulation for an ad campaign (preprint, November 2026): https://arxiv.org/pdf/2611.08840
- Microsoft: TinyTroupe: https://github.com/microsoft/TinyTroupe

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. Facts checked December 26, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-basics/pretend-audience/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

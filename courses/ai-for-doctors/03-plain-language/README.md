# Handouts people can read

**Lesson page:** [automationsquad.ai/learn/ai-for-doctors/plain-language/](https://automationsquad.ai/learn/ai-for-doctors/plain-language/)  
**Course:** [AI for doctors](../README.md), lesson 3

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to turn a handout into words a worried person can follow.

**Have ready:** a handout your clinic already uses and has approved.

## Aim for sixth grade, for everyone

The US agency for healthcare quality suggests writing at a fourth to sixth grade level. That isn't talking down. People who are scared or in pain read worse than usual, doctors included.

## Steps

1. **Paste the handout into the checker.** It's [on this page](https://automationsquad.ai/learn/ai-for-doctors/plain-language/#tool). No patient details.
2. **Send the request below.** It changes the words, not the medicine.
3. **Compare them side by side.** Is every number, warning and "call us if" still there?
4. **Ask one person to say it back.** A low grade doesn't prove that people understand it.

## Prompt: Same medicine, plainer words

Use an approved handout. No patient in it.

```text
Rewrite this approved patient handout at about a sixth grade reading level. [paste]

Rules:
- Don't add, remove or change any medical fact, number, dose, time or warning
- Put what to do first, then why
- Put when to call us and when to call 911 in their own box, copied exactly
- Short sentences. Say "you". Swap medical words for everyday ones, and keep the medical name in brackets once
- No scary words and no false comfort

Then show a table with every number and warning from the original beside your version, so I can check that none got lost. List anything you found unclear. Don't guess.
```

## How to tell it worked

- Every number and warning survived.
- The grade dropped and it still sounds kind.
- Someone outside medicine could say it back.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened. The handout was invented, so don't give it to a patient. It added the word "pain", which wasn't in the original. That's why you check.

```text
Middle ear infection [acute otitis media]

Give the prescribed antibiotic 2 times a day for 10 days. Keep giving it even if the symptoms go away.

You may give acetaminophen every 6 hours as needed for pain or discomfort. Do not give more than 4 doses in 24 hours.

When to call us: fever above 102.2 F, no improvement after 72 hours, or drainage from the ear.

When to call 911: difficulty breathing, a stiff neck with fever, or a seizure.

Unclear in the original:
- How much medicine to give isn't stated
- When do the 48 to 72 hours start?
- Who decides if a follow-up is needed?
- The reasons weren't given, so it didn't make any up
```

## If you get stuck

Still at tenth grade? Long sentences are the usual reason. Ask it to split any sentence over 15 words.

## More, when you need it

### Can AI translate a handout?

It can draft one. A qualified medical translator has to check it before a patient sees it. One wrong word about how often to take something can do real harm.

### Practice explaining something hard

Out loud, before the visit.

```text
Play a patient who's hearing about [condition] for the first time. You're made up, worried, and you don't know medical words.
I'll explain. When I use a word you wouldn't know, stop me and ask. When I go on too long, look lost.
At the end, tell me what you think I said, in your own words, and what you'd still be scared to ask.
Don't correct my medicine. That isn't your job here.
```

## Sources

- AHRQ: make materials easy to understand: https://www.ahrq.gov/health-literacy/improve/precautions/tool11.html

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the AMA, HHS, AHRQ, OpenAI and the sources listed at the end of each lesson. No doctor reviewed it. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI, not medicine. Nothing here is advice about diagnosis or treatment. Your clinic's policy, your state's law and your own judgment win.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the AMA, HHS, AHRQ, OpenAI and the sources listed at the end of each lesson. No doctor reviewed it. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI, not medicine. Nothing here is advice about diagnosis or treatment. Your clinic's policy, your state's law and your own judgment win. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-doctors/plain-language/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

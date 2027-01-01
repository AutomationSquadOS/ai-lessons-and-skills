# Letters and emails clients understand

**Lesson page:** [automationsquad.ai/learn/ai-for-lawyers/client-letters/](https://automationsquad.ai/learn/ai-for-lawyers/client-letters/)  
**Course:** [AI for lawyers](../README.md), lesson 6

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to explain a legal point to a client in plain words, with the confidential parts left out.

**Have ready:** one update you owe someone.

## Answer, reason, next step

Clients read for three things: where they stand, why, and what they have to do. Put them in that order. Let AI build the frame with blanks, and fill in the facts in your own system.

## Steps

1. **Write the answer in one line.** "The judge said no, and we have two options." If you can't, you're not ready to write.
2. **Send the request below.** Use [client], [other side] and [date]. Keep the facts general.
3. **Take out the comfort words.** AI loves "strong case" and "rest assured". Don't promise results.
4. **Fill in the blanks yourself.** Do that in your email or document system, not in the chat.

## Prompt: A status letter with blanks

The frame only. The facts go in later.

```text
Write a client update I can fill in. Plain English, 8th grade level, under 200 words.

Situation in general terms: [such as a motion was denied and the case goes on]
What it means for them: [one line]
What happens next, and when: [list]
What I need from them: [one thing]

Rules:
- First sentence gives the news
- Use [client], [other side], [amount] and [date] as blanks
- No legal terms without a short explanation
- No promise about the outcome, no "strong case", no "rest assured"
- End with the one thing they need to do

Then list the questions this client will probably ask when they read it.
```

## How to tell it worked

- A client could repeat the news after one read.
- There's no promise in it.
- You answered the obvious next question.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened to five of the ten questions. No real case.

```text
[client], the judge denied the request to the court, which means your case will continue.

What this means for you
Your case will take longer to resolve. The amount at issue is [amount]. We do not yet know how or when the case will end.

What happens next
- By [date], we and [other side] will exchange documents related to the case.
- On [date], we will meet to see if we can reach an agreement and end the case without a trial.

What I need from you
Please send me any emails related to the job by [date].

They'll probably ask
- Is this bad news for my case?
- How much longer will this take?
- Will this cost me more money?
- Do I need to attend the meeting?
- What emails should I send, and what if I deleted some?
```

## If you get stuck

Still sounds like a brief? Say "Write what I'd say if they called me right now".

## More, when you need it

### Calm down a hot email

Write the angry version on paper first. Then describe the point in neutral words.

```text
Rewrite this so it's firm and polite. It goes to opposing counsel, so assume a judge will read it one day.
Keep every factual point. Cut adjectives, sarcasm and guesses about motive.
Under 120 words. End with a clear ask and a date.
List anything I should not put in writing.

My draft, with names and case facts taken out:
[paste it]
```

### Write for your website

Check your state's advertising rules before it goes up.

```text
Write a 300-word plain-English page that answers: "[question clients ask]" for people in [state].
General information only. No promises, no "best", no "expert" or "specialist".
Mark every legal statement with [CHECK] so I can confirm it.
End with when someone should talk to a lawyer.
```

### Intake questions for a new matter

Have a person ask them. A new client is telling you private things.

```text
List the questions to ask in a first call about a possible [type of] matter in [state].
Put deadline and conflict-check questions first.
Plain words, one question per line, in the order a nervous person would find easiest.
Mark the ones where the answer might mean we should not take the case.
```

## Sources

- The Bar Examiner: ABA Formal Opinion 512 explained: https://thebarexaminer.ncbex.org/article/fall-2024/generative-artificial-intelligence-tools/
- Proskauer: privilege and public AI tools: https://www.proskauer.com/alert/sdny-addresses-privilege-and-work-product-implications-of-using-unsecured-public-AI-tools

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the ABA opinion, court coverage, university research and named law firms, listed at the end of each lesson. The prompts and examples are ours, and the clauses are made up. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't legal advice, and your state's rules come first.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the ABA opinion, court coverage, university research and named law firms, listed at the end of each lesson. The prompts and examples are ours, and the clauses are made up. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't legal advice, and your state's rules come first. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-lawyers/client-letters/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

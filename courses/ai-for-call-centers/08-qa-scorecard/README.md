# Score a call fairly

**Lesson page:** [automationsquad.ai/learn/ai-for-call-centers/qa-scorecard/](https://automationsquad.ai/learn/ai-for-call-centers/qa-scorecard/)  
**Course:** [AI for call centers](../README.md), lesson 8

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to score calls so people get better, not scared.

**Have ready:** two or three calls, and the person who took them.

## AI finds the moment. You give the score.

Phone systems can now score every call with AI. That's tempting. But it can mishear an accent, miss a joke and mark down somebody kind. So let it point to a line in the call, and let a person decide. Nobody should lose pay or a job over a number a machine made.

| What good looks like | Points |
| --- | --- |
| Said who they were and asked how to help | 5 |
| Checked who it was, our way (must pass) | 15 |
| Let the caller finish | 10 |
| Said the problem back | 10 |
| Right answer, same as the policy (must pass) | 25 |
| Promised only what we can do (must pass) | 15 |
| Said what happens next, and when | 10 |
| Left a note somebody else can use | 10 |

## Steps

1. **Open the [scorecard](https://automationsquad.ai/learn-files/ai-for-call-centers/qa-scorecard.csv).** Eight yes-or-no questions. It adds up by itself.
2. **Score one call alone, then together.** Where you don't agree, the question is unclear. Fix the question.
3. **Send the request below.** With a made-up call, or in a tool your company approved for real ones.
4. **Talk the same week.** One thing to keep, one thing to try.

## Prompt: Find the moments in a call, without a score

Only use real calls in a tool your company approved. Take out names and numbers.

```text
Read this call and help me coach the person who took it. Don't give a score and don't judge the person.

Our eight questions: [paste from the scorecard]
Our policy for this kind of call: [paste the part that matters]

For each question:
- Say YES, NO or CAN'T TELL
- Quote the exact line that shows it. No quote, then it's CAN'T TELL
- If the answer depends on tone, say CAN'T TELL. You only have words

Then:
1. One thing that went well, with the quote
2. One thing to try next time, and a sentence they could have said
3. Anything they promised that isn't in the policy
4. Was the caller's problem caused by us, before this call? If so, say what we should fix

Mistakes in the text may come from the machine that typed it up, so point out words that look wrong.

The call:
[paste]
```

## How to tell it worked

- Every yes and no has a quote.
- You listened to the part it points to.
- The person who took the call got to talk first.

An example written by Automation Squad, not a real result:

```text
3. Let the caller finish: NO
"So it's leaking, and then the... / Okay so what's the model number?"

5. Right answer: YES
"Parts are covered for 90 days after the repair."

8. Note: CAN'T TELL. I don't see the note.

Try next time: "Go on, and then what happened?"

Caused by us: she'd been told Monday, and nobody came. Fix the call-back list, not the person.
```

## If you get stuck

Everybody gets 95? The questions are too easy, or you only pick good calls. Pick by number: every tenth call.

## More, when you need it

### How many calls should I score?

A few a month for each person, picked at random, and talked about, beats a hundred nobody sees. Add any call a customer complained about.

### Our system scores every call. Now what?

Check it. Score ten of the same calls yourself. If you don't agree on more than one or two, don't use its number for anything yet.

### Can I use the score for pay?

Talk to HR first, and never use an AI score alone. Some states have rules about AI and jobs. See [hiring rules](https://automationsquad.ai/learn/ai-for-hr/hiring-rules/).

## Sources

- Zendesk: what goes on a QA scorecard: https://www.zendesk.com/blog/quality-assurance/workforce-optimization/qa-scorecard/

This course was written with AI help, using Claude, which Anthropic makes. The facts come from Gartner, the FCC, the PCI Security Standards Council, SQM Group, the US Bureau of Labor Statistics and the other sources listed at the end of each lesson. The prompts and examples are ours, the company in them is invented, and the prompts have not been run. It isn't legal advice. Check your state's rules on recording and AI calls before you switch anything on.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from Gartner, the FCC, the PCI Security Standards Council, SQM Group, the US Bureau of Labor Statistics and the other sources listed at the end of each lesson. The prompts and examples are ours, the company in them is invented, and the prompts have not been run. It isn't legal advice. Check your state's rules on recording and AI calls before you switch anything on. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-call-centers/qa-scorecard/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

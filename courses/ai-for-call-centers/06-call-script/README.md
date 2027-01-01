# A script people will use

**Lesson page:** [automationsquad.ai/learn/ai-for-call-centers/call-script/](https://automationsquad.ai/learn/ai-for-call-centers/call-script/)  
**Course:** [AI for call centers](../README.md), lesson 6

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to write a call script that sounds like a person.

**Have ready:** your five most common calls, and what you may promise on each.

## A path, not a speech

Nobody likes being read to. So fix only the parts that must be the same every time: the recording line, the check on who it is, and the promise at the end. The middle belongs to the person talking.

| Part | Say something like |
| --- | --- |
| Hello | "Pinewick, this is Dana. How can I help?" |
| Say it back | "So it stopped mid-cycle and there's water in it. Right?" |
| Check | "Can I get the phone number on the job?" |
| Hold | "I need two minutes. Hold, or should I call you back?" |
| Don't know | "I don't want to guess. I'll call you by 3." |
| What's next | "Tuesday, 8 to 10. You'll get a text Monday night." |

## Steps

1. **Open the [script](https://automationsquad.ai/learn-files/ai-for-call-centers/call-script.md).** One page, with blanks.
2. **Send the request below.** It fills in the middle from your top five calls.
3. **Read it out loud to somebody.** Cut every line that sounds like a letter.
4. **Let two people try it for a day.** Keep what they changed.

## Prompt: Turn our top calls into a one-page script

Real policy, no real callers.

```text
Write a one-page phone script for our team. It should sound like a helpful neighbor, not a company.

We are: [company, what we do]
Top five reasons people call, and what we do about each:
1. [reason]: [what we do], we may promise [what]
2. ...
How we check who it is: [your rule]
Who gets the calls we can't solve: [name or team]

For each reason, give me:
- One question to ask first
- Two or three steps, as notes and not full sentences
- One line the person can say word for word that makes the promise, with a day or a time
- When to hand it over

Also write one line for each of these: putting somebody on hold, not knowing the answer, saying no, and ending the call.

Rules: no "valued customer", no "unfortunately", no "I understand your frustration". Nobody should have to say a sentence longer than 15 words. Don't add a promise I didn't give you. If a policy is missing, write [ASK THE BOSS].
```

## How to tell it worked

- It fits on one page.
- Every promise is one you can keep.
- Somebody used it on a real call and didn't sound like a robot.

An example written by Automation Squad, not a real result:

```text
"WHERE'S MY REPAIR?"
Ask: "What's the phone number on the job?"
- Look up the window
- Running late? Say how late, first thing
Say: "They're running an hour behind. You'll see them by 11."
Hand over: second missed window goes to the shift lead

SAYING NO
"I can't take the visit fee off. Here's what I can do."

DON'T KNOW
"I don't want to guess. I'll call you by 3."
```

## If you get stuck

Still stiff? Record yourself explaining it to a friend, type that up, and ask AI to shorten it.

## More, when you need it

### Somebody is angry. Where's that script?

Don't use one. [Upset customers](https://automationsquad.ai/learn/ai-for-customer-service/upset-customers/) has opening lines and a way to practice.

### What about sales calls?

Different job. Start with [AI for sales](https://automationsquad.ai/learn/ai-for-sales/).

### Should new people read it word for word?

For two days, maybe. Then take it away for the calls they know.

## Sources

- Call Centre Helper: calming a caller down: https://www.callcentrehelper.com/the-best-de-escalation-techniques-218842.htm

This course was written with AI help, using Claude, which Anthropic makes. The facts come from Gartner, the FCC, the PCI Security Standards Council, SQM Group, the US Bureau of Labor Statistics and the other sources listed at the end of each lesson. The prompts and examples are ours, the company in them is invented, and the prompts have not been run. It isn't legal advice. Check your state's rules on recording and AI calls before you switch anything on.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from Gartner, the FCC, the PCI Security Standards Council, SQM Group, the US Bureau of Labor Statistics and the other sources listed at the end of each lesson. The prompts and examples are ours, the company in them is invented, and the prompts have not been run. It isn't legal advice. Check your state's rules on recording and AI calls before you switch anything on. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-call-centers/call-script/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

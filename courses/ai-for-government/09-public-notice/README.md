# A notice people understand

**Lesson page:** [automationsquad.ai/learn/ai-for-government/public-notice/](https://automationsquad.ai/learn/ai-for-government/public-notice/)  
**Course:** [AI for government](../README.md), lesson 9

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to turn a notice or letter into something a busy neighbor gets the first time.

**Have ready:** one notice or letter that makes the phone ring.

## Every confusing letter is a phone call

"Failure to remit payment in a timely manner may result in the discontinuation of service." Or: "Pay by March 3, or we'll turn off your water." Same message. The second one doesn't make anybody call to ask what it means. The federal plain language guide puts one rule first: write for the person reading.

- **First line:** what's happening and what they have to do.
- **Then:** when, where, how much, who to call.
- **Last:** the legal part, word for word, if the law wants it.

## Steps

1. **Paste it in the checker.** It's [on this page](https://automationsquad.ai/learn/ai-for-government/public-notice/#tool). Nothing leaves your computer.
2. **Underline what can't change.** Dates, amounts, and any words the law makes you use.
3. **Send the request below.** It rewrites the rest.
4. **Read both versions side by side.** Did "must" turn into "should"? That's a different rule.
5. **Ask somebody who doesn't work there.** "What would you do after reading this?"

## Prompt: Make this notice easy to read

Take out any one person's name, address and account.

```text
Rewrite this notice from a [town, county] office so a busy person gets it the first time. Aim for 6th to 8th grade.

Who gets it: [who]
What they have to do: [one thing]
Words that can't change because of the law: [paste, or "ask me"]

[paste the notice]

Rules:
- First line: what's happening and what to do, with the date
- Then short headings that are questions, such as "How much is it?" and "Who can I call?"
- One idea in a sentence. Say "you" and "we"
- Keep every date, amount, place and phone number exactly
- Keep must as must and may as may
- Put the required legal words at the end, untouched, under "The legal notice"

Then give me:
1. A table of every date, amount and "must" in the old one and where it is in the new one
2. Anything in the old one you weren't sure about
3. A version under 40 words for a text or a post
4. Three questions people will still call about
```

## How to tell it worked

- The first line says what to do.
- Every date and amount matches.
- The checker says 8th grade or below.

An example written by Automation Squad, not a real result:

```text
We're closing Elm Street on Tuesday, March 9, from 7 am to 4 pm. Please move your car by 7 am.

Why?
We're fixing the water pipe.

Will my water be off?
Yes, from about 9 to noon.

Who can I call?
Public works, 555-0142, 7 am to 4 pm.

The legal notice
[your words, unchanged]

Text version: "Elm St closed Tue March 9, 7 am to 4 pm. Move your car by 7. Water off about 9 to noon. Questions: 555-0142."

They'll still ask: what if it rains?
```

## If you get stuck

Is the attorney worried? Keep the legal notice as it is and put your plain one on top of it.

## More, when you need it

### Can AI translate it?

As a first draft, for a flyer about the picnic. For anything about money, rights, health or safety, have a fluent person check it before it goes out. In the 2026 survey, 15% of local governments were already using AI for translation and 31% were trying it out.

### What grade should I aim for?

Eighth or below is a common goal for public writing. It isn't an insult. Lawyers like short letters too.

### How do I answer an angry email?

Take the name off, then use the [reply prompts](https://automationsquad.ai/tasks/customer-support/). Read it out loud before you send it. It's a public record, and it may be on a screen at the next meeting.

## Sources

- Digital.gov: plain language principles: https://digital.gov/guides/plain-language/principles
- Digital.gov: short and simple: https://digital.gov/guides/plain-language/principles/short-simple

This course was written with AI help, using Claude, which Anthropic makes. The facts come from US federal rules, state agencies, the University of North Carolina's School of Government, Harvard's procurement guides, national surveys and the other sources listed at the end of each lesson. The prompts and examples are ours, the towns and numbers in them are invented, and the prompts have not been run. It isn't legal, tax or procurement advice. Your state's law comes first, and your attorney knows it.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from US federal rules, state agencies, the University of North Carolina's School of Government, Harvard's procurement guides, national surveys and the other sources listed at the end of each lesson. The prompts and examples are ours, the towns and numbers in them are invented, and the prompts have not been run. It isn't legal, tax or procurement advice. Your state's law comes first, and your attorney knows it. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-government/public-notice/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

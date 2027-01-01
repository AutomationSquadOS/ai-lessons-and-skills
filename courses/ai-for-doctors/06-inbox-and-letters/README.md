# The inbox and the letters

**Lesson page:** [automationsquad.ai/learn/ai-for-doctors/inbox-and-letters/](https://automationsquad.ai/learn/ai-for-doctors/inbox-and-letters/)  
**Course:** [AI for doctors](../README.md), lesson 6

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to build reply templates that sound like you and save the back and forth.

**Have ready:** the five questions you answer every week.

## Build it empty, fill it in the chart

You don't need to give AI a patient to get help with your inbox. Ask for a template with blanks. Fill it in inside your record system. You get the speed, and the details never leave.

## Steps

1. **List your five most common messages.** As topics: "lab result is normal", "needs a visit first".
2. **Send the request below.** One topic at a time.
3. **Have a colleague read it.** Is anything missing that a patient should be told?
4. **Save it in your record system.** Read it each time before it goes. Blanks left in are the classic mistake.

## Prompt: A reply template with blanks

Topics only. No patient, not even a hint of one.

```text
Write a message template a doctor's office can send through a patient portal.

Topic: [such as a normal lab result]
What I always want to say: [your points]
What I never want to say: [such as anything that sounds like a promise]
What they should do next: [one thing]

Rules:
- Sixth grade reading level, warm, under 100 words
- Use [BLANKS IN CAPITALS] for anything about the patient
- Don't add medical advice, doses or reassurance I didn't give you
- Leave a line that says [WHEN TO CALL US OR 911: DOCTOR FILLS IN]

Then list questions a patient would send back after reading it, so I can answer them up front.
```

## How to tell it worked

- Fewer people write back confused.
- It sounds like you.
- No blank was left in a sent message.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened to five of the twelve questions. No patient in it.

```text
Hi [PATIENT NAME],

Your result for [LAB TEST NAME] was in the normal range. I looked at your result myself.

Please keep your next scheduled visit on [APPOINTMENT DATE AND TIME].

Thank you,
[DOCTOR NAME]

[WHEN TO CALL US OR 911: DOCTOR FILLS IN]

Patients may ask
- What was my exact result?
- Does this mean I am healthy?
- Why am I still having symptoms?
- Do I still need to take my medicine?
- Were all my lab results normal, or just this one?
```

## If you get stuck

Sounds like a call center? Paste three sentences you'd really say, with no patient in them, and ask it to match.

## More, when you need it

### Appeal an insurance denial

Build the frame. Add the facts in your own system.

```text
Build a template for an appeal letter to a health insurer.
Reason they gave: [in general terms, such as "not medically necessary"]. Type of service: [general]
Sections: what we're asking for, why their reason doesn't hold, the facts of the case [BLANK], the policy line it meets [BLANK, WITH PAGE], what happens without it [BLANK], what we want and by when.
Firm and polite, one page. Don't make up a guideline, a study or a policy number.
```

### Our system drafts replies with AI. Is that okay?

If your clinic set it up, it can help. A Dartmouth study of 146,000 patient conversations found that heavy fixing can take longer than writing it yourself. So start with short, common messages, and skip the draft when it's far off.

## Sources

- Dartmouth, July 2026: when AI drafts save doctors time: https://home.dartmouth.edu/news/2026/07/ai-mistakes-can-cost-doctors-time-when-writing-patients

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the AMA, HHS, AHRQ, OpenAI and the sources listed at the end of each lesson. No doctor reviewed it. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI, not medicine. Nothing here is advice about diagnosis or treatment. Your clinic's policy, your state's law and your own judgment win.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the AMA, HHS, AHRQ, OpenAI and the sources listed at the end of each lesson. No doctor reviewed it. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI, not medicine. Nothing here is advice about diagnosis or treatment. Your clinic's policy, your state's law and your own judgment win. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-doctors/inbox-and-letters/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

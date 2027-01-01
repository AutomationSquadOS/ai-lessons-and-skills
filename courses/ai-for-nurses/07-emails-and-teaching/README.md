# Emails, huddles and in-services

**Lesson page:** [automationsquad.ai/learn/ai-for-nurses/emails-and-teaching/](https://automationsquad.ai/learn/ai-for-nurses/emails-and-teaching/)  
**Course:** [AI for nurses](../README.md), lesson 7

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to draft an email, a two-minute huddle or a 15-minute in-service from rough notes.

**Have ready:** rough notes. Messy is fine, as long as no patient or coworker is named.

## You bring the facts. It does the typing.

This is the safest place to save time, because no one's care depends on it. Give it your notes, who will read it and how long it should be.

| Job | Say who and how long |
| --- | --- |
| Email to your manager | "Under 120 words. One clear ask." |
| Shift swap | "Three sentences. Friendly. Give two dates." |
| Huddle | "Two minutes, spoken. One change, why, and what to do today." |
| In-service | "15 minutes with one activity. Tired night-shift nurses." |

## Steps

1. **Dump your notes.** Speak them if that is quicker. Swap names for roles, such as "a coworker".
2. **Pick the job from the table.** Add the reader and the length to the request below.
3. **Read it out loud.** Cut whatever you wouldn't say. Those lines give AI writing away.
4. **Check every fact against your notes.** It may have added a date, a reason or a promise you didn't make.
5. **Send it from your own email.** You send it. Don't give the app your work inbox unless your employer says so.

## Prompt: Turn notes into something you can send or say

One request for all four jobs.

```text
Turn my notes into [an email / a shift swap request / a two-minute huddle / a 15-minute in-service plan].

Who it's for: [reader or audience]
What I want them to do: [one thing]
Length: [words or minutes]
Tone: plain, warm, direct. Like a nurse talking to a colleague.

Use only my notes. If a fact is missing, write [blank].
No long introduction. No buzzwords.
Then give me one shorter version.

Notes:
[paste them here, with no patient or staff names]
```

## How to tell it worked

- The ask is in the first two sentences.
- It sounds like you when you read it out.
- No fact in it is new to you.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. This is the 30-second version of the huddle talk. It left the charging time blank in the longer one, because our notes didn't say.

```text
Quick reminder about the bladder scanner. It was dead three times last week, and it takes a while to charge.

Please put it back on the charger in the clean supply room after each use.

Thank you to night shift for already doing this. Let's make sure we're doing the same on day shift.

Thanks, everyone.
```

## If you get stuck

Sounds stiff? Paste in two emails you wrote yourself, with names removed, and say "Match how I write".

## More, when you need it

### Plan an in-service people stay awake for

Use material your unit has approved as the source.

```text
Plan a 15-minute in-service on [topic] for [number] nurses on [type of unit].
Use only the approved material below.
Give me: one opening question, three teaching points, one hands-on activity that needs no special equipment, and a half-page takeaway.
Add timings that total 15 minutes.
Mark anything the material doesn't cover as [ask the educator].

Material:
[paste it here]
```

### Help a new nurse you are precepting

Keep the new nurse's name and your notes on them out of it.

```text
I am precepting a new nurse on [type of unit]. Do not ask for their name.
The skill they are working on: [skill].
Write five open questions I can ask during a shift that make them think out loud, from easy to hard.
Then write two ways to give feedback on a mistake: one in the moment, one at the end of the shift.
Keep each to one or two spoken sentences.
```

### Update your resume

Take out your address and license number before you paste it. Add them back at the end.

```text
Help me fit my nursing resume to a job. I removed my address and license number.

1. List what the job asks for that my resume already shows, and where.
2. List what it asks for that I don't show. Ask me about each one. Do not invent experience.
3. Rewrite my last three jobs as short bullet points that start with what I did. Use only facts I gave you.

Job ad:
[paste it]

My resume:
[paste it]
```

### Practice an interview

Answer out loud. When a story involves a patient, tell what you did and leave out anything that could identify them.

```text
Interview me for a [role] nursing job on [type of unit].
Ask one question at a time and wait for my answer.
Mix in "tell me about a time" questions.
After each answer, tell me in two sentences what was strong and what was missing.
Stop after six questions and give me the one thing to practice.
Remind me if I mention anything that could identify a patient.
```

### Should I use it for an incident report?

No. Write those yourself, in your employer's system, in your own words. They hold patient and staff details, and they need to say what you saw.

## Sources

- Wolters Kluwer: nursing findings from Future Ready Healthcare 2026: https://www.wolterskluwer.com/en/expert-insights/preparing-for-whats-next-nursing-insights-on-future-ready-healthcare
- HHS: which details identify a person under HIPAA: https://www.hhs.gov/hipaa/for-professionals/privacy/special-topics/de-identification/index.html

This course was written with AI help, using Claude, which Anthropic makes. The facts come from official pages, named studies and the makers' help pages, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI, not patient care. Your training, your employer's policy and your state's rules come first.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from official pages, named studies and the makers' help pages, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI, not patient care. Your training, your employer's policy and your state's rules come first. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-nurses/emails-and-teaching/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

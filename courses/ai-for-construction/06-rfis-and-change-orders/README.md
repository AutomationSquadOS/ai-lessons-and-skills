# RFIs and change orders

**Lesson page:** [automationsquad.ai/learn/ai-for-construction/rfis-and-change-orders/](https://automationsquad.ai/learn/ai-for-construction/rfis-and-change-orders/)  
**Course:** [AI for construction](../README.md), lesson 6

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to ask one clear question, and get a yes in writing before the work starts.

**Have ready:** one open question on your job, and the drawing it's about.

## Make it easy to answer yes

An architect with 60 RFIs answers the clear ones first. Say what you see, say what you'd do and ask one question. For a change, say what changed, what it costs and how many days, and get a signature first.

## Steps

1. **Take a photo and note the sheet.** Sheet number, detail number, grid line.
2. **Send the request below.** It writes the RFI and points out what's missing.
3. **Check the references.** Open the sheet. Is that really detail 4?
4. **Say what waiting costs.** "We frame this wall on Thursday."
5. **Log it.** Use the [change log](https://automationsquad.ai/learn-files/ai-for-construction/change-log.csv). Date asked, date answered, cost, days.

## Prompt: An RFI with one question

Leave out the project name and the people.

```text
Write an RFI from my notes. One question only.

What I see on site: [facts and sizes I measured]
What the drawings say: [sheet, detail, exact words]
Why they don't fit together: [one line]
What I'd suggest: [my idea, or "none"]
When I need an answer, and what stops if I don't get it: [date, work]
Photos: [list]

Format: subject line, the question first, then the facts, then my suggestion, then the date.
Under 150 words. Neutral, no blame.

Rules:
- Use only my numbers and references
- Don't suggest a structural, electrical or fire safety fix. If my idea touches one, say an engineer has to approve it
- If I've asked two questions, split them into two RFIs
```

## How to tell it worked

- It can be answered in one sentence.
- Every sheet number is right.
- The date and what it holds up are in there.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. The site and the numbers are invented.

```text
Subject: RFI – Ceiling Height Conflict at Grid C4

Question: Can the ceiling height at grid C4 be lowered to accommodate the existing duct?

Facts: The duct at grid C4 hangs 7 ft 2 in above the floor. Sheet A2.1 indicates a ceiling height of 8'-0" AFF. The duct prevents installation of the ceiling at the specified height.

Photos: 2 attached. Duct viewed from the north and from below.

Proposed solution: Lower the ceiling in the affected bay only, subject to engineer approval if fire safety systems are affected.

Response required: January 15. Ceiling framing cannot proceed in the affected bay without a response.
```

## If you get stuck

They answer a different question? Put it first and make it a choice: A or B.

## More, when you need it

### Write a change order

Fill in the price yourself. Use your contract's form if it has one.

```text
Draft a change order description from my notes. I'll add the price.
What changed: [facts]. Who asked and when: [role, date]. Why: [reason]. Work added or removed: [list]. Days added: [number]
Write: a plain description, what's included, what isn't, the effect on the schedule, a line for price [LEAVE BLANK] and signatures.
Under 200 words. Say that work starts after it's signed. List anything in my notes that could start an argument later.
```

### The owner said "just do it"

Send a short note the same day, even to someone you like. Check your contract for how many days you have to give notice. AI doesn't know that number.

```text
Write a friendly text to an owner confirming a change they asked for out loud.
What they asked: [one line]. When: [date]. What it affects: [cost / days, or "I'll have numbers by Friday"]
Ask them to reply "yes" before we start. Under 50 words.
```

### Can AI read my contract?

It can help you find a clause in a tool your company approved. It can't tell you if you'll win an argument. For notice deadlines, liens and claims, call a construction lawyer early.

## Sources

- AGC and Sage, January 2026: how contractors use AI: https://www.agc.org/news/2026/01/08/contractors-have-dampened-expectations-2026-apart-data-centers-and-power-projects-amid-worries-about

This course was written with AI help, using Claude, which Anthropic makes. The facts come from OSHA, the Associated General Contractors of America and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't safety, engineering or legal advice. The drawings, the code and your engineer win.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from OSHA, the Associated General Contractors of America and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't safety, engineering or legal advice. The drawings, the code and your engineer win. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-construction/rfis-and-change-orders/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

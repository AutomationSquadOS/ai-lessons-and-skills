# Daily reports in three minutes

**Lesson page:** [automationsquad.ai/learn/ai-for-construction/daily-reports/](https://automationsquad.ai/learn/ai-for-construction/daily-reports/)  
**Course:** [AI for construction](../README.md), lesson 4

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to finish a report before you leave the site, with facts that will hold up later.

**Have ready:** a voice note, or the back of an envelope.

## Write it for the argument in two years

Nobody reads a daily report until something goes wrong. Then it's the best evidence you have. So: facts, times, counts. No opinions, no blame, nothing you didn't see or get told.

## Steps

1. **Walk the site with your phone.** Talk as you go. Take photos of what you mention.
2. **Send the request below with your notes.** Trades and counts, no names.
3. **Fill in what it asks about.** It lists what's missing instead of guessing.
4. **Read it once, slowly.** Your name is on it.
5. **File it the same day.** Use the [daily report sheet](https://automationsquad.ai/learn-files/ai-for-construction/daily-report.csv) if you don't have a form.

## Prompt: Voice note to daily report

Paste your notes, or talk. Leave out workers' names.

```text
Turn my notes into a construction daily report. Use only what I said.

Sections:
1. Date, weather, hours on site
2. Crew: each trade and how many people
3. Work done, by area
4. Deliveries, with counts
5. Delays: what, how long, what caused it, as a fact
6. Visitors and inspections, with results
7. Safety: anything seen, and what was done
8. Photos: list what I said I took

Rules:
- Facts only. No blame, no "should have", no guesses
- Keep my numbers exactly. If one is missing, write [ASK]
- Mark what I was told, not saw, as "reported by [trade]"
- Short lines

Notes:
[paste or speak]
```

## How to tell it worked

- A stranger could tell what happened that day.
- Every delay has a time and a cause.
- No [ASK] left when you file it.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened. It left out our complaint about the rental company.

```text
Date: Tuesday, January 12, [ASK]
Weather: cold, 28 in the morning
Start time: 7. End time: [ASK]

Crew
- Framers: 6
- Electricians: 2
- Plumbers: [ASK], arrived late

Deliveries
- Drywall: 60 sheets
- Damaged sheets: 4, reported by electrician

Delays
- Waiting for lift, about 1.5 hours
- Cause: dead lift battery

Inspections
- Rough electrical, level 1: passed

Safety
- Cut extension cord. Cord discarded.
```

## If you get stuck

It added things you didn't say? Tell it: "Delete every line I didn't say. Then show me what you deleted."

## More, when you need it

### Write the weekly owner update

Use five daily reports.

```text
Here are this week's daily reports with names removed. Write an update for the owner, under 200 words.
1. Is the finish date still [date]? One line. If I haven't said, ask me
2. What got done, in words a non-builder understands
3. What held us up and what we did about it
4. Next week
5. The one decision I need, and by when
Use only the reports. No good news I didn't give you.

[paste]
```

### Plan the next three weeks

A look-ahead you'll fix with your subs.

```text
Draft a three-week look-ahead from this list.
Work left: [list]. Trades and when they're free: [list]. Deliveries with dates: [list]. Inspections: [list]
Table by day: area, trade, work, what must be done first.
Mark days where two trades need the same space, and anything waiting on a delivery or inspection. Don't guess how long work takes. Ask me.
```

## Sources

- AGC and Sage, January 2026: office work is a common use of AI: https://www.agc.org/news/2026/01/08/contractors-have-dampened-expectations-2026-apart-data-centers-and-power-projects-amid-worries-about

This course was written with AI help, using Claude, which Anthropic makes. The facts come from OSHA, the Associated General Contractors of America and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't safety, engineering or legal advice. The drawings, the code and your engineer win.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from OSHA, the Associated General Contractors of America and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't safety, engineering or legal advice. The drawings, the code and your engineer win. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-construction/daily-reports/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

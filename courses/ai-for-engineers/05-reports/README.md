# Reports people act on

**Lesson page:** [automationsquad.ai/learn/ai-for-engineers/reports/](https://automationsquad.ai/learn/ai-for-engineers/reports/)  
**Course:** [AI for engineers](../README.md), lesson 5

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to put the answer in the first three lines and the proof below it.

**Have ready:** a report you've written that nobody answered.

## They read the first paragraph and the picture

Engineers tell the story in the order it happened. Managers want the end first. What did you find, how sure are you, and what do you need from me? Everything else goes underneath, for the people who check.

## Steps

1. **Say your finding out loud in one breath.** That's your first line.
2. **Send the request below.** With your notes, cleaned of client names.
3. **Check each number against your own work.** It rounds things. It drops "about".
4. **Log how you used AI.** The [AI use record](https://automationsquad.ai/learn-files/ai-for-engineers/ai-use-record.csv) takes a minute.

## Prompt: Bottom line first

Your findings, in a better order.

```text
Turn my notes into a one-page engineering memo for [who decides]. [paste notes]

Order:
1. The finding, in one sentence
2. What I need from you, by when
3. How sure we are, and what would change my mind
4. What happens if we wait
5. The evidence: three to five points with numbers and units
6. What we didn't check

Rules:
- Keep every number, unit, "about" and "at least" exactly as I wrote them
- Don't add a cause, a risk or a recommendation that isn't in my notes
- Facts I measured and things I think go in separate sentences
- No "it was found that". Say who found it

Then list what a skeptical reader would ask first.
```

## How to tell it worked

- Your manager could decide after three lines.
- Measured and assumed are kept apart.
- Every number matches your notes.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened.

```text
1. Finding: I measured increased vibration on pump 3 compared with last month.

2. What I need: approval for a 4 hour shutdown to inspect pump 3 before jan 20.

3. How sure: I suspect the bearing is the problem. I have not confirmed this.

4. If we wait: if pump 3 fails, we lose line 2.

5. Evidence
- 7.1 mm/s on tuesday
- About 4.5 in december
- Bearing housing at least 15 degrees F hotter than pump 2

6. Not checked: the bearing itself, and alignment.

A skeptic would ask first: were both vibration readings taken at the same location and under the same operating conditions?

Note: your december reading has no unit, so I left it that way.
```

## If you get stuck

Too soft? Look for "may potentially". Pick one doubt and put a number on it.

## More, when you need it

### Explain it to someone who isn't an engineer

A council, a customer or a jury.

```text
Explain this finding to people who aren't engineers. [paste, no names]
Under 150 words. One comparison from daily life, and say where the comparison breaks down.
Keep the size of the risk honest. Don't make it scarier or calmer than my words. Give the three questions they'll ask, and leave the answers blank for me.
```

### Answer a supplier's request to deviate

You decide first.

```text
Draft a reply to a supplier who wants to deviate from a requirement. What they asked: [general]. My decision: [yes, no or yes with conditions]. Why: [facts]
Short and exact. Name the requirement, the condition, how long it lasts, which parts, and what proof I need from them.
Don't add reasons or conditions of your own.
```

## Sources

- ASCE: a draft AI use record, appendix B (PDF): https://www.asce.org/-/media/asce-images-and-files/initiatives/documents/asce-ai-race.pdf

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the NSPE, ASCE and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI, not engineering. Your code, your standards, your client's contract and your licensing board win.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the NSPE, ASCE and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI, not engineering. Your code, your standards, your client's contract and your licensing board win. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-engineers/reports/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

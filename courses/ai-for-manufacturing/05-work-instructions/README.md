# Work instructions people use

**Lesson page:** [automationsquad.ai/learn/ai-for-manufacturing/work-instructions/](https://automationsquad.ai/learn/ai-for-manufacturing/work-instructions/)  
**Course:** [AI for manufacturing](../README.md), lesson 5

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to turn what your best operator knows into one page a new person can follow.

**Have ready:** your best operator and ten minutes at the machine.

## Don't write it. Talk it.

Nobody good at a job has time to type it up. So record them doing it. "Push it till it clicks, and if it doesn't click, there's a chip under it." That second half is the part no manual has.

- One job, one page.
- One action in each step.
- Say how you know it's right, and when to stop and get help.

## Steps

1. **Record the walk-through.** Use the voice recorder on a phone. Ask "what goes wrong here?" at each step.
2. **Turn it into text.** Most phones can do this. Take out customer names and part numbers.
3. **Send the request below.** It makes the page and lists what it couldn't tell.
4. **Fill in the [blank form](https://automationsquad.ai/learn-files/ai-for-manufacturing/work-instruction.md).** Add photos from your own floor.
5. **Hand it to someone new.** Watch them. Say nothing. Every pause is a missing step.

## Prompt: Turn this walk-through into one page

Leave it messy. The "ums" don't matter.

```text
This is a transcript of our operator showing how to do one job: [paste]

Who will read it: [for example, a new hire in their first week]. Language: [plain English, or also Spanish].

Write a one-page work instruction:
- What you need before you start
- Numbered steps, one action each, starting with a verb, 15 words at most
- After a step that can go wrong: "Right if:" and "Stop if:"
- The checks: what to measure, with what, how often
- Who to call

Rules:
- Use only what the operator said. Keep their numbers exactly
- If a setting, size, tool or safety step wasn't said, write [ASK THE OPERATOR]. Don't fill it in
- Don't write lockout steps or protective gear rules. Write [SEE OUR SAFETY PROCEDURE]
- No "ensure" or "utilize"

Then list the five questions I should ask the operator next.
```

## How to tell it worked

- It fits on one page.
- A new person did the job without asking.
- The operator signed it, with a date.

An example written by Automation Squad, not a real result:

```text
3. Seat the blank against the back stop.
   Right if: it clicks.
   Stop if: it rocks. There's a chip under it.

4. Close the clamp to [ASK THE OPERATOR].

6. Measure the slot on the first part, then every 20th.

Ask next:
1. How tight is the clamp?
2. What do you do with a part that fails?
3. You said "the good gauge". Which one is that?
```

## If you get stuck

It sounds like a manual? Say: "Use the operator's own words. A tired person reads this at 5 AM."

## More, when you need it

### Can AI translate it?

Yes, and have a person on your floor who speaks the language read it before it's used. Ask them to do the job from the page. One wrong word in a "stop if" line matters.

### What changes when the process changes?

The page does, the same day. Put a version and a date at the bottom, and take the old one off the wall. An old instruction is worse than none, because people trust it.

### Can it write our safety procedures?

Not from a transcript. Safety steps come from the machine maker, the law and whoever runs safety in your shop. The [maintenance lesson](https://automationsquad.ai/learn/ai-for-manufacturing/maintenance/) says why lockout steps are off limits.

### How do we keep all of this in one place?

A shared folder with one file for each job is plenty. Put a QR code to the file at the machine. If you'd like people to ask questions of your own pages, try [NotebookLM](https://automationsquad.ai/learn/gemini/notebooklm/).

## Sources

- OSHA: control of hazardous energy, 1910.147: https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.147

This course was written with AI help, using Claude, which Anthropic makes. The facts come from OSHA, the Bureau of Labor Statistics, ASQ, NIST, the federal rules and the other sources listed at the end of each lesson. The prompts and examples are ours, the shops and parts in them are invented, and the prompts have not been run. It isn't legal, export or safety advice.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from OSHA, the Bureau of Labor Statistics, ASQ, NIST, the federal rules and the other sources listed at the end of each lesson. The prompts and examples are ours, the shops and parts in them are invented, and the prompts have not been run. It isn't legal, export or safety advice. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-manufacturing/work-instructions/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

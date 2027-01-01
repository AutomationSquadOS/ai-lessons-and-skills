# What to keep out of AI

**Lesson page:** [automationsquad.ai/learn/ai-for-engineers/what-to-keep-out/](https://automationsquad.ai/learn/ai-for-engineers/what-to-keep-out/)  
**Course:** [AI for engineers](../README.md), lesson 2

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to spot the drawing that must never leave the building.

**Have ready:** your company's data policy, and any contract with the word "controlled" in it.

## Some files are against the law to share

Defense and dual-use technical data fall under US export rules. Sending a controlled drawing to a server abroad, or letting the wrong person see it, can break them. Your company's trade secrets and your client's files have rules as well. When in doubt, describe the problem, not the part.

## Steps

1. **Use the picker.** It's [on this page](https://automationsquad.ai/learn/ai-for-engineers/what-to-keep-out/#tool).
2. **Look for markings.** ITAR, EAR, CUI, proprietary, "do not distribute".
3. **Swap the real part for a plain one.** "A 40 mm shaft with a shoulder" gets you the same help.
4. **Ask your export or security office.** Before, not after.

## Prompt: Strip my question down

Do the stripping yourself. Then let AI check the general version.

```text
Here's a general engineering question. I've taken out the product, the client and the real dimensions.

[your general question]

Before you answer:
1. Tell me if anything in it still points to a certain product, company, site or defense use, so I can remove it
2. Tell me which missing facts change the answer most. Ask for them as ranges or ratios, not real values

Then answer in general terms: the methods that fit, when each one breaks down, and which standard or handbook to look in. No design values.
```

## How to tell it worked

- A competitor would learn nothing from it.
- No marked file went anywhere.
- You still got a useful answer.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened. We left a clue about the customer in the question. It found it.

```text
Still points to someone: "city water plant job". Say "industrial installation" instead.

Tell me these as ranges or ratios:
- How the shaking speed compares with the bracket's own natural frequency: much lower, close, or much higher
- Bend radius against sheet thickness
- Where the crack starts: inside the bend, outside, an edge or a hole
- Dry, wet or corrosive

Look first at: vibration wearing out the bend, made worse by how it was formed. A steady motor speed doesn't mean a steady load.

Methods, and where each breaks down:
- Looking at the crack surface: fails if the surface is worn or badly corroded
- Static stress: misses the effect of vibration
- Natural frequency check: doesn't give you the real stress
```

## If you get stuck

Can't tell if a file is controlled? Treat it as controlled until someone with that job says it isn't.

## More, when you need it

### Our company has its own AI tool. Is anything okay there?

Not by default. A tool cleared for everyday documents may not be cleared for controlled data or a client's files. Ask what it's approved for, by type of data.

### What about photos from site?

Look at the whole picture. Name plates, screens, faces, other people's equipment and location data tell more than the crack you were showing. Crop first.

## Sources

- NSPE ethics case 24-2: client consent and AI tools: https://www.nspe.org/career-growth/ethics/board-ethical-review-cases/use-artificial-intelligence-engineering-practice
- BIS: what counts as an export (EAR part 734): https://bis.gov/title-15/subtitle-b/chapter-vii/subchapter-c/part-734

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the NSPE, ASCE and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI, not engineering. Your code, your standards, your client's contract and your licensing board win.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the NSPE, ASCE and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI, not engineering. Your code, your standards, your client's contract and your licensing board win. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-engineers/what-to-keep-out/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

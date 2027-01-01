# Check every reference

**Lesson page:** [automationsquad.ai/learn/ai-for-researchers/check-references/](https://automationsquad.ai/learn/ai-for-researchers/check-references/)  
**Course:** [AI for scientists and researchers](../README.md), lesson 3

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to catch a paper that doesn't exist before a reviewer does.

**Have ready:** the reference list from one draft.

## Real authors, real journal, no such paper

That's how a made-up reference looks. A 2026 study of 2.5 million papers estimated about 147,000 references in 2025 to work that doesn't exist. So open each one. A title that looks right proves nothing.

## Steps

1. **Paste your list into the tool.** It's [on this page](https://automationsquad.ai/learn/ai-for-researchers/check-references/#tool). One reference on each line.
2. **Open every link.** Does the DOI go to that title and those authors?
3. **Find the sentence you're citing.** Does the paper really say that? This is where most real references fail.
4. **Look for a retraction.** Check the publisher's page, or search the Retraction Watch database.

## Prompt: Does this paper support my sentence?

Attach the published paper. It checks one claim at a time.

```text
I'm citing the attached paper for this sentence:
"[your sentence]"

1. Quote the exact lines in the paper that support it, with the page. If there are none, say "no support found".
2. Does my sentence go further than the paper? Compare who or what was studied, the size of the effect, and cause against link.
3. Did this paper find it, or is it citing someone else? If it's citing, give that reference as printed.
4. Rewrite my sentence so it says exactly what the paper shows.

Use only the attached paper.
```

## How to tell it worked

- You opened every link yourself.
- Each cited paper has a line you can point to.
- You cite the paper that found it, not one that mentioned it.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened. We pasted a short invented paper that doesn't back up our sentence.

```text
Our sentence: "A daily walk makes office workers more productive."

1. No support found.
Closest lines: alertness was 0.6 points higher on a 10-point scale (page 2). "Typing speed did not change." (page 2)

2. Does it go too far? Yes.
- Who: 48 workers at one company, not office workers in general
- What: how alert they felt, not how much they got done
- Cause: the paper can't say if it was the walk or the break

3. The alertness result is the paper's own. The line on sleep cites Hart and Bello, 2019.

4. What the paper shows:
Among 48 office workers at one company, self-rated afternoon alertness was 0.6 points higher on a 10-point scale in weeks with a 10-minute walk after lunch, while typing speed stayed the same.
```

## If you get stuck

Can't find one? Search the exact title in quotes, then the first author's own page. Still nothing? Take it out.

## More, when you need it

### Why does AI invent references?

It writes what a reference usually looks like. A name that's common in the field, a likely journal, a likely year. Nothing checks if the paper is there. Tools that search do better, but they can still pair a real link with the wrong claim.

### My co-author added them. Am I responsible?

All authors answer for the paper. NIH says that presenting made-up references as real may count as fabrication. Agree on who checks what, and keep a note of it.

## Sources

- arXiv, May 2026: LLM hallucinations in the wild: https://arxiv.org/abs/2605.07723
- NIH, May 2026: reminders on integrity and AI: https://grants.nih.gov/news-events/nih-extramural-nexus-news/2026/05/helpful-reminders-to-ensure-integrity-of-nih-supported-research-when-using-artificial-intelligence

This course was written with AI help, using Claude, which Anthropic makes. The facts come from NIH, the ICMJE, a study on arXiv and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. Your journal, funder, ethics board and supervisor win.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from NIH, the ICMJE, a study on arXiv and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. Your journal, funder, ethics board and supervisor win. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-researchers/check-references/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

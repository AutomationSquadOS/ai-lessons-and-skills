# Read a study or policy faster

**Lesson page:** [automationsquad.ai/learn/ai-for-nurses/read-research/](https://automationsquad.ai/learn/ai-for-nurses/read-research/)  
**Course:** [AI for nurses](../README.md), lesson 5

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to get the main points of a long document and find each one on the page.

**Have ready:** one document you are allowed to upload: a published study, a public guideline or your own class notes.

## Upload the document. Don't ask from memory.

Ask an AI about "a study on falls" and it may invent one. Give it the actual file and it can point to the page. That is the whole trick.

[Gemini Notebook](https://automationsquad.ai/learn/gemini/notebooklm/), which used to be called NotebookLM, is built for this. ChatGPT and Claude take files too.

## Steps

1. **Find a real one.** Search [PubMed](https://pubmed.ncbi.nlm.nih.gov) or your hospital library. Get the full text, not just the summary at the top.
2. **Check you may upload it.** Published and public is usually fine for your own reading. Ask before you upload an internal policy or anything your library licenses.
3. **Add the file and paste the request.** It asks for a page or section with every point.
4. **Look up three answers.** Open the pages it named. Does the sentence there say the same thing?
5. **Read the limits yourself.** Who was in the study, how many, and who paid for it. A summary often skips these.

## Prompt: Question a study

Attach the file first. This only works from the real document.

```text
Use only the attached document. If the answer isn't in it, say "not in the document".
Give the page or section for every point.

1. What question did they ask, and what did they find? Two sentences, plain English.
2. Who was studied? How many people, where, and who was left out?
3. What kind of study is it, and what can that kind not prove?
4. What are the actual numbers behind the main result?
5. What limits do the authors name? Who paid for it?
6. What would a nurse on a [type of unit] want to ask before trusting this?

Do not tell me to change my practice.
```

## How to tell it worked

- Every point has a page or section.
- Three of them matched when you looked.
- You can say who was left out of the study.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened. The study was invented for practice, and pasted in instead of attached.

```text
What they found: the unit using the card had fewer call light uses and fewer falls. (Methods and Results)

The numbers (Results)
- Call light uses a day: 9.1 with the card, 12.4 without
- Falls: 2 of 120 with the card, 4 of 120 without
- Whether that could be chance: not in the document

Limits
- Only one hospital
- The unit with the card had one more nurse on nights
- The company that sells the card paid for the study

A nurse might ask:
- Could the additional night nurse explain the better outcomes?
- Did fewer call light uses mean patients' needs were being met?
```

## If you get stuck

No page numbers? Ask it to quote the first eight words of the sentence it used, then search the file for them.

## More, when you need it

### It gave me a reference I can't find

Then treat it as made up. Search the exact title in PubMed. If it isn't there, don't use it, even if the authors and journal look right.

### Compare two versions of a public guideline

Useful when an update lands and you want to know what moved.

```text
I attached two versions of the same public guideline. The older one is [file name].
Make a table of what changed: topic, old wording, new wording, page in each.
Put changes to numbers and times first.
Then list anything removed.
If you are not sure something changed, say so.
```

### Present it at journal club

Read the paper before you use this. The questions will come to you, not the AI.

```text
From the attached study, write a five-minute journal club outline for nurses.
Include: why it matters to us, how it was done, the main numbers, two limits, and three discussion questions without obvious answers.
Give the page for every fact. Use only the attached document.
```

### Can I use it for a policy at work?

For a draft, with your team, on a tool your employer allows. Policies go through your own review, and the person who signs it has to have read the sources.

## Sources

- PubMed, from the National Library of Medicine: https://pubmed.ncbi.nlm.nih.gov/
- NCSBN Leader to Leader, Spring 2024: language models in nursing (PDF): https://www.ncsbn.org/public-files/LTL_Spring2024.pdf
- Google: chat and citations in Gemini Notebook: https://support.google.com/gemininotebook/answer/16179559?hl=en

This course was written with AI help, using Claude, which Anthropic makes. The facts come from official pages, named studies and the makers' help pages, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI, not patient care. Your training, your employer's policy and your state's rules come first.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from official pages, named studies and the makers' help pages, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI, not patient care. Your training, your employer's policy and your state's rules come first. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-nurses/read-research/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

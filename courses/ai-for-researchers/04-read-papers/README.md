# Read more papers, better

**Lesson page:** [automationsquad.ai/learn/ai-for-researchers/read-papers/](https://automationsquad.ai/learn/ai-for-researchers/read-papers/)  
**Course:** [AI for scientists and researchers](../README.md), lesson 4

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to decide in two minutes if a paper deserves an hour.

**Have ready:** five published papers and one question you want answered.

## Bring a question, not a pile

"Summarize this" gives you the abstract again. "Does this tell me if the effect lasts past 12 weeks?" gives you an answer, or an honest no. Summaries also smooth over the doubt, and the doubt is often what you need.

## Steps

1. **Write your question first.** One line. Say what an answer would look like.
2. **Triage with the request below.** One paper at a time gives fewer mix-ups.
3. **Read the winners yourself.** Methods and figures first.
4. **Keep a table.** Paper, question, answer, page. Fill in the page from your own reading.

## Prompt: Is this paper worth my hour?

Attach one published paper.

```text
My question: [one line]

Read the attached paper with only that question in mind.

1. Does it answer my question? Yes, partly or no, then one line why.
2. The number that matters most to me, with its uncertainty, and the page.
3. What was studied: how many, which kind, how long, compared with what.
4. The three weakest points in the methods for MY question. Quote the text that shows each one.
5. Which two sections or figures I should read myself.

Write "not stated" when it isn't there. Don't soften the weak points, and don't add facts from outside the paper.
```

## How to tell it worked

- You dropped at least one paper with a clear reason.
- The number matches the table in the paper.
- You read the methods of anything you'll cite.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened. We invented a two-page paper with weak spots, and pasted it in instead of attaching it.

```text
Does it answer your question? Partly. Shaded lettuce was shorter after 21 days, but the methods do not establish that shade caused slower growth.

The number that matters: shaded plants were 3.1 cm shorter. 95% interval: 0.4 to 5.8 cm shorter. (Page 2, Results)

Weakest points
1. "The shaded plants were in the north greenhouse and the others in the south greenhouse." It can't separate the effect of shade from the greenhouse.
2. "Two shaded plants died and were left out." The reported difference does not represent all the plants.
3. Starting heights are not stated, so final height does not establish growth rate.

Read yourself: Page 1, Methods. Page 2, Results.
```

## If you get stuck

It read the wrong table? Give it the table number and ask it to copy the row out before it explains.

## More, when you need it

### Compare several studies in one table

Then check two cells in each row by hand.

```text
Make a table from the attached published papers. One row each.
Columns: first author and year, what was studied and how many, comparison, how the outcome was measured, main result with uncertainty, funding, and the page for each number.
Write "not stated" for gaps. Below the table, list where the studies disagree, and one difference in method that could explain it. Don't average the results.
```

### Explain a method I've never used

Good before you email an expert.

```text
Explain [method] to a researcher in [my field] who's never used it.
What it measures, what it can't tell you, what the raw output looks like, the two mistakes that make results look better than they are, and three questions to ask someone who runs it.
Under 250 words. If labs do it in different ways, say so.
```

## Sources

- ICMJE: people are responsible for AI-assisted content: https://www.icmje.org/recommendations/browse/artificial-intelligence/

This course was written with AI help, using Claude, which Anthropic makes. The facts come from NIH, the ICMJE, a study on arXiv and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. Your journal, funder, ethics board and supervisor win.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from NIH, the ICMJE, a study on arXiv and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. Your journal, funder, ethics board and supervisor win. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-researchers/read-papers/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

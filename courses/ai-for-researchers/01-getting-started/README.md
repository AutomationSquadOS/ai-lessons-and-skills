# Get started with AI in research

**Lesson page:** [automationsquad.ai/learn/ai-for-researchers/getting-started/](https://automationsquad.ai/learn/ai-for-researchers/getting-started/)  
**Course:** [AI for scientists and researchers](../README.md), lesson 1

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to find out how much to trust it, using a paper you know by heart.

**Have ready:** a published paper you know well. Your own is perfect.

## Test it where you're the expert

Give it a published paper you know inside out, and ask hard questions. You'll see in ten minutes where it's sharp and where it bluffs. That's worth more than any review of the tool.

| Good job for AI | Keep it with you |
| --- | --- |
| Explain a method outside your field | Decide if it fits your question |
| Find words for a search | Decide which papers count |
| Draft analysis code | Check it, and choose the test |
| Tidy a paragraph | The claim in it |

## Steps

1. **Pick one app.** [ChatGPT](https://chatgpt.com), [Claude](https://claude.ai) or [Gemini](https://gemini.google.com). Your university may have its own.
2. **Upload a published paper you know.** Published, not under review. Check that its license lets you.
3. **Send the request below.** Mark each answer right, wrong or vague.
4. **Write down where it failed.** Figures? Statistics? What the authors didn't say? Watch that spot from now on.

## Prompt: Test it on a paper you know

Attach a published paper.

```text
Read the attached paper. Answer only from the paper. For every answer, quote the sentence you used and give the page.

1. What exactly was measured, in what, and how many times?
2. What's the main result, with the number and its uncertainty?
3. What did the authors NOT test that a reader might assume they did?
4. Which claim in the discussion goes further than the results?
5. What's in the figures that isn't in the text?

If the paper doesn't say, write "not stated". Don't fill gaps from what you know about the field.
```

## How to tell it worked

- You found at least one wrong or vague answer.
- Every quote is really in the paper.
- You know which kind of question to double check.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened. We pasted a short invented paper and didn't attach a real one.

```text
1. Measured: fresh leaf weight, once per basil plant, on day 28. It started with 48 plants. Six were left out, so 42.
"Fresh leaf weight was measured once per plant, on day 28." (Page 1)

2. Main result: 3.3 g more under red-blue light, 95% CI 0.4 to 6.2 g. (Page 2)

3. Not tested: how fast it grew, taste, other kinds of basil, other leafy greens.

4. Goes too far: "Red-blue light makes basil grow faster and taste better, and growers of leafy greens should switch to it." (Page 3)

5. Only in the figure: a third bar, "sunlight, n = 5". The text never mentions that group.

It added that it could only read the figure's description, not see the figure.
```

## If you get stuck

All five were right? Ask about a supplementary table or a figure with small labels.

## More, when you need it

### Can it find papers for me?

Tools that search the web can, and [deep research](https://automationsquad.ai/learn/chatgpt/deep-research/) gives links. A plain chat with no search may make papers up. Either way it isn't a systematic review. For that, use your databases and a librarian.

### Which subjects is this course for?

Any field that publishes: lab science, medicine, engineering or social science. For studies with people, your ethics board's rules come first.

## Sources

- ICMJE: use of AI in publishing: https://www.icmje.org/recommendations/browse/artificial-intelligence/

This course was written with AI help, using Claude, which Anthropic makes. The facts come from NIH, the ICMJE, a study on arXiv and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. Your journal, funder, ethics board and supervisor win.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from NIH, the ICMJE, a study on arXiv and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. Your journal, funder, ethics board and supervisor win. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-researchers/getting-started/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

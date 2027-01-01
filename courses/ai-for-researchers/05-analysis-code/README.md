# Analysis code you can trust

**Lesson page:** [automationsquad.ai/learn/ai-for-researchers/analysis-code/](https://automationsquad.ai/learn/ai-for-researchers/analysis-code/)  
**Course:** [AI for scientists and researchers](../README.md), lesson 5

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to get working code, then prove that it's right before it touches real data.

**Have ready:** a fake data set from lesson 2, and your analysis plan.

## Plant the answer, then see if it finds it

Code that runs isn't code that's right. Make fake data with a difference you chose, such as 10%. Run the code. Did it find 10%? Then set the difference to zero. Does it stay quiet? Now try real data.

## Steps

1. **Write your plan first.** The test, the outcome, what you'll exclude and why. Before you look at results.
2. **Send the request below.** With your plan and the column names. No real rows.
3. **Run it on planted data.** Once with a known difference, once with none.
4. **Read it line by line.** Look hardest at joins, filters and dropped rows. Print the row count after each step.

## Prompt: Write my analysis, with checks

Your plan leads. AI writes the code.

```text
Write [Python / R] code for this analysis plan. Don't change the plan. If you think a step is wrong, say so first and wait.

Question: [one line]
Columns: [names, types, units]
What counts as one independent sample: [such as the animal, not the cell]
Test: [your choice and why]
Exclusions, decided in advance: [list]

The code must:
- Print the row count after every filter or join
- Stop with a clear message if a value is impossible
- Report the effect size and its interval, not only a p-value
- Set a seed and list package versions

Then write a test that makes data with a known effect and checks that the code finds it. Explain any default setting that could change the result.
```

## How to tell it worked

- It found the difference you planted, and nothing when there was nothing.
- You can explain every line.
- Row counts match your notes.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened. We planted a mistake in the plan. It stopped and said so, and wrote no code until we agreed.

```text
There are two problems with the analysis plan that should be resolved before I write the Python code.

1. The independent sample is the plant, not the leaf.
The three leaves on each plant share the same treatment and growing conditions. Treating them as independent can artificially narrow confidence intervals and increase the risk of false-positive results. I recommend averaging the three leaves for each plant, then testing those averages.

2. The broken-stem exclusion can't be done with the listed columns.
The code would need a broken_stem column or a list of excluded plant IDs.

I have not changed your analysis plan or written the code.

Do you approve these corrections?
```

## If you get stuck

It treats repeats as separate samples? That makes weak results look strong. Tell it again what one independent sample is.

## More, when you need it

### Should AI choose my statistical test?

Let it explain the choices and what each one assumes. Then you choose, with a statistician for anything that matters. Never ask it which test makes the result significant.

### Understand code someone left behind

Every lab has some.

```text
Explain this analysis script to someone who's taking it over. [paste code, with no data, passwords or file paths that name people]
Go block by block: what goes in, what comes out, what gets dropped or changed on the way.
Then list anything that would silently change results: fixed numbers, order of steps, missing values, rounding. Don't rewrite it yet.
```

## Sources

- NIH, May 2026: data made with AI must be shown as such: https://grants.nih.gov/news-events/nih-extramural-nexus-news/2026/05/helpful-reminders-to-ensure-integrity-of-nih-supported-research-when-using-artificial-intelligence

This course was written with AI help, using Claude, which Anthropic makes. The facts come from NIH, the ICMJE, a study on arXiv and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. Your journal, funder, ethics board and supervisor win.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from NIH, the ICMJE, a study on arXiv and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. Your journal, funder, ethics board and supervisor win. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-researchers/analysis-code/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

# What to keep out of AI

**Lesson page:** [automationsquad.ai/learn/ai-for-researchers/what-to-keep-out/](https://automationsquad.ai/learn/ai-for-researchers/what-to-keep-out/)  
**Course:** [AI for scientists and researchers](../README.md), lesson 2

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to tell which files can go in a chat and which could end a project.

**Have ready:** your data plan, or your ethics approval.

## If you were trusted with it, keep it out

A paper you're reviewing. A grant in study section. What a patient told you. Somebody handed you those in confidence. NIH bars its reviewers from using generative AI for critiques, and the ICMJE tells reviewers not to upload papers where privacy can't be assured.

## Steps

1. **Use the picker.** It's [on this page](https://automationsquad.ai/learn/ai-for-researchers/what-to-keep-out/#tool).
2. **Read your consent form.** Did people agree to their data going to an outside company?
3. **Think about patents.** Ask your tech transfer office before you describe an unfiled invention anywhere.
4. **Make a fake data set.** Same columns, invented values. You can still get the code you need.

## Prompt: Make a fake version of my data

Describe the columns. Don't paste any rows.

```text
Write a [Python / R] script that makes a fake data set with the same shape as mine. Don't ask for my real data.

Columns: [name, type, units, rough range]
Rows: [number]. Groups: [such as control and treated]
Structure: [such as three repeats per animal, or visits per person]

Build in:
- A real difference between groups in [column], of a size I can set at the top
- 5% missing values in [column]
- One impossible value and one duplicate

Set the random seed. Print a summary, and list the problems you planted, so I can check that my analysis finds them.
```

## How to tell it worked

- Nothing you were trusted with left your approved systems.
- Your code works on fake data first.
- You asked before you uploaded.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened. It wrote a full script too. We didn't run that script, so test it before you rely on it.

```text
At the top of the script
SEED = 42
HEIGHT_EFFECT_CM = 5.0
MISSING_RATE = 0.05
N_PLANTS = 20
N_WEEKS = 4

Problems it says it planted
- Four missing leaf_count values
- One plant height of -10 cm
- One repeated row, plant P001, week 1
- P001, week 2 is missing, because the repeated row took its place to keep 80 rows

The group difference you see may not be exactly 5 cm, because of random variation.
```

## If you get stuck

Taken the names off? Rare diagnoses, small towns and exact dates can still point to one person. Ask your data office.

## More, when you need it

### What does NIH say about grants?

AI may help with limited parts of an application. If AI developed it, or whole sections of it, NIH won't treat it as original work. Since September 2025 a principal investigator can also send no more than six applications a year. Read the notice, because other funders have their own rules.

### Is a university AI account safe for data?

Safer, not automatically allowed. Ask which kinds of data it's approved for. "Approved for teaching" doesn't mean approved for health records.

## Sources

- NIH, May 2026: reminders on integrity and AI: https://grants.nih.gov/news-events/nih-extramural-nexus-news/2026/05/helpful-reminders-to-ensure-integrity-of-nih-supported-research-when-using-artificial-intelligence
- NIH notice NOT-OD-25-132: AI and application limits: https://www.grants.nih.gov/grants/guide/notice-files/NOT-OD-25-132.html

This course was written with AI help, using Claude, which Anthropic makes. The facts come from NIH, the ICMJE, a study on arXiv and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. Your journal, funder, ethics board and supervisor win.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from NIH, the ICMJE, a study on arXiv and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. Your journal, funder, ethics board and supervisor win. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-researchers/what-to-keep-out/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

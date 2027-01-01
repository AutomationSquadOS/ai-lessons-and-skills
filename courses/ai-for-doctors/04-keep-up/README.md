# Keep up with papers

**Lesson page:** [automationsquad.ai/learn/ai-for-doctors/keep-up/](https://automationsquad.ai/learn/ai-for-doctors/keep-up/)  
**Course:** [AI for doctors](../README.md), lesson 4

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to find out if a study applies to your patients in ten minutes.

**Have ready:** one published paper that made the news.

## Whose patients were in it?

A headline says "cuts risk in half". Half of what? In whom? Compared with what? AI can pull those answers out of a paper fast. It can also misread a table, so check the numbers that would change what you do.

## Steps

1. **Get the paper, not the press release.** Published papers only.
2. **Send the request below.** Ask for quotes and pages.
3. **Open the main results table.** Match the numbers yourself.
4. **Look for a guideline.** One study rarely changes care. What does your specialty group say?

## Prompt: Does this study apply to my patients?

Attach the published paper.

```text
Read the attached paper for a doctor who sees [type of patients, in general terms]. Use only the paper. Quote the line and page for each answer.

1. Who was in it, and who was kept out? How are they different from the people I see?
2. Compared with what?
3. The main result in plain numbers: out of 100 people, how many with and how many without. If the paper doesn't give what's needed, say so
4. Harms, in the same form
5. Was the main outcome something patients feel, or a lab value?
6. Who paid for it, and what limits do the authors admit?

Don't tell me whether to change practice. End with the two numbers I should check in the tables myself.
```

## How to tell it worked

- You can state the effect out of 100 people.
- You checked it in the table.
- You know who was left out of the study.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened. The paper was invented for practice, and pasted in instead of attached.

```text
Who was in it: 200 adults aged 20 to 45, with back pain for 3 to 6 months. (Page 1, line 1)
Your patients may be older, have had pain for much longer, or have had back surgery.

Compared with: a waiting list, not another treatment. (Page 1, line 3)

Pain "much better" at 12 weeks (page 2, line 1)
- Walking group: 46 out of 100
- Waiting list: 31 out of 100

New ankle or knee problem (page 2, line 2)
- Walking group: 8 out of 100
- Waiting list: unknown. They weren't asked. Don't read that as zero.

Who paid: a shoe company. (Page 2, line 3)

Check yourself: 46 and 31.
```

## If you get stuck

It gives only relative risk? Ask: "Show the event counts in each group and the page they're on."

## More, when you need it

### Can I ask it for the latest evidence?

Ask for links, not answers. A chatbot may be out of date or make a paper up. [Deep research](https://automationsquad.ai/learn/chatgpt/deep-research/) searches the web and links what it used. Then go through the sources you already trust. Our [reference checker](https://automationsquad.ai/learn/ai-for-researchers/check-references/) helps with a long list.

### Run a journal club in 20 minutes

Works for a small group.

```text
Plan a 20-minute journal club on the attached published paper for [group].
Five questions, one for each part: question, methods, result, harms, would we change anything. For each, who should answer and the page to look at.
Add one trap: a claim in the abstract that sounds stronger than the results. Quote both. Don't give the answers. Put them on a separate page.
```

## Sources

- AMA: doctors' top use of AI is reading research: https://www.ama-assn.org/press-center/ama-press-releases/ama-ai-usage-among-doctors-doubles-confidence-technology-grows

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the AMA, HHS, AHRQ, OpenAI and the sources listed at the end of each lesson. No doctor reviewed it. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI, not medicine. Nothing here is advice about diagnosis or treatment. Your clinic's policy, your state's law and your own judgment win.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the AMA, HHS, AHRQ, OpenAI and the sources listed at the end of each lesson. No doctor reviewed it. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI, not medicine. Nothing here is advice about diagnosis or treatment. Your clinic's policy, your state's law and your own judgment win. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-doctors/keep-up/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

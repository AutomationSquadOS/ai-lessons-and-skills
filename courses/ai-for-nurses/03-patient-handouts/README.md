# Write a patient handout people can read

**Lesson page:** [automationsquad.ai/learn/ai-for-nurses/patient-handouts/](https://automationsquad.ai/learn/ai-for-nurses/patient-handouts/)  
**Course:** [AI for nurses](../README.md), lesson 3

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to turn dense text into a one-page handout at about a 6th grade level.

**Have ready:** teaching material your unit already approves, with nothing about a patient in it.

## Give it the facts. Ask for plain words.

AI is good at rewording and bad at knowing what your unit teaches. So start from approved text and let it change the words, not the facts.

The federal health agency AHRQ suggests writing at a 4th to 6th grade level. It says the average US adult reads at about an 8th or 9th grade level.

## Steps

1. **Start with approved text.** Your hospital's sheet or a public page works. [MedlinePlus](https://medlineplus.gov) and the [CDC](https://www.cdc.gov) are free.
2. **Paste it with the request below.** The request tells it to add nothing and to flag what is unclear.
3. **Compare it with the original.** Go line by line. Look for a changed number, a missing warning, or a new fact.
4. **Check the reading level.** Paste the result into [the checker](https://automationsquad.ai/learn/ai-for-nurses/patient-handouts/#tool). It marks the sentences to shorten.
5. **Get it approved.** Follow your unit's process for patient materials before anyone receives it.
6. **Use teach-back.** Ask the patient to explain it in their own words. AHRQ says "Do you understand?" isn't teach-back.

## Prompt: Turn approved text into a handout

Paste general teaching text only. Fill in patient details by hand, on the printed page.

```text
Rewrite the text below as a one-page patient handout.

Rules:
- 4th to 6th grade reading level. Short sentences. Everyday words.
- Start with the one thing to do.
- Use a few short headings and bullet points.
- Do not add, remove or change any fact, number or warning.
- If something is unclear or seems to be missing, list it under "Ask the nurse who approves this". Do not guess.
- Leave a blank line for "Call this number if you have questions".

At the end, show me a table: each fact in your version, and the sentence it came from.

Approved text:
[paste it here]
```

## How to tell it worked

- Every number and warning matches the original.
- The checker shows grade 6 or lower.
- A colleague outside nursing can tell you what to do after one read.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened. The approved text was made up too, so don't hand this to a patient.

```text
Caring for Your Skin After a Minor Procedure

Keep the treated area dry for the first 24 hours.

After 24 hours:
- Gently wash the area 2 times a day with mild soap and water
- Pat the area dry
- Put on a thin layer of petroleum jelly
- Cover the area with a clean bandage

Ask the nurse who approves this:
- What phone number should patients call?
- What if there's a problem when the clinic is closed?
- When should patients come back to have their stitches out?
- How many days should they keep washing and covering it?

Its table then matched each fact to the sentence it came from.
```

## If you get stuck

Still too hard to read? Ask: "Split every sentence over 12 words. Swap each medical word for an everyday one, and keep the medical word in brackets once."

## More, when you need it

### Can AI translate it for me?

Not by itself. Under federal rules for health programs that take federal funding, a qualified human translator must review machine translation when the text is critical, when accuracy is essential, or when it holds complex or technical language. Discharge instructions are a clear example to send to your language services team.

A 2025 study in JAMA Network Open shows why. Translators blind to the source scored sections of 34 discharge instructions. The AI was Microsoft's Azure system.

| Language | Sections with an error that could affect care: AI | Professional translator |
| --- | --- | --- |
| Spanish | 7% | 7% |
| Vietnamese | 41% | 14% |
| Simplified Chinese | 52% | 20% |
| Somali | 92% | 13% |

### Can AI write discharge instructions?

Leave real ones to your approved process. In a 2026 study in Nursing Open, experts flagged 12 of 75 ratings of GPT-4's discharge text for a serious safety problem, such as a wrong dose or a missing warning. They flagged none of the nurses' texts. Patients also found the nurses' version easier to understand, 89.6% against 68.4%.

It was a small test in China with five made-up scenarios and an older model. Newer ones may do better. The reason to check hasn't changed.

### How do I plan teach-back?

Teach one chunk, check it, then move on. AHRQ stresses that it isn't a test of the patient. It checks how well you explained it.

```text
Here is a general patient handout. It is not about a real patient.

Break it into three chunks I can teach one at a time.
For each chunk, write one teach-back question that starts by taking the blame off the patient, such as "I want to be sure I explained this well".
No yes-or-no questions.

Handout:
[paste it here]
```

### What makes a page easy to read?

AHRQ's advice, in short:

- Line text up on the left
- Leave white space
- Skip long runs of capitals and italics
- Test it with real patients before you print a stack

## Sources

- AHRQ: easy-to-understand materials (Tool 11): https://www.ahrq.gov/health-literacy/improve/precautions/tool11.html
- AHRQ: the teach-back method (Tool 5): https://www.ahrq.gov/health-literacy/improve/precautions/tool5.html
- Federal rule on machine translation, 45 CFR 92.201: https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-A/part-92/subpart-C/section-92.201
- JAMA Network Open: AI and professional translation of discharge instructions: https://pubmed.ncbi.nlm.nih.gov/40960827/
- Nursing Open: GPT-4 and nurses' discharge education compared: https://pmc.ncbi.nlm.nih.gov/articles/PMC13519281/
- CDC: about handwashing: https://www.cdc.gov/clean-hands/about/index.html

This course was written with AI help, using Claude, which Anthropic makes. The facts come from official pages, named studies and the makers' help pages, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI, not patient care. Your training, your employer's policy and your state's rules come first.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from official pages, named studies and the makers' help pages, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI, not patient care. Your training, your employer's policy and your state's rules come first. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-nurses/patient-handouts/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

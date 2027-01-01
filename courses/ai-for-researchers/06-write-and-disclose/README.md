# Write clearly and say you used AI

**Lesson page:** [automationsquad.ai/learn/ai-for-researchers/write-and-disclose/](https://automationsquad.ai/learn/ai-for-researchers/write-and-disclose/)  
**Course:** [AI for scientists and researchers](../README.md), lesson 6

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to tighten your own writing and add the right disclosure line.

**Have ready:** one paragraph you wrote, and your journal's AI page.

## Your claim, its red pen, your name

The ICMJE says AI can't be an author, and that you should say which tool you used and what for. Journals differ on the details, such as pictures and light editing, so read your journal's page.

## Steps

1. **Write the first draft yourself.** Ugly is fine. The thinking happens there.
2. **Ask your co-authors.** An unpublished draft is theirs too. Use a tool everyone agrees on.
3. **Send the request below.** It marks up. It doesn't rewrite the science.
4. **Log it as you go.** Use the [AI use log](https://automationsquad.ai/learn-files/ai-for-researchers/ai-use-log.csv). Your disclosure writes itself.

## Prompt: Edit it, don't write it

One paragraph at a time, in a tool your co-authors agreed to.

```text
Edit this paragraph from my paper for clarity. Readers: [who]. I'm the author, so don't change any claim.

[paste]

Show a table: my sentence, your edit, why.

Rules:
- Keep every number, unit, name and hedge. If I wrote "may", keep "may"
- Shorter sentences, active voice, the same term for the same thing each time
- Don't add citations, facts or reasons
- Don't add "novel", "robust", "crucial", "notably" or "delve"

Then list, without fixing: any claim that needs a reference, and any sentence a reviewer would push back on.
```

## How to tell it worked

- It still sounds like you.
- No hedge or number changed.
- Your disclosure names the tool, the version and the job.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened to two of the edits. The paragraph is invented.

```text
Mine: It was observed that plants which were placed under the shade condition may have shown a reduction in height of 3.1 cm in comparison to the plants in the sun group.
Edit: Plants in the shade group may have been 3.1 cm shorter than plants in the sun group.
Why: Removes unnecessary wording and retains the hedge "may."

Mine: Watering was performed by us as and when it was needed, and the low-light plants were measured by one person.
Edit: We watered the plants as needed. One person measured the plants in the shade group.
Why: Active voice, and one term for the same group. Please verify that "low-light" means the shade group.

Needs a reference
- "This is consistent with earlier work."
- "Shade is the most important factor in lettuce growth."
```

## If you get stuck

Journal doesn't mention AI? Disclose anyway, in the methods or the acknowledgments, and tell the editor in your cover letter.

## More, when you need it

### A plain-language summary

For the public, a funder or a participant.

```text
Turn this published abstract into 150 words for someone who left school at 16. [paste]
Say what we wanted to know, what we did, what we found, and what we still don't know.
No jargon and no "breakthrough". Don't make it sound more certain than the abstract. Don't tell anyone to change their treatment or habits.
```

### Answer a tough reviewer

Cool off first. Reviews are confidential too, so put the point in your own words.

```text
Help me answer a reviewer's point. In my words, they said: [point]. What we did or can do: [facts]
Write a reply that thanks them once, says exactly what we changed and where, and gives a calm reason if we disagree.
Don't invent an analysis we didn't run. Under 150 words.
```

### Can I use an AI picture in a paper?

It depends on the picture. Elsevier, updated in December 2026, allows AI help with a flow chart if you say so. It doesn't allow AI to make or change a microscope image, a blot, a scan or a patient photo. Other publishers differ, so check yours.

## Sources

- ICMJE: use of AI in publishing: https://www.icmje.org/recommendations/browse/artificial-intelligence/
- Elsevier: AI rules for journals, December 2026: https://www.elsevier.com/en-us/about/policies-and-standards/generative-ai-policies-for-journals

This course was written with AI help, using Claude, which Anthropic makes. The facts come from NIH, the ICMJE, a study on arXiv and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. Your journal, funder, ethics board and supervisor win.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from NIH, the ICMJE, a study on arXiv and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. Your journal, funder, ethics board and supervisor win. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-researchers/write-and-disclose/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

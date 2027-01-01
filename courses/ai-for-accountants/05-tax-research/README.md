# Research a tax question without getting burned

**Lesson page:** [automationsquad.ai/learn/ai-for-accountants/tax-research/](https://automationsquad.ai/learn/ai-for-accountants/tax-research/)  
**Course:** [AI for accountants](../README.md), lesson 5

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to use AI to find the right page, then answer from the page.

**Have ready:** a question with no client details in it.

## Use it as a map, not an answer

AI mixes up years, drops exceptions and can invent a citation. It's still useful for telling you where to look. The IRS says to treat what it writes as a draft.

- **Ask** which form, publication or section covers it
- **Open** that page yourself
- **Paste** the page's text back and ask questions about that text only

## Steps

1. **Strip the question down.** "Single owner, S corporation, bought a truck in March" is a hypothetical. Change a detail or two if a real client is behind it.
2. **Ask where, not what.** Send the request below.
3. **Open the source.** Go to [irs.gov](https://www.irs.gov) or your research service. Type the publication number yourself.
4. **Check the tax year.** Look for "for use in preparing" on the cover. Last year's limit in this year's return is a common slip.
5. **Write it down.** Section, page, date you read it, and your conclusion in your own words.

## Prompt: Tell me where to look

Keep it general. No names, no exact figures.

```text
I'm researching a US federal tax question for tax year [year]. This is a hypothetical.

Question: [one sentence]
Facts: [entity type, dates, general amounts]

Do not give me the answer yet. First tell me:
1. Which IRS publication, form instructions or code section most likely covers this
2. The words to search for once I open it
3. The facts that would change the outcome and that I haven't told you
4. The exceptions people usually miss
5. What may have changed recently, so I check the year

Mark anything you are not sure exists. Do not invent a citation.
I will open the source and paste the part that matters.
```

## How to tell it worked

- You read the rule on the official page.
- The page is for the right tax year.
- Your file note would make sense to a reviewer next spring.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened. We didn't open the sources it named. That step is yours.

```text
Open first
- IRS Instructions for Form 8829
- IRS Publication 587, Business Use of Your Home
- 26 U.S.C. 280A

Search inside for: "exclusive use," "regular use," "principal place of business," "deduction limit"

Facts you haven't told me
- Is the room ever used for anything that isn't business?
- Is there another office or fixed business location?
- What exact date in March did the use begin?
- How big is the room, and how big is the home?

Check the year: the copy of Publication 587 I found is for 2025.
```

## If you get stuck

It cites something you can't find? Treat it as made up. Search the topic on irs.gov instead.

## More, when you need it

### Question the page, not its memory

Public text is safe to paste.

```text
Answer only from the text below. It is from [name of publication, year].

My question: [question]

1. Give the answer in two sentences.
2. Quote the sentence it rests on, word for word.
3. List any exception or limit in the text that could change it.
4. If the text doesn't settle it, say "Not answered here" and tell me what to look for next.

Text:
[paste it]
```

### Do I have to tell the client I used AI?

Ask your firm, and check your engagement letter. The IRS guidelines are about accuracy, confidentiality and fair fees. They also say savings from AI should be passed on to clients, so think about how you bill time.

### Study for the CPA or EA exam

Build questions from your review book. Never use real exam questions.

```text
Quiz me for the [CPA section / EA part] on [topic]. Use only my notes below for facts.
Give me one made-up scenario at a time and wait.
Make me say why before you tell me if I'm right. Point to the line in my notes.
If my notes don't cover it, say so instead of filling the gap.

Notes:
[paste your own notes]
```

## Sources

- IRS Office of Professional Responsibility: AI guidelines, June 24, 2026 (PDF): https://www.irs.gov/pub/opr-taxpros/issue-number-2026-19-introductory-guidelines-for-responsible-ai-use-in-federal-tax-practice.pdf
- IRS: forms, instructions and publications: https://www.irs.gov/forms-instructions

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the IRS, accounting journals, named surveys and the rules themselves, listed at the end of each lesson. The prompts and examples are ours, and the numbers are made up. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't tax, legal or accounting advice.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the IRS, accounting journals, named surveys and the rules themselves, listed at the end of each lesson. The prompts and examples are ours, and the numbers are made up. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't tax, legal or accounting advice. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-accountants/tax-research/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

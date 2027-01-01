# Find your way in a standard

**Lesson page:** [automationsquad.ai/learn/ai-for-engineers/standards-and-specs/](https://automationsquad.ai/learn/ai-for-engineers/standards-and-specs/)  
**Course:** [AI for engineers](../README.md), lesson 4

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to get to the right clause fast and read it yourself.

**Have ready:** a public specification or one your company lets you upload.

## "Shall" is a promise. "Should" is advice.

Most of the pain in a 90-page spec is finding the 30 lines that bind you. AI is good at pulling those out, if it has the document. Without it, it guesses from memory, and old editions live in there too.

## Steps

1. **Check that you may upload it.** Many standards are sold under a license that says no.
2. **Write down the edition.** And any changes the contract makes to it.
3. **Send the request below.** Attach the document.
4. **Open ten clauses at random.** All quoted right? Then go through the rest.

## Prompt: Turn a spec into a checklist

Attach a document you're allowed to share.

```text
Pull the requirements out of the attached specification. Use only the document.

Table, one row per requirement:
- Clause number and page
- The exact words
- Shall, should or may
- What proof it would take: test, inspection, analysis or document
- Any other document it points to

Rules:
- Split a clause that asks for two things into two rows
- Copy numbers and units exactly as printed
- Don't explain or combine anything

Then list: clauses that clash, terms with no definition, and "to be confirmed" items. If you couldn't read a table or a figure, say which.
```

## How to tell it worked

- Ten random rows match the page.
- Every "shall" has a kind of proof.
- You found a clash before the supplier did.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened. The spec page was invented, and pasted in instead of attached.

```text
3.1, page 3: "The enclosure shall weigh no more than 4.5 kg"
Shall. Proof: test.

3.1, page 3: "shall be painted gray."
Shall. Proof: inspection.

3.2, page 3: "The enclosure shall keep out dust to Level 5 of Document EN-7."
Shall. Proof: test. Points to Document EN-7.

3.3, page 3: "The door should open with one hand."
Should. Proof: test.

May clash
- 3.1 and 3.7: 4.5 kg against 4.0 kg
- 3.4 and 3.5: -10 to 50 degrees C against 60 degrees C for a short period

No definition: "short period," "Level 5," "unit"
To be confirmed: fastener size, 3.6
```

## If you get stuck

It skipped sections? Do one chapter at a time, and ask for a count of "shall" in each.

## More, when you need it

### I don't have the standard. Can I just ask?

Ask which standard and which topic, never the value. Then get the real one, through your company, your library or the publisher. The number AI remembers could be two editions old.

### Compare two versions of a spec

Good when a customer sends revision C with no list of changes.

```text
Compare the two attached versions of a specification, old then new.
Table: clause, old words, new words, and the kind of change (number, scope, wording, new, removed).
Put changed numbers and new "shall" lines first. Don't tell me if a change is minor. List clauses that moved but didn't change on a separate line.
```

## Sources

- ASCE: roadmap for AI (PDF): https://www.asce.org/-/media/asce-images-and-files/initiatives/documents/asce-ai-race.pdf

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the NSPE, ASCE and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI, not engineering. Your code, your standards, your client's contract and your licensing board win.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the NSPE, ASCE and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI, not engineering. Your code, your standards, your client's contract and your licensing board win. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-engineers/standards-and-specs/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

# Work through long documents and prep

**Lesson page:** [automationsquad.ai/learn/ai-for-lawyers/long-documents/](https://automationsquad.ai/learn/ai-for-lawyers/long-documents/)  
**Course:** [AI for lawyers](../README.md), lesson 5

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to build a timeline from a long record and rehearse the questions you're dreading.

**Have ready:** a public document, such as a published opinion or a filed transcript.

## Ask for the page, every time

A summary you can't trace is a guess. Make it give the page and the exact words for each point, then spot-check. If two in ten are wrong, stop using that summary.

## Steps

1. **Attach the document.** A searchable PDF works best. Scans need text recognition first.
2. **Send the timeline request.** It's below. One table, one line for each event.
3. **Check ten lines.** Pick them at random. Open the page. Read around the quote too.
4. **Ask what's missing.** "Which weeks have no entries?" is often the best question of the day.
5. **Then rehearse.** Use the practice prompts [below](https://automationsquad.ai/learn/ai-for-lawyers/long-documents/#more), with made-up or public facts.

## Prompt: A timeline you can check

Public documents only, unless your firm approved the tool for client files.

```text
Build a timeline from the attached document.

Table columns: date, what happened, who was involved, exact words that support it, page and line.

Rules:
- Only what the document says. No outside facts.
- If a date is unclear, write "about" and quote the words you relied on.
- If two passages conflict, list both and mark them CONFLICT.
- Keep opinion apart from fact: write "X said that..."

After the table:
1. List gaps of more than [two weeks].
2. List the people mentioned, with their role and first page.
3. Tell me which pages you could not read.
```

## How to tell it worked

- Ten random lines all check out.
- Conflicts are marked, not smoothed over.
- You know which pages it couldn't read.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened. The testimony was invented for practice. We planted both conflicts, and it found them.

```text
March 2: Witness One said the rack was installed. "The rack was put in on March 2." Page 1, line 1.

About March 9: Witness One said it was leaning. "I saw it lean about a week later. I told Witness Two." Page 1, line 2. CONFLICT 1

April 20: Witness Two said, "Nobody told me about the rack until April 20." Page 2, line 1. CONFLICT 1

April 21: Witness Two said the photos were taken "that day." Page 2, line 3. CONFLICT 2

April 22: Witness Three said, "I took the photos on April 22." Page 3, line 1. CONFLICT 2

Opinion, kept apart: "I think he was too busy to care." Page 1, line 3.
Gap: about six weeks, from about March 9 to April 20.
```

## If you get stuck

Page numbers off by a few? The PDF page and the printed page differ. Tell it which one to use.

## More, when you need it

### Practice an oral argument

Speak your answers. Voice mode makes this feel closer to the real thing.

```text
Play a skeptical but fair appellate judge. I'm arguing [side] on [legal question]. The facts are made up: [three sentences].

Ask one question at a time. Interrupt if I dodge. Push hardest on my weakest point.
After eight questions, step out of the role and tell me:
1. The answer that hurt me most
2. The question I should have expected
3. One answer I can cut in half

Do not cite cases. If I cite one, do not agree that it exists.
```

### Prepare a witness exam

Build the outline from topics. Keep the facts invented until you're in an approved tool.

```text
Help me outline a [deposition / cross-examination] of a [type of witness] in a made-up [type of case].
My three goals: [list]

For each goal, give me a run of short questions, one fact each.
Use open questions for a deposition and leading ones for cross.
Mark where I need a document in hand.
Then play the witness: evasive but polite. Wait for my question.
```

### What about e-discovery?

Large document reviews belong in software built for that, with a protocol both sides know about. A chat window has no audit trail.

## Sources

- CourtListener: free opinions and filings to practice on: https://www.courtlistener.com/
- The Bar Examiner: ABA Formal Opinion 512 explained: https://thebarexaminer.ncbex.org/article/fall-2024/generative-artificial-intelligence-tools/

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the ABA opinion, court coverage, university research and named law firms, listed at the end of each lesson. The prompts and examples are ours, and the clauses are made up. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't legal advice, and your state's rules come first.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the ABA opinion, court coverage, university research and named law firms, listed at the end of each lesson. The prompts and examples are ours, and the clauses are made up. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't legal advice, and your state's rules come first. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-lawyers/long-documents/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

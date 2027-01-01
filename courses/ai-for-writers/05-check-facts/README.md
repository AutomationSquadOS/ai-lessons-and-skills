# Check facts and quotes

**Lesson page:** [automationsquad.ai/learn/ai-for-writers/check-facts/](https://automationsquad.ai/learn/ai-for-writers/check-facts/)  
**Course:** [AI for writers](../README.md), lesson 5

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to find every claim in a piece and trace it to a real source.

**Have ready:** a finished draft with facts in it.

## AI finds the claims. You find the truth.

It's good at listing every name, number and date you'd rather not think about. It's bad at telling you if they're right. The Associated Press lets staff use AI for research and transcripts, and still makes a journalist check all of it.

## Steps

1. **Send the request below.** It makes the list.
2. **Go to the first source.** The report, the court file, the person. Not a story about it.
3. **Play back every quote.** AI transcripts drop "not" and swap names. Listen with the text in front of you.
4. **Fill in the fact check sheet.** Use the [sheet](https://automationsquad.ai/learn-files/ai-for-writers/fact-check.csv). Your editor will love you.

## Prompt: List everything I could get wrong

Your draft. Leave out anyone who asked not to be named.

```text
List every checkable claim in this draft. Don't tell me if it's true.

[paste]

Table: the exact words, what kind of claim (name, title, number, date, quote, cause, "first" or "only"), and where the best first-hand proof would be.

Put these at the top:
- Anything that could hurt a real person if it's wrong
- Numbers with no source in the text
- "First", "only", "most" and "never"
- Places where I say one thing caused another

Then list any claims you'd expect a reader to doubt.
```

## How to tell it worked

- Every number has a source you opened.
- You heard each quote yourself.
- The scary claims were checked first.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened. We made up the diner and the people in it.

```text
Check first
- "stole the pie recipe from his brother." An accusation. Proof: original recipe records, and both brothers.
- "the first in the state to stay open all night." A "first." Proof: old business directories and operating permits.
- "400 plates a day." A number with no source. Proof: order tickets and sales ledgers.
- "After the highway came, business fell by half." Implies a cause. Proof: dated ledgers from before and after.

Then
- "opened in 1951." A date. Proof: the original opening announcement.
- "We fed everyone." A quote. Proof: your recording or notes.

A reader may doubt: did the highway cause the decline, or did the decline simply follow it?
```

## If you get stuck

Can't find where a number started? Say so in the piece, or cut it.

## More, when you need it

### Prepare for an interview

Look the person up yourself. Then use this for the questions.

```text
I'm interviewing a [role] about [topic] for [audience]. What I already know: [list]
Give me 12 questions. Start easy. No yes-or-no questions, and nothing they've surely answered a hundred times.
Include three that ask for a moment, one that asks who disagrees with them, and one to end on. Mark the two I shouldn't leave without.
```

### A source spoke to me in confidence

Keep the name, the notes and the recording out of every AI tool, a transcription app included. A company can be ordered to hand over what it stores. Ask your editor or a lawyer how to handle it.

## Sources

- Editor & Publisher, July 2026: AP updates its AI standards: https://www.editorandpublisher.com/stories/ap-updates-newsroom-standards-for-artificial-intelligence,262741

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the Authors Guild, the US Copyright Office, Amazon, the Associated Press and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't legal advice. Your contract, editor and client win.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the Authors Guild, the US Copyright Office, Amazon, the Associated Press and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't legal advice. Your contract, editor and client win. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-writers/check-facts/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

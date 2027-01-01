# Do AI detectors work?

**Lesson page:** [automationsquad.ai/learn/ai-basics/do-ai-detectors-work/](https://automationsquad.ai/learn/ai-basics/do-ai-detectors-work/)  
**Course:** [AI basics](../README.md), lesson 16

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to read an AI detector's score for what it is, and show how you wrote something.

**Have ready:** nothing. If your own text was flagged, have your drafts ready.

## A hint, not proof

The best ones are right most of the time on long, untouched text. They get shaky with short pieces and with text somebody edited. So a score can be a reason to ask a question. It's never enough to fail, fire or accuse someone.

| Test | What it found |
| --- | --- |
| University of Chicago, 2025 | Pangram wrongly flagged less than 1% of human texts, and GPTZero up to about 2%. An older free tool wrongly flagged 30% or more |
| Vals AI, September 2026 | GPTZero flagged no human text, but caught only 56% of AI rewrites. Sapling wrongly flagged about 18% of human texts |
| The same test, harder rewrites | No detector could reliably catch 73 rewrites by newer AI models |

## Steps

1. **Ask what was checked.** Which tool, which version, how many words. Under a few hundred words, be extra careful.
2. **Check the whole text, not one paragraph.** Short pieces give wilder scores.
3. **Look for real proof.** Earlier drafts, notes, version history, or a talk about the text.
4. **Ask the person, and listen.** "Tell me how you wrote this" says more than a number.
5. **Write your rule down first.** Say what AI help is allowed before anyone hands something in.

## Prompt: Show how I wrote this

For when your own work was flagged. Gather your drafts first.

```text
An AI detector flagged something I wrote. Help me answer calmly.

Ask me these, one at a time:
- What did I write, for whom, and which tool flagged it?
- What proof do I have: drafts, notes, version history, messages?
- Did I use any AI help, even for spelling or ideas?

Then write a reply under 150 words. It should:
1. say honestly what help I used
2. list my proof with dates
3. offer to talk through the text in person
4. ask which tool, version and rule were used

Don't attack anyone. Don't claim anything I didn't tell you.
```

## How to tell it worked

- Nobody was judged on a score alone.
- You have something with a date on it.
- The rule was clear before the work was handed in.

## If you get stuck

No drafts? In Google Docs, open **File**, **Version history**. Word keeps versions too when the file is saved in OneDrive.

## More, when you need it

### Can one word really change the score?

It did in late December 2026. The Decoder reported that a user took a post Pangram had called 100% AI and changed the word "Claude" to "Chrome". The score became 100% human. Taking out one comma flipped it as well. Pangram's chief said on X that the company could add newer human writing about AI to its training data. That's one post, not a full test.

### Who gets flagged by mistake?

An older Stanford study found that detectors often flagged essays by people who weren't writing in their first language. [Our teacher course](https://automationsquad.ai/learn/ai-for-teachers/) has the details. Newer tools score better, and a fair rule still asks the person first.

### Should I run my own writing through one?

There's little point. You know how you wrote it, and changing good sentences to please a tool makes them worse. Keep your drafts instead.

### Can I just ask ChatGPT or Claude if a text is AI?

Be careful. In the Vals test, Claude Opus 5.5 did very well when it was set up for the job. A quick question in a normal chat isn't the same as that test, and an AI can sound sure and be wrong. We use Claude, made by Anthropic, to write these lessons.

## Sources

- University of Chicago: Artificial writing and automated detection (PDF): https://bfi.uchicago.edu/wp-content/uploads/2025/09/BFI_WP_2025-116.pdf
- Vals AI: AI detection benchmark: https://www.vals.ai/research/ai-detection-benchmark
- The Decoder: one word flips Pangram's verdict: https://the-decoder.com/changing-one-word-flips-ai-detector-pangrams-verdict-from-100-percent-ai-to-fully-human/

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. Facts checked December 26, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-basics/do-ai-detectors-work/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

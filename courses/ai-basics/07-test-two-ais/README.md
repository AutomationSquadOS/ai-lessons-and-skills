# Test two AIs on your own work

**Lesson page:** [automationsquad.ai/learn/ai-basics/test-two-ais/](https://automationsquad.ai/learn/ai-basics/test-two-ais/)  
**Course:** [AI basics](../README.md), lesson 7

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to find out in 20 minutes which assistant does your work better.

**Have ready:** two assistants on their free plans, and files with no private details.

## Why your own test matters

Your own work is the only test that answers your question. Public rankings show which answer people prefer, often with older models or ones that need a paid plan.

## Steps

1. **Open a new chat in each.** Use a temporary chat if there is one, so old chats don't help one side.
2. **Paste the same three tasks into both.** Don't coach either one.
3. **Hide the names.** Put the answers in one document as A and B.
4. **Score them.** The score sheet is below. Open at least one source.
5. **Decide.** A gap of 1 or 2 points is a tie. Take the cheaper one.

## Prompt: Three tasks to give both

Fill in the brackets once, then use the same words in both.

```text
TASK 1: WRITING
Write a reply to this customer message. Under 120 words, friendly and plain.
Offer one next step. Don't promise a refund or a date.
Put [blank] where a fact is missing.
Message: [paste a real message with the names removed]

TASK 2: NUMBERS
Use only the table below. Give me the total, the highest line and the lowest line.
Show each sum. Tell me about any row that looks wrong.
Table: [paste 10 to 20 rows whose total you already know]

TASK 3: FACTS
Find the current price of [a product you know well] on the maker's own website.
Give the price, the date you checked and the link.
If you can't confirm it, say so.
```

## How to tell it worked

- Both got exactly the same words.
- The total in task 2 matches the one you already knew.
- The link in task 3 opens and shows the price.

A real run by Claude on December 30, 2026, in Gemini with made-up data. We only ran the Gemini side. Shortened.

```text
TASK 1: "Please send a clear photo of the chip and the box to [blank] so we can review your order right away." It promised no refund and no date.

TASK 2: it first gave a total of 2,561.00, then corrected itself to 2,581.00. The second one is right. It said the Salt line, 1,240.00, looks wrong.

TASK 3: for a Raspberry Pi 5, it said it "cannot confirm a current live checkout price on the maker's own website". It gave the last official price it found, $95, with a date.

What we'd mark down: the first total was wrong.
```

## If you get stuck

The scores are close? Run it again on another day. Luck plays a part in one round.

## More, when you need it

### The score sheet

```text
Give 0 (no), 1 (partly) or 2 (yes) on each line.

                              A    B
1. Followed every instruction __   __
2. Facts and sums are right   __   __
3. Said what it didn't know   __   __
4. Link opens and backs it up __   __
5. Ready to use as it is      __   __
Total out of 10               __   __
Minutes to fix the result     __   __
```

### What do independent tests show?

Read the date and the last column first.

| Test and date | Result | Doesn't prove |
| --- | --- | --- |
| Arena text, December 24, 2026. 9.6 million votes | Best model per maker: OpenAI 1,552, Google 1,529, Meta 1,515, Anthropic 1,505. No Grok model in the top 15 | Accuracy. People vote for the answer they prefer |
| Arena agent ranking, read December 25, 2026 | Claude Fable 5.2 1,448, GPT-6.3 Astra 1,395, Gemini 4 Neon 1,337. No Grok model in the top 15 | What a $20 plan can do. Fable costs extra on Claude Pro |
| Arena pictures, December 16, 2026. 7.4 million votes | OpenAI 1,428, Microsoft 1,378, Meta 1,368, Google 1,341, Grok 1,318. Claude has no entry | Whether the words in a picture are spelled right |
| Arena search, November 19, 2026 | GPT-5.6 Sol 1,256, Claude Opus 4.6 1,252, Grok 4.5 1,216, Gemini 3 Flash 1,195 | Today's versions. Most entries are older models |
| Stanford news test, February 2026. 2,100 questions | Gemini 3 Flash 95.6% right, Grok 4 95.0%, Claude 4.5 Sonnet 90.4%, GPT-5 85.0% | Open questions. It was multiple choice, and typed answers scored 16 to 17% lower |
| European broadcasters and the BBC, mid 2025. 2,709 answers | 45% had a serious problem. Serious source problems: Gemini 72%, ChatGPT 24%, Copilot 15%, Perplexity 15% | Anything about Claude or Grok, which weren't included. We read a report about this study, not the study |

### How should I ask for facts?

Ask "Did this happen?" before you ask "Why did this happen?". In a Stanford test from February 2026, all four makers' models did worse when the question contained a false detail.

### How big is a gap in a ranking?

On the Arena text ranking, 1,552 against 1,505 means the higher one would win about 57 votes in 100, by our sum. You might not notice it in daily use.

## Sources

- Arena: text ranking: https://arena.ai/leaderboard/chat/text
- Arena: agent ranking: https://arena.ai/leaderboard
- Arena: picture ranking: https://arena.ai/leaderboard/image/text-to-image
- Arena: search ranking: https://arena.ai/leaderboard/chat/search
- Stanford HAI: news accuracy of six chatbots: https://hai.stanford.edu/news/reading-todays-headlines-through-ai-a-real-time-audit-of-six-commercial-chatbots
- Hacks/Hackers on the Stanford study: https://www.hackshackers.com/ai-chatbots-news-intermediaries-stanford-study/
- Tech City Authority on chatbot source tests: https://www.techcityauthority.com/2026/10/ai-chatbot-citations-accuracy.html

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. Facts checked December 26, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-basics/test-two-ais/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

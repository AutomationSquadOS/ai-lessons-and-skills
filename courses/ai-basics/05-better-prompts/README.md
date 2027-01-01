# Write a prompt that gets a good answer

**Lesson page:** [automationsquad.ai/learn/ai-basics/better-prompts/](https://automationsquad.ai/learn/ai-basics/better-prompts/)  
**Course:** [AI basics](../README.md), lesson 5

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to write a clear request in any AI, and fix a weak answer in one more message.

**Have ready:** one real task, such as an email you owe or a list you need to sort.

## Four parts, and you rarely need all four

Say what you want, what it should know, what the answer should look like and what it must not do. OpenAI's own guide uses these same four. Plain sentences are fine. Long prompts aren't better.

| Part | Ask yourself | Example |
| --- | --- | --- |
| Goal | What do I want at the end? | Write a reply to this customer |
| Context | What would a new helper need to know? | She has waited nine days. The part arrives Friday |
| Output | How long, and in what shape? | Under 80 words, friendly, no bullet points |
| Limits | What would ruin it? | Don't offer a refund. Don't guess a delivery time |

## Steps

1. **Start with a verb.** Write, compare, list, shorten, check. "Help me with my email" leaves it guessing.
2. **Paste the real thing.** The email, the list, the numbers. An answer built on your facts beats one built on averages.
3. **Name the reader.** "For a customer who is annoyed" changes the tone more than "make it professional".
4. **Give one example.** If you have a reply you liked, paste it and say "match this style".
5. **Let it say it doesn't know.** Add "mark anything you're not sure of". It cuts down on made-up facts.
6. **Fix it, don't restart.** Send one correction at a time. The table below has the words.

## Prompt: A prompt you can reuse for almost anything

Delete the lines you don't need.

```text
Task: [write / compare / list / check] [what]
It's for: [who will read it, and what they should do next]
What you need to know: [facts, or paste the text here]
Make it: [length, tone, table or paragraphs]
Don't: [the one or two things that would ruin it]
If something important is missing, ask me first. Mark anything you're unsure of with [CHECK].
```

## How to tell it worked

- You could send the answer after small edits.
- It used your facts, and didn't invent others.
- The second try took one short message.

A real run by Claude on December 30, 2026, in Gemini with made-up data. The job was a door notice for a bakery.

```text
Harbor Street Bread

Closed January 1 and 2. We reopen Sunday, January 3 at 7:00 AM.

Online orders stay open [CHECK: website URL or QR code for ordering]. We look forward to baking for you soon.

(Before printing, please confirm: should the sign also note whether online pickup starts January 3, and is there a specific web address to add?)
```

## If you get stuck

Three corrections and it's still off? Open a new chat and paste your best prompt with the corrections already in it. Old mistakes in a long chat keep coming back.

## More, when you need it

### Before and after: five everyday prompts

We wrote these to show the difference. They aren't results from a test.

| Instead of | Type |
| --- | --- |
| Write a post about my bakery | Write a 60-word Facebook post for my bakery in Tampa. New: sourdough on Saturdays, $8, sells out by 10. Friendly, no hashtags |
| Which phone plan is best? | Compare these three plans in a table: price, data, contract length. I use 20 GB and travel to Canada twice a year. Then pick one and say why |
| Make this better | Cut this to half the length. Keep the dates and the price. Plain words |
| Explain this contract | List every date, fee and way to cancel in this contract, with the section number. Don't give legal advice |
| Give me ideas for dinner | Plan five dinners for two, 30 minutes each, no fish. Then one shopping list, sorted by aisle |

### The answer is weak. What do I type?

| What's wrong | Type this |
| --- | --- |
| Too general | "Use only my details. Replace every general sentence with a specific one, or cut it." |
| Too long | "Half the length. Keep the first point." |
| Wrong tone | "Write it the way this sounds:" and paste a sample of yours |
| Made something up | "Which facts here did I not give you? Remove them." |
| Told you how instead of doing it | "Make the change yourself and show me the result." |
| Missed the point | "What I need to decide is ___. Answer that first." |

### Do I need to tell it "you are an expert"?

Not really. Anthropic says elaborate roles can get in the way. Say which angle you want instead, such as "look at this as a buyer who's worried about cost".

### Do the same prompts work in ChatGPT, Claude and Gemini?

The four parts do. Buttons and extras differ, so a prompt that mentions Canvas or a Project may need a change. To compare them on your own task, [give two AIs the same job](https://automationsquad.ai/learn/ai-basics/test-two-ais/).

### How do I use ChatGPT more effectively day to day?

- Keep one subject in each chat
- Put rules you repeat in a [Project](https://automationsquad.ai/learn/chatgpt/projects-and-memory/), so you type them once
- Ask it to question you when you don't know where to begin
- Turn on web search for prices, dates and news
- Read the answer before anyone else does

### Where can I find prompts to copy?

The [prompt library](https://automationsquad.ai/learn/prompts/) has the ones from our lessons, sorted by job.

## Sources

- OpenAI: Prompting: https://learn.chatgpt.com/docs/prompting
- Anthropic: Best practices for prompt engineering: https://claude.com/resources/articles/best-practices-for-prompt-engineering

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. Facts checked December 26, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-basics/better-prompts/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

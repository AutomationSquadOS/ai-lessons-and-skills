# Learn how customers talk

**Lesson page:** [automationsquad.ai/learn/ai-for-marketing/customer-research/](https://automationsquad.ai/learn/ai-for-marketing/customer-research/)  
**Course:** [AI for marketing](../README.md), lesson 3

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to pull the exact words customers use, and plan interviews worth having.

**Have ready:** 20 to 50 reviews or comments, with names removed.

## Real words beat made-up personas

Ask AI to invent "Marketing Mary, 34" and you'll get a stereotype with a coffee. Give it 30 real comments and it can show you what people keep saying, in words you'd never have picked.

## Steps

1. **Gather the comments.** Your reviews, survey answers, support notes, sales call notes.
2. **Take out names and details.** Then number each one. You'll need the numbers to check the work.
3. **Send the request below.** It has to quote, not paraphrase.
4. **Check three quotes.** Search for them in your file. If one isn't there, start over.
5. **Go talk to three people.** Comments tell you what. A talk tells you why.

## Prompt: Find what people keep saying

Numbered comments, no names.

```text
Here are [number] customer comments, numbered, with personal details removed.

Sort them into themes. For each theme:
1. A plain name
2. The numbers of the comments in it, so I can check
3. Three exact quotes with their numbers
4. What was going on in their life or work when it came up

Then tell me:
- Words customers use that our website doesn't. Our page says: [paste a paragraph]
- One theme that surprises you
- What these comments can't tell us, such as people who never bought

Quote exactly. If fewer than three comments fit, call it a hint, not a theme.

Comments:
[paste]
```

## How to tell it worked

- Quotes match your file word for word.
- You found a phrase to use in a headline.
- You know what you still don't know.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened. We gave it 12 comments about work shoes.

```text
Theme 1: Getting through the day without pain (1, 2, 3, 8)
"My feet don't hurt after a double anymore."

Theme 2: Messy, slippery workplaces (5, 6, 11)
"Spilled fryer oil on them, wiped right off."

Theme 3: Getting the right fit (4, 7, 10)
"Need a wide fit please, my toes go numb by lunch."

Only a hint, not a theme: they squeak on tile (12).

Your page says "ergonomic footwear solutions". They say "after a double", "on concrete 10 hours" and "saved my knees".

A surprise: cleaning and slipping came up three times. Your page doesn't mention either.

It can't tell you: why people didn't buy, or how common any of this is. It's 12 comments.
```

## If you get stuck

Everything lands in "quality" and "service"? Ask it to split each theme by what the person was trying to do.

## More, when you need it

### Write interview questions

Ask about last time, not about "would you".

```text
Write eight questions for a 20-minute talk with someone who bought [product] in the last three months.
I want to learn: [what made them look, what they compared, what nearly stopped them].
Ask about what they did, in order, last time. No yes-or-no questions, no "would you", nothing that hints at the answer I want.
Add one follow-up for each.
```

### Look at what rivals say

Public pages only, with links.

```text
Search the web and read the home pages of these competitors: [three addresses].
Table: what they promise in one line, who it's for, proof they show, what they don't mention. Link each row.
Then: what do all three say? What does nobody say that our customers care about? Our customers care about: [list from my research]
```

### Can AI pretend to be my customer?

It can help you practice an interview. It can't tell you what real people think. Don't put a made-up customer's opinion in a report.

## Sources

- HubSpot: State of AI in marketing, 2026: https://blog.hubspot.com/marketing/state-of-generative-ai

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the FTC, the US Copyright Office, Google and a HubSpot survey, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't legal advice, and we don't promise results.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the FTC, the US Copyright Office, Google and a HubSpot survey, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't legal advice, and we don't promise results. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-marketing/customer-research/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

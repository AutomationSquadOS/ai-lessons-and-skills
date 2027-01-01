# Catch AI when it makes things up

**Lesson page:** [automationsquad.ai/learn/ai-basics/catch-made-up-answers/](https://automationsquad.ai/learn/ai-basics/catch-made-up-answers/)  
**Course:** [AI basics](../README.md), lesson 6

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to spot a made-up answer and make the next one less likely.

**Have ready:** any AI assistant, and one answer you are about to rely on.

## Why it happens

An AI can write a wrong answer in the same sure voice as a right one. OpenAI says ChatGPT can even invent quotes and sources. No prompt stops this completely. What helps is letting it say "I don't know", asking for sources, and checking the few facts that matter.

## Steps

1. **Let it say "I don't know".** Paste the rule below into your settings once. Anthropic says this step alone can cut false information a lot.
2. **Give it the source.** Attach the file or paste the text, and add "use only this". It then has less reason to fill gaps from memory.
3. **Ask for the exact words.** For a long document, ask for the quotes first and the summary second.
4. **Ask what it's least sure of.** Type "Which part of that answer are you least sure about, and why?" Start checking there. It is a hint and can miss things.
5. **Open the link.** Open at least one source yourself and find the sentence. A link that works can still say something else.

## Prompt: A standing rule for your assistant

Put it in your assistant's custom instructions, or paste it at the top of a chat.

```text
When you give me facts:
- If you don't know or can't confirm something, say "I don't know". Don't guess.
- For each price, date, number, name and quote, say where it came from, with a link if you looked it up.
- Mark anything from memory with "from memory, please check".
- If my question has a mistake in it, tell me before you answer.
- Finish with the one thing I should check myself.
```

## How to tell it worked

- It said "I don't know" at least once this week.
- You opened a link and found the sentence it used.
- Facts from memory are marked, so you know what to check.

## If you get stuck

It says it is sure and you still doubt it? Ask the same question in a new chat, or in another assistant. If the answers differ, trust neither until you have a source.

## More, when you need it

### Where do I paste the rule?

- **ChatGPT:** click your name, then **Settings**, **Personalization**, custom instructions
- **Claude and Gemini:** look for the box for personal instructions in the settings
- **For one kind of work:** the instructions of a [ChatGPT project](https://automationsquad.ai/learn/chatgpt/projects-and-memory/) or a [Claude project](https://automationsquad.ai/learn/claude/projects-and-artifacts/)

### Which answers should I always check?

- Prices, dates, phone numbers and opening hours
- Quotes, studies and court cases
- Anything about health, law, tax or money
- Claims about a real person
- Sums in a table, by adding up one column yourself

### How do I check a summary of a long file?

Give it the file and this prompt.

```text
Here is a document and a summary of it.
For each sentence in the summary, find the exact words in the document that support it, with the page or section.
If you can't find any, write "no support found" and remove that sentence.
Show me the list first, then the corrected summary.
```

### Does a "never lie" prompt work?

Not by itself. The AI often can't tell that it is wrong, so an order to be truthful has nothing to act on. A rule that lets it say "I don't know" and makes it show a source gives you something to check.

### Is the score it gives itself worth anything?

Treat "90% sure" as a hint about where to look first. OpenAI warns that ChatGPT can sound sure of itself when it is wrong.

### Why does it get worse in a long chat?

A chat has a limited working memory, so early details can drop out. Start a new chat for a new job and paste the facts again.

## Sources

- OpenAI: Does ChatGPT tell the truth?: https://help.openai.com/en/articles/8313428-does-chatgpt-tell-the-truth
- Anthropic: Reduce hallucinations: https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. Facts checked December 26, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-basics/catch-made-up-answers/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

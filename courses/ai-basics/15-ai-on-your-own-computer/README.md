# Run AI on your own computer

**Lesson page:** [automationsquad.ai/learn/ai-basics/ai-on-your-own-computer/](https://automationsquad.ai/learn/ai-basics/ai-on-your-own-computer/)  
**Course:** [AI basics](../README.md), lesson 15

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to chat with an AI that works offline and keeps your words at home.

**Have ready:** a Mac with an M1 chip or newer, or a Windows PC, with 16 GB of memory if you can, and 10 to 20 GB of free space.

## Is it worth it?

Yes, if you have private papers, a bad connection or don't want another bill. It's free and nothing you type leaves your computer. The price is quality: a model that fits on a laptop is weaker than the newest ChatGPT, Claude or Gemini. The sizes below are our rule of thumb.

| Your computer | Start with | Download |
| --- | --- | --- |
| 8 GB of memory | Gemma 4 E2B. It may be tight | 5 to 8 GB |
| 16 GB | Gemma 4 E4B | 7 to 10 GB |
| 24 GB or more | Gemma 4 12B | About 8 GB |
| An Intel Mac | LM Studio doesn't run on it | None |

## Steps

1. **Check your memory.** On a Mac, open the Apple menu, **About This Mac**. On Windows, open **Settings**, **System**, **About**.
2. **Install LM Studio.** Get it only from [lmstudio.ai](https://lmstudio.ai). It's free at home and at work.
3. **Find a model.** Open the search with **Command**, **Shift**, **M** on a Mac or **Ctrl**, **Shift**, **M** on a PC. Type "Gemma".
4. **Download the size it suggests.** LM Studio suggests one that suits your computer. Compare it with the table above.
5. **Load it and say hello.** In the **Chat** tab, choose the model at the top, then type.
6. **Turn off your Wi-Fi and ask again.** If it still answers, it runs on your computer.

## Prompt: A first job for a small model

Small models do best with one clear job and the text right there. Paste it into LM Studio.

```text
Use only the text below. Don't add anything from memory.

1. Sum it up in five short lines.
2. List every date, name and amount you find.
3. List anything I have to do, with the deadline.

If something isn't in the text, write "not in the text".

Text:
[paste one or two pages]
```

## How to tell it worked

- It answers with the Wi-Fi off.
- Names and amounts match your page.
- Your computer stays usable while it writes.

## If you get stuck

Very slow, or the computer freezes? Unload the model, close your browser and try the next size down.

## More, when you need it

### What is it good and bad at?

| Good | Leave it to a bigger AI |
| --- | --- |
| Summing up a letter or contract you won't upload | Facts and news. It doesn't know what happened lately |
| Rewriting and sorting text | Long, hard reasoning |
| Work on a plane or with no signal | Big spreadsheets and whole books |

### Is it really private?

LM Studio says that what you type and the documents you add stay on your computer. It needs the internet to search for models, download them and update itself. Your computer still has to be safe: use a password and lock the screen.

### Can it read my files?

Yes. You can attach a document in the chat, and it's read on your computer. Start with one short file, and check the answer against it.

### What about Ollama?

It does the same job and suits people who like typed commands or want to link a local model to other apps. Its menu also has models marked **cloud**. Those run on Ollama's computers, so they aren't private in the same way.

### Does this replace my ChatGPT or Claude plan?

For most people, no. Use it beside one. [What AI plans cost](https://automationsquad.ai/learn/ai-basics/what-ai-plans-cost/) shows what the free plans give you, which may be enough.

## Sources

- LM Studio: Get started: https://lmstudio.ai/docs/basics
- LM Studio: System requirements: https://www.lmstudio.ai/docs/system-requirements
- LM Studio: Offline use: https://lmstudio.ai/docs/app/offline
- LM Studio: Free for work: https://www.lmstudio.ai/blog/free-for-work
- Google: Run Gemma with LM Studio: https://ai.google.dev/gemma/docs/integrations/lmstudio
- Ollama: Gemma 4 sizes: https://ollama.com/library/gemma4

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. Facts checked December 26, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-basics/ai-on-your-own-computer/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

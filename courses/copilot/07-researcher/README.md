# Research a question with Copilot

**Lesson page:** [automationsquad.ai/learn/copilot/researcher/](https://automationsquad.ai/learn/copilot/researcher/)  
**Course:** [Microsoft Copilot](../README.md), lesson 7

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to get a report with sources from the web and your own work files, and check it before you share it.

**Have ready:** a work account with a Microsoft 365 Copilot license, and one question that would take you an hour.

## Chat is quick. Researcher is thorough.

Researcher spends longer, reads more and writes a report with its sources. It can use the web and the work files, emails and meetings you already have access to.

| You need | Use |
| --- | --- |
| A summary of one email thread | Copilot chat |
| A short reply | Copilot chat |
| An answer that sits in many files | Researcher |
| A comparison with sources for your boss | Researcher |

## Steps

1. **Open Researcher.** In the Copilot app, look under **Agents**. It's on phones too.
2. **Choose where it may look.** Work, the web or both. Choose one if you can. The report gets sharper.
3. **Ask one real question.** "Should we renew with [supplier]?" works better than "tell me about [supplier]".
4. **Answer its questions.** It may ask you something first. Your answer decides what it looks for.
5. **Open three sources.** Pick the claims that matter most. Does the page or file say that?
6. **Cut it down.** Ask for one page before you send it to anyone.

## Prompt: A report you can check

Open Researcher first. Fill in the brackets.

```text
Question: [should we renew our contract with X?]
Who reads it: [my manager], who has [5 minutes].
Use: [my emails and files from the last 12 months] and [the supplier's own website].
Give me:
1. Your answer in two sentences
2. The three facts it rests on, each with a link and the date of the source
3. What speaks against it
4. What you couldn't find
Keep what our files say apart from what the web says.
If two sources disagree, show both. Don't pick one quietly.
At most one page.
```

## How to tell it worked

- Each key fact has a link that opens.
- Three of them say what the report says.
- It tells you what it couldn't find.

## If you get stuck

Can't find Researcher? Your license may not include it, or your IT team switched it off. Only they can change that.

## More, when you need it

### Can it see files I shouldn't see?

It uses your own access rights. If you can open a file, Researcher can read it. Microsoft says your work data isn't used to train it.

### Why does it miss recent news?

Your company may have web search switched off. Then it only knows the web up to 2024, Microsoft says, plus your own files. Ask it: "Did you search the web for this?"

### Can I block a website from its sources?

No. Web search is either on or off for the whole company. In your prompt you can name the sites you trust, and then check the links.

### Can I choose the AI model?

Yes, at the top right inside Researcher. Claude can be one of the choices if your company allows it. If you call it from a normal chat with @Researcher, it picks for you.

### What is Computer Use in Researcher?

It lets Researcher open websites in a safe computer in the cloud, including pages you have to click through. Your admin decides who gets it, and which sites it may visit.

### I don't have a work license

[ChatGPT's deep research](https://automationsquad.ai/learn/chatgpt/deep-research/) does the same kind of job on the web. For your own files, [NotebookLM](https://automationsquad.ai/learn/gemini/notebooklm/) is a good free start.

## Sources

- Microsoft: Researcher agent: https://learn.microsoft.com/en-us/copilot/manage/researcher-agent
- Microsoft: Researcher questions: https://learn.microsoft.com/en-us/copilot/manage/faq-researcher
- Microsoft: Researcher with Computer Use: https://learn.microsoft.com/en-us/copilot/manage/researcher-agent-computer-use

This course was written with AI help, using Claude, which Anthropic makes. Claude models are also one of the choices inside Copilot, so keep that in mind where we compare. The facts come from Microsoft's help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run.

---

This course was written with AI help, using Claude, which Anthropic makes. Claude models are also one of the choices inside Copilot, so keep that in mind where we compare. The facts come from Microsoft's help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/copilot/researcher/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

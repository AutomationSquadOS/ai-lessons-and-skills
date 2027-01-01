# How to use NotebookLM, now Gemini Notebook

**Lesson page:** [automationsquad.ai/learn/gemini/notebooklm/](https://automationsquad.ai/learn/gemini/notebooklm/)  
**Course:** [Gemini](../README.md), lesson 7

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to ask questions of your own documents and see where each answer came from.

**Have ready:** 3 to 10 documents you know well. The free plan covers 100 notebooks with 50 sources each.

## What it is

You add files, and it answers from them with a link to the passage it used. Google renamed NotebookLM to Gemini Notebook on July 16, 2026. Use it to question a set of documents.

| Personal plan | Price a month | Notebooks | Sources in each | Use |
| --- | --- | --- | --- | --- |
| Free | $0 | 100 | 50 | Standard |
| Google AI Plus | $4.99 | 200 | 100 | 2× free |
| Google AI Pro | $19.99 | 500 | 300 | 4× free |
| Google AI Ultra 5x | $99.99 | 500 | 500 | 5× Pro |
| Google AI Ultra 20x | $199.99 | 500 | 600 | 20× Pro |

## Steps

1. **Open it.** Go to [notebook.google.com](https://notebook.google.com) on a computer and sign in.
2. **Make a notebook.** Choose **Create new notebook** and add your files. Use Drive for anything that will change, because uploads are copies.
3. **Set the rules.** Click **Configure Chat**, choose **Custom**, and paste the text below.
4. **Ask something you know the answer to.** Point at a citation to read the quote.
5. **Save what is good.** Choose **Save to note**.
6. **Make one thing.** In the **Studio** panel, start with a report. It uses far less allowance than audio.

## Prompt: Rules for your notebook

They are meant to reduce made-up answers and can't rule them out.

```text
Answer only from the sources in this notebook. Do not search the web.
Give a citation for every fact.
If the sources do not say, reply "Not in the sources" and tell me what document would help.
If two sources disagree, show both, with their dates.
Use plain words and short answers.
```

## How to tell it worked

- Every fact has a citation, and the quote says the same thing.
- A question your files can't answer gets "Not in the sources".
- You read the sentence before and after one quote.

## If you get stuck

It says it can't answer? Name the document and ask something narrower.

## More, when you need it

### How do I make a podcast from my files?

In **Studio**, choose **Audio Overview**, pick a format and paste a brief like this. Listen to all of it before you share it.

| Format | What you hear | Use it for |
| --- | --- | --- |
| Deep Dive | Two AI hosts talking it through | Learning a topic on a drive or walk |
| Brief | One speaker, under two minutes | The main points of one document |
| Immersive | Several speakers, music and sound effects | A show-style version. Adults only, and still rolling out |

```text
Make this for [new staff / a client / me].
Cover only these three points: [one], [two], [three].
Explain any trade term the first time.
Say when the sources disagree or leave something out.
Skip small talk and jokes. End with the one thing to do next.
```

### What else can it make?

| Output | Best use | Take it out as | Watch for |
| --- | --- | --- | --- |
| Video Overview | Explaining one idea. Short is about 60 seconds | Video file or link | It can take over 30 minutes. Cinematic is English and adults only |
| Slide deck | A first draft for a meeting | PDF or PowerPoint | Over 18 only. Each revision makes a new deck and doesn't recheck your sources |
| Report, including study guides | A written summary to edit | Google Docs | The exported copy doesn't update |
| Data table | Comparing quotes, papers or contracts | Google Sheets | Check each cell against its source |
| Mind map | Seeing what a pile of files covers | Not confirmed | It shows topics, so it is weak proof of any fact |
| Flashcards and quizzes | Training staff or studying | Not confirmed | A wrong answer key teaches the wrong thing |
| Infographic | A one-page handout | Download from the three dots | Read every word and number in the picture |

### What can I add as a source?

Each source can hold up to 500,000 words, or 200 MB if you upload it.

| Source | What gets read | The catch |
| --- | --- | --- |
| PDF, Word, PowerPoint, text, CSV, ePub | The file you upload | Copy-protected PDFs fail |
| Google Docs and Sheets | All tabs, as one source | Comments and footnotes are left out. Sheets stop at 100,000 tokens (word pieces) |
| Google Slides | Up to 100 slides | Split a longer deck |
| Web page | The text of that one page | No pictures, linked pages or paywalled pages |
| YouTube video | The captions only | It must be public. A video under 72 hours old may fail |
| Audio, such as MP3 or WAV | A written copy of the speech | Get consent before you record people |
| Images | Common types, including JPG, PNG and HEIC | Google says some kinds work less well |

### Find the gaps in a staff handbook

Add your policies and checklists first.

```text
List ten questions a new employee would ask that these documents do not answer.
Then list any two rules that contradict each other, with a citation for each.
```

### Get a one-page brief before a client call

Keep one notebook for each client.

```text
From these files only, give me a one-page brief before my call with this client.
What we agreed, with dates. What we still owe them. What they still owe us.
Any open question or complaint. Cite the document for each line.
```

### Is it private?

On a personal account, Google says your files are not used directly to train its main AI models unless you send feedback. Don't press the thumbs on a personal account.

| What | Personal account | Business plans, Starter and up |
| --- | --- | --- |
| You press thumbs up or down | Google collects the chat and your sources. Trained people may read them | No human review |
| How long feedback is kept | Up to 3 years, separated from your account | Not stated on this page |
| Used to train AI | Only through feedback | No |
| Chatting with the notebook in the Gemini app | The Gemini app's own rules apply | Ask your admin |

### How do I share one safely?

Choose **Share** and add people as Viewers. A chat-only link is not a lock: Google says people may still reach the sources. Never put a file in a shared notebook that a viewer shouldn't read.

### Wrong answers and other problems

| Problem | Likely reason | What to do |
| --- | --- | --- |
| It says it can't answer | The answer isn't in your sources, or the question is too broad | Name the document and ask something narrower |
| The answer includes things you didn't add | Chat can now search the web | Turn off web search in chat. Google says it only searches when you ask it to |
| The citation points at a whole file | The source is very short | Read the file. It won't take long |
| A file won't upload | Over 500,000 words, over 200 MB, or copy-protected | Split it, or ask the owner for an open copy |
| A YouTube link fails | Private, no captions, or too new | Wait three days, or choose another video |
| An old fact keeps coming back | The upload is an old copy | Remove it and add the live Drive file |
| A notebook is missing in the Gemini app | It is shared | Open it at notebook.google.com |
| **Generate now** is gone | You are low on allowance | Check **Usage**, wait, or choose **Generate later** |

### Notebook, ChatGPT Projects or Claude Projects?

| What | Gemini Notebook | ChatGPT Projects | Claude Projects |
| --- | --- | --- | --- |
| Free plan | 100 notebooks, 50 sources each | 5 files in each project | Up to 5 projects |
| First paid step | $4.99: 100 sources each | Go, $8: 25 files each | Pro, $20: file count not checked |
| Sharing | Up to 50 people from Gmail | 5 people on Free, 10 on Go and Plus | Needs a Team or Enterprise plan |
| Pick it for | Answers tied to a passage, and audio from your files | A mix of chats, files and drafts for one job | Writing and document work with standing instructions |

## Sources

- Google: NotebookLM is now Gemini Notebook, July 16, 2026: https://blog.google/innovation-and-ai/products/gemini-notebook/notebooklm-gemini-notebook/
- Google: notebooks in the Gemini app: https://support.google.com/gemininotebook/answer/17003757?hl=en
- Google: Gemini Notebook plans: https://support.google.com/notebooklm/answer/16213268?hl=en
- Google: usage limits: https://support.google.com/gemininotebook/answer/17670842?hl=en&co=GENIE.Platform%3DDesktop
- Google: work and school accounts: https://support.google.com/gemininotebook/answer/16337734?hl=en
- Google: sources: https://support.google.com/gemininotebook/answer/16215270?hl=en&co=GENIE.Platform%3DDesktop
- Google: create and share a notebook: https://support.google.com/gemininotebook/answer/16206563?hl=en
- Google: chat and citations: https://support.google.com/gemininotebook/answer/16179559?hl=en
- Google: Audio Overviews: https://support.google.com/gemininotebook/answer/16212820
- Google: Video Overviews: https://support.google.com/gemininotebook/answer/16454555?hl=en
- Google: slide decks: https://support.google.com/gemininotebook/answer/16757456?hl=en
- Google: privacy and terms: https://support.google.com/gemininotebook/answer/17004255?hl=en
- Google: common questions: https://support.google.com/gemininotebook/answer/16269187?hl=en
- Google: quality update, December 9, 2026: https://blog.google/innovation-and-ai/products/gemini-notebook/better-quality-speed-gemini-notebook/
- Google AI plans and prices: https://one.google.com/about/google-ai-plans/
- Google: Gemini subscriptions: https://gemini.google/subscriptions/
- Google: Workspace plans and prices: https://support.google.com/a/answer/15400543
- OpenAI: Projects in ChatGPT: https://help.openai.com/en/articles/10169521-projects-in-chatgpt
- OpenAI: ChatGPT pricing: https://chatgpt.com/pricing/
- Anthropic: Projects: https://support.claude.com/en/articles/9517075-what-are-projects
- Anthropic: Claude pricing: https://claude.com/pricing
- Elephas: measured limits, December 2026 (sells a rival app): https://elephas.app/blog/notebooklm-source-limits
- NotebookTools: list of changes (sells an add-on): https://www.notebooktools.com/blog/notebooklm-updates

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. Facts checked December 26, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/gemini/notebooklm/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

# Getting started with Claude

**Lesson page:** [automationsquad.ai/learn/claude/getting-started/](https://automationsquad.ai/learn/claude/getting-started/)  
**Course:** [Claude](../README.md), lesson 1

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to open the right part of Claude and get one real job done.

**Have ready:** an email address and one real job from this week. The Free plan is enough.

## The short version

Claude is an AI assistant made by Anthropic. You type a request in plain words and it answers, writes, reads your files or makes something. Start with a normal chat at [claude.ai](https://claude.ai), which is free. Most people need only three parts: chat, Projects and connectors.

- **Good for:** writing, editing, long documents, and jobs where you keep giving the same background
- **Skip it if** you mainly want photos or illustrations, need a guaranteed number of messages a day, or are under 18

## Steps

1. **Sign in on a computer.** Go to [claude.ai](https://claude.ai). Projects and settings are easier to set up there than on a phone.
2. **Check three settings.** In **Settings**, **Privacy**, look at **Help improve our AI models**. In **Settings**, **Your Claude**, look at **Generate memory from chats**. Then disconnect any app you don't use.
3. **Do one real job.** Pick an email you owe, a price list to tidy or a page to rewrite. Use the pattern below.
4. **Ask for two changes.** Your second message matters most. Say what is wrong: "Too formal. Cut the second paragraph. Keep the price."
5. **Give it a file.** Click **+**, then **Add files or photos**. Ask for the main points and the page each came from. Open the file and check two of them.
6. **Start a new chat for a new subject.** Long chats use up your limit faster.

## Prompt: Ask so you get something useful

Fill in the lines. This works in any AI.

```text
I need: [the result]
It is for: [who will read or use it]
Facts to use: [names, numbers, dates, or the attached file]
Length and tone: [for example, under 120 words, friendly]
Do not: [one thing to avoid]
If a fact is missing, ask me. Do not guess.
```

## How to tell it worked

- The answer uses your facts and adds none of its own.
- Two points you checked in the file were on the page Claude named.
- You could send the result after one or two changes.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. We haven't run this one in the Claude app yet, so its answer will differ.

```text
Hi Marcus,

Thanks for coming back to us! We really appreciate your continued support. While we don't offer discounts on single pieces, we'd love to offer you free local delivery (a $45 value) on the $640 oak bench if you place your order by January 15. The bench ships in three weeks.

Let me know if you'd like to take advantage of the free delivery offer. We'd be happy to get your order started!
```

## If you get stuck

If a menu in a guide isn't there, Anthropic is moving accounts to a new layout in stages. Look under **Settings**, **Your Claude**, or in the **+** menu.

## More, when you need it

### What are all the names around Claude?

By our count there are 12, and six work on the Free plan.

| Name | What it is | Open it when | Free plan? |
| --- | --- | --- | --- |
| Chat | The normal conversation | You have a question or a one-off task | Yes |
| Projects | A workspace with its own files, instructions and chats | The same job or client keeps coming back | Yes, up to 5 |
| Artifacts | Finished pieces that open beside the chat | You want something to edit, share or export | Yes |
| Connectors | Links to apps such as Gmail or Google Drive | The answer is in your own accounts | Yes, with one custom connector |
| Skills | Saved know-how for one kind of task | You want a task done your way every time | Yes |
| Memory | What Claude keeps about you between chats | You are tired of repeating who you are | Yes, on by default |
| Cowork | Longer, multi-step work | A job takes many steps or many files | No |
| Claude Code | The part for building software | You want an app, a script or a website | No |
| Duet | An agent that checks your apps and messages you first | You want follow-ups and a morning brief | No |
| Claude in Chrome | A browser extension that reads, clicks and types | The job is on a website with no connector | No |
| Microsoft add-ins | Claude inside Excel, PowerPoint, Word and Outlook | The file is already open there | No |
| Google add-ins | Claude inside Docs, Sheets and Slides, in beta | You work in Google's editors | No |

### Can you show me weak and better requests?

We wrote these examples. The businesses are made up.

| Job | Weak request | Better request |
| --- | --- | --- |
| Late invoice | Write a payment reminder | Write a reminder to a regular customer whose $640 invoice is 12 days late. Friendly, under 90 words. Ask for a payment date. Don't mention late fees |
| Slow month | Give me marketing ideas | I run a two-chair barber shop. Tuesdays are empty. Give me five ideas that cost under $50 each and say which one to try first and why |
| Supplier contract | Summarize this | Read the attached contract. List what I must do, the dates, and how I can cancel. Give the page for each. Say “not in the document” if something is missing |

### Did the Claude desktop app check my computer?

Maybe. From December 15 to 27, 2026, Anthropic ran a fraud test inside the Claude desktop app, on fewer than 10% of Free, Pro, Max and Ultra accounts. People found the hidden code, which was named Umber Finch. Anthropic then switched the test off, and says it is deleting the data. It didn't run on Team or Enterprise accounts, or in Claude Code in the terminal.

- **What it collected:** scrambled device and serial numbers, the hardware, security settings, time zone and language, VPN use, and whether the computer was accessed remotely
- **What it didn't, according to Anthropic:** your chats, your documents or anything you typed. Anthropic also admits the code was broader than the test needed
- **What to do:** update the desktop app to 20.3155.2 or later. It updates by itself unless you use Linux or your workplace manages it. Similar code in the phone apps is off too, so take the next app update
- **A file named Umber Finch** doesn't mean your data was collected

### What do the privacy settings do?

The short version is below. [Privacy, signing in and deleting](https://automationsquad.ai/learn/claude/privacy-and-deleting/) has every step, two-step sign-in included.

- A deleted chat leaves Anthropic's back-end storage within 30 days. If training was on, de-identified data may be kept for up to five years
- Deleting a chat doesn't delete the memories made from it. Remove those separately
- An incognito chat skips history, memory and training, but is still kept for 30 days by default

| Setting | Where | What to know |
| --- | --- | --- |
| Model training | **Settings**, **Privacy**, **Help improve our AI models** | On Free, Pro, Max and Ultra it is your choice. Team and Enterprise chats aren't used by default |
| Memory | **Settings**, **Your Claude**, **Generate memory from chats** | On by default for personal plans. Click **Open** to read or delete what it kept |
| Connected apps | **claude.ai/customize/connectors/yours** | Disconnect anything you don't use |

### Did Claude Desktop collect data about my computer?

For some people, yes. From December 15 to 27, 2026, Anthropic ran a fraud prevention test on fewer than 10% of Free, Pro, Max and Ultra accounts. It collected details of the device and network, including whether a VPN was in use. People found it, and The Decoder reported on the criticism.

Anthropic says it didn't read chats, documents or anything you typed, that the code was broader than the test needed, and that it is deleting the data. We can't check that from outside.

**On your phone:** the iPhone and Android apps had code for a similar test. Anthropic says it is off and no longer collecting. An app update will remove the code.

**What to do:** update Claude Desktop. The test is gone from version 20.3155.2 on the normal track. Install the phone update when it arrives.

**Found a file named Umber Finch?** Anthropic says that doesn't mean your data was collected. The app made the file when it asked whether to run the check, before collecting anything.

### Where does Claude go wrong?

- **It can be wrong and sound certain.** Check names, numbers, dates and links before you send anything
- **It makes no photos.** It can draw charts and diagrams, and read pictures you upload
- **It may say it sent an email when it didn't.** Anthropic has a help page about this. Look in your Sent folder
- **Limits can feel tight.** In March 2026, TechRadar reported that people arriving from ChatGPT were surprised by how soon they ran out

### How do I fix common problems?

For error messages, sign-in trouble or an outage, go to [Claude isn't working](https://automationsquad.ai/learn/claude/not-working/).

| What you see | Likely reason | Try this |
| --- | --- | --- |
| You hit a limit | A long chat, big files or a heavy model | Wait for the reset. Then start a new chat, with only the files you need |
| An Excel file won't upload | File creation is off | Turn on **Create and edit files** under **Settings**, **Capabilities** |
| “Uploaded file is too large” | The PDF has more than 1,000 pages, or the file is over the size limit | Split it, and upload the part you need |
| No artifact appears | The same setting is off, or the answer is short | Turn it on, then say “Make this an artifact” |
| It ignores your price list | The file isn't in this Project | Check you started the chat inside the Project |
| A menu in a guide isn't there | Anthropic is moving accounts to a new layout in stages | Look under **Settings**, **Your Claude**, or the **+** menu |
| An incognito chat won't make a file | Files are off there in the new layout | Use a normal chat with **Memory** turned off in the **+** menu |

### I'm coming from ChatGPT. What changes?

You can bring over what ChatGPT remembers about you. You can't import your old chats. On a computer, open **Settings**, **Your Claude**, then **Import**, and follow the steps. Anthropic calls this experimental, so read the result afterwards.

| In ChatGPT | Closest in Claude | The difference |
| --- | --- | --- |
| Projects | Projects | Five on Claude's Free plan |
| Custom GPTs, retired December 11 | A Project with instructions, or a skill | Copy your old instructions across by hand |
| Plugins | Connectors and skills | Sign in to each app again |
| Deep research | Research | Paid plans only in Claude |
| Dots | Duet | Not on plans billed in the EEA, UK or Switzerland |
| Codex | Claude Code | Paid plans only in Claude |
| Image maker | None | Keep ChatGPT for pictures |

### Web, computer app or phone?

- **Web:** the best place to start, with nothing to install
- **Computer app:** Mac, Windows, and Linux in beta. Install it when you want Claude to work in folders on your computer. That needs a paid plan
- **Phone:** good for photos, voice and quick questions. Your chats follow your account

## Sources

- Anthropic: Removing a fraud prevention test: https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test
- The Decoder: Hidden data collection in Claude apps: https://the-decoder.com/anthropic-faces-criticism-over-hidden-data-collection-in-claude-apps/
- Anthropic: Get started with Claude: https://support.claude.com/en/articles/8114491-get-started-with-claude
- Anthropic: plans and prices: https://claude.com/pricing
- Anthropic: Cowork and chat are one Claude: https://support.claude.com/en/articles/16761823-claude-cowork-and-chat-are-one-claude
- Anthropic: What are skills?: https://support.claude.com/en/articles/12512176-what-are-skills
- Anthropic: Chat search and memory: https://support.claude.com/en/articles/11817273-use-claude-s-chat-search-and-memory-to-build-on-previous-context
- Anthropic: Import and export memory: https://support.claude.com/en/articles/12123587-import-and-export-your-memory-from-claude
- Anthropic: Incognito chats: https://support.claude.com/en/articles/12260368-use-incognito-chats
- Anthropic: Model training: https://privacy.claude.com/en/articles/10023580-is-my-data-used-for-model-training
- Anthropic: How long data is stored: https://privacy.claude.com/en/articles/10023548-how-long-do-you-store-my-data
- Anthropic: Removing a fraud prevention test from Claude: https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude
- The Decoder: Anthropic apologizes for collecting device data: https://the-decoder.com/anthropic-apologizes-for-secretly-collecting-claude-users-device-data-and-says-its-deleting-it/
- Anthropic: Can Claude produce images?: https://support.claude.com/en/articles/9002504-can-claude-produce-images
- Anthropic: Install Claude Desktop: https://support.claude.com/en/articles/10065433-install-claude-desktop
- OpenAI: Custom GPT retirement: https://help.openai.com/en/articles/20001519-custom-gpt-retirement-and-migration-faq
- TechRadar: ChatGPT users moving to Claude: https://www.techradar.com/ai-platforms-assistants/claude/chatgpt-users-are-flocking-to-claude-then-realizing-they-cant-use-it-the-same-way-for-new-users-its-a-shock

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. Facts checked December 25, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/claude/getting-started/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

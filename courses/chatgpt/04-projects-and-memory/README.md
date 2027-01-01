# ChatGPT Projects and memory

**Lesson page:** [automationsquad.ai/learn/chatgpt/projects-and-memory/](https://automationsquad.ai/learn/chatgpt/projects-and-memory/)  
**Course:** [ChatGPT](../README.md), lesson 4

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to keep each client or job in its own place, without details leaking between them.

**Have ready:** one client or job, and the files you use for it. Projects work on every plan.

## The choice that matters

A Project holds the chats, files and instructions for one job. On most plans, its chats can draw on your other chats, and the other way round. Choose **Project-only memory** for clients, staff matters and anything private.

| Plan | Files in each | People in a shared one |
| --- | --- | --- |
| Free | 5 | 5 |
| Go | 25 | 10 |
| Plus | 25 | 10 |
| Business | 40 | 100 |
| Pro | 40 | 100 |

## Steps

1. **Create it.** Point at **Projects** in the sidebar and click **+**. On a phone, tap **+**.
2. **Choose the memory first.** Open **•••**, **Project settings**, **Memory**. Pick **Project-only memory** and save.
3. **Paste the instructions.** They go in the **Instructions** field in the same settings.
4. **Add a few clear files.** Up to 10 at a time. Give each a name with a date.
5. **Start a chat inside the Project.** A chat started outside won't follow its rules.
6. **Test it.** Ask three questions you can answer, and one the files can't.

## Prompt: Instructions for one client

Change the parts in brackets, then paste it into the Project's instructions.

```text
This project is for one client: [client name], a [type of business] in [place].

- Take facts about the client only from this project's files and chats.
- After each price, date or promise, name the file it came from.
- If the answer isn't there, write "Not in the project" and ask me. Don't fill the gap.
- If two files disagree, show me both and ask which is right.
- Write in plain, friendly English. Keep emails under 120 words.
- Mark anything I should check before sending with [CHECK].
```

## How to tell it worked

- It names the file each fact came from.
- For the question the files can't answer, it says "Not in the project".
- Another client's details never show up.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. It ran in one chat with two short files pasted in, not in a saved Project.

```text
We asked: what's the budget, when do they want it live, and who pays for hosting?

- Budget: $2,400 (notes-dec-10.txt) vs. $2,600 (proposal-v2.txt) [CHECK]
- Live by: February 1, 2027 (notes-dec-10.txt)
- Who pays for hosting: Not in the project. Hosting is not included in the proposal. [CHECK] (proposal-v2.txt)

Then it asked which budget is correct, and who will pay for hosting.
```

## If you get stuck

It answers without your files? Name the file, ask for the exact line, and say "use only this file".

## More, when you need it

### Instructions for a weekly report

```text
Each week I attach a new file and you write a one-page report for [who reads it].

- Use the newest file I attach. Tell me its name and the dates it covers before you start.
- Order: the main result in one sentence, three numbers that changed, one problem, one next step.
- Compare with last week only if last week's report is in this project.
- Show how you worked out any total or percentage.
- If a number is missing or looks wrong, stop and ask me.
```

### Instructions for staff questions

```text
Answer staff questions using only the files in this project.

- Start with the answer in one or two sentences.
- Then name the file and section it came from.
- If the files don't cover it, say "That isn't in our files. Ask [name]."
- Don't give legal, medical or tax advice. Send those questions to [name].
- Don't guess about pay, leave or safety rules.
```

### What can cross between chats?

| Can it be used? | Default, most plans | Default, Enterprise and Edu | Project-only | Shared project |
| --- | --- | --- | --- | --- |
| Other chats in the same project | Yes | Yes | Yes | Yes, everyone's |
| Your saved memories, inside the project | Yes | Yes | No | No |
| Your chats outside, inside the project | Yes | No | No | No |
| This project's chats, outside it | Yes | No | No | No |

### How do I clear what ChatGPT remembers?

Delete the saved memory and the chat where you first shared it. OpenAI says to do both, because they are stored separately. Look in **Settings**, **Personalization**, **Memory**.

| Control | What it does | What stays |
| --- | --- | --- |
| Don't mention this again | Makes it come up less | The information itself |
| Delete one saved memory | Stops it shaping future chats | The old chat that mentions it |
| Delete a chat | Removes that conversation | A memory saved from it, and files in Library or Space |
| Reference chat history, off | What it learned from past chats is set to be deleted within 30 days | Your chats and saved memories |
| Memory, off | Stops using memory in your chats | Your chats. Turn it on again and it may learn from them again |
| Delete and turn off memory | Deletes what the summary shows and turns memory off | Your chats |

### How do I share a Project safely?

Choose **Share**, keep it on **Only those invited**, and give **Chat access** first. Everyone you invite can see the old chats. A shared Project becomes project-only and stays that way.

| What they can do | Chat access | Edit access | Owner |
| --- | --- | --- | --- |
| See the chats, files and instructions | Yes | Yes | Yes |
| Download the files | Yes | Yes | Yes |
| Change files and instructions | No | Yes | Yes |
| Invite people | No | Yes | Yes |
| Remove people or delete the project | No | No | Yes |

### Which files work best?

| What you have | What to do | Why |
| --- | --- | --- |
| A PDF with charts or photos | Attach it to the chat when you ask about them | In project files, pictures inside a document may be left out |
| A Google Doc | Paste its Drive link, or export it as PDF or Word | A .gdoc file can't be uploaded |
| A Slack channel or Drive folder | **Add sources**, then paste the link | Links have their own limit. OpenAI doesn't give the number |
| A good answer from a chat | Open the reply's menu and choose **Add to project sources** | Later chats can use it |
| A new version of an old file | Delete the old one, then add the new one | **Upload anyway** adds a second file with the same name |

### Fix common problems

| What you see | Likely reason | Try this |
| --- | --- | --- |
| It answers without your files | The question didn't point to them | Name the file, ask for the exact line, and say “use only this file” |
| It can't read a scanned PDF | The page is a picture, with no text to read | Convert it to text first, or attach it to the chat |
| It misses a chart | Pictures in project files may be skipped | Attach the PDF or a screenshot to the chat |
| It uses an old price | Two versions of a file, or an old saved reply | Delete the old source and start a new chat |
| It ignores your instructions | The chat is outside the project, or the rules are too long | Start a new chat inside it. Put the rule that matters most first |
| It mentions another client | Both projects use default memory | Switch each to **Project-only memory**, then wait a few hours |
| A scheduled task can't find a file | Tasks made in a project can't open its files | Write the facts into the task |
| No “Move to project” on a chat | It began with a custom GPT, or it's temporary | Save a temporary chat first. Otherwise start again in the project |
| A chat left the project | Locking a chat takes it out | Look in your locked chats |
| The whole project is gone | Wrong account, or the owner removed you or deleted it | Check your account and workspace, then OpenAI's status page |

### ChatGPT Projects or Claude Projects?

ChatGPT gives Free users unlimited Projects and lets every plan share them. Claude's Free plan stops at five. Claude's newer projects can run work side by side and [message each other](https://automationsquad.ai/learn/claude/projects-that-message/).

## Sources

- OpenAI: Projects in ChatGPT: https://help.openai.com/en/articles/10169521-projects-in-chatgpt
- OpenAI: Memory in ChatGPT: https://help.openai.com/en/articles/8590148-memory-in-chatgpt
- OpenAI: Uploading files: https://help.openai.com/en/articles/8555545-uploading-files-audio-and-videos-to-chatgpt
- OpenAI: Scheduled tasks: https://help.openai.com/en/articles/10291617-scheduled-tasks-in-chatgpt
- OpenAI: Data controls: https://help.openai.com/en/articles/7730893-data-controls-in-chatgpt
- OpenAI: ChatGPT release notes: https://help.openai.com/en/articles/6825453-chatgpt-release-notes
- OpenAI: Custom GPT retirement: https://help.openai.com/en/articles/20001519-custom-gpt-retirement-and-migration-faq
- OpenAI: Projects and chats: https://learn.chatgpt.com/docs/projects
- OpenAI: Memories in Codex: https://learn.chatgpt.com/docs/customization/memories
- ChatGPT: plans and prices: https://chatgpt.com/pricing/
- OpenAI: Business pricing: https://openai.com/business/pricing/
- Anthropic: What are projects?: https://support.claude.com/en/articles/9517075-what-are-projects
- OpenAI forum: project files not read: https://community.openai.com/t/when-the-model-fails-to-read-project-files-astra-6-3/1446895
- OpenAI forum: saved project files missing: https://community.openai.com/t/critical-previously-saved-project-sources-and-generated-documents-inaccessible-following-chat-work-and-space-migration/1446682
- GPTPrompts: projects not reading files: https://gptprompts.ai/ai-errors-and-fixes/chatgpt-projects-not-reading-files

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. Facts checked December 26, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/chatgpt/projects-and-memory/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

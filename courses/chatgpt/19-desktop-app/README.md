# The ChatGPT app on your computer

**Lesson page:** [automationsquad.ai/learn/chatgpt/desktop-app/](https://automationsquad.ai/learn/chatgpt/desktop-app/)  
**Course:** [ChatGPT](../README.md), lesson 19

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to ask about the window in front of you without copying anything, and choose what ChatGPT may touch.

**Have ready:** a computer with Mac, Windows or Linux, and your ChatGPT sign-in. The pages we checked don't say which plans get every part, so go by what you see in your app.

## What the app adds to the website

The website sees only what you upload. The app can work with a folder, a window or a program, once you allow it. Start at the top of this table and stop where you're comfortable.

| Step | ChatGPT can | Works on |
| --- | --- | --- |
| **Appshot** | Look at one window, once | Mac, Windows |
| **A folder or project** | Read and change the files in it | Mac, Windows, Linux |
| **Browser extension** | Use sites you're signed in to | Chrome, Edge, Brave, Opera, Vivaldi |
| **Computer Use** | Click and type in other programs | Mac, Windows, in supported regions |

## Steps

1. **Install it from OpenAI.** Get it from [OpenAI's app page](https://learn.chatgpt.com/docs/app), then sign in with the account you already use.
2. **Open the window you have a question about.** Pick something harmless first, such as an error message or a public report.
3. **Take an Appshot.** Press both **Command** keys on a Mac, or both **Alt** keys on Windows. The window lands in a chat as a picture, with its text.
4. **Allow the Mac permissions once.** A Mac asks for **Screen & System Audio Recording** and **Accessibility**. Without them, Appshots can't see the window.
5. **Ask your question.** Use the prompt below. Look at what was attached before you press send.

## Prompt: Explain the window I just sent

Take an Appshot first, then paste this into the same chat.

```text
Look at the window I sent.
1. Tell me what I am looking at, in two sentences.
2. If there is an error or a warning, say what it means and the safest first thing to try.
3. List anything you can't read or that seems cut off.
Use only what is in the window. If you add something you know from elsewhere, mark it "not from the window".
```

## How to tell it worked

- It names something that is only in that window.
- It tells you which parts it couldn't read.
- Nothing on your computer changed. An Appshot only looks.

## If you get stuck

The keys do nothing? Click the window first so it is in front. On a Mac, open **Privacy & Security**, check both permissions for **Codex Computer Use**, then restart ChatGPT.

## More, when you need it

### What exactly does an Appshot send?

A picture of the front window and the text the program shares, which can include text you'd have to scroll to. So a long page may send more than you see. In Google Docs, Gmail, Sheets and Slides it may send only the visible part.

Close anything private first. It goes into a new chat, or into your last one if you used that within 60 seconds.

### How do I add my browser?

- In the app, open **Settings**, then **Computer Use**, and pick your browser
- Choose **Install**, and add the ChatGPT extension from the store page that opens
- Go back to the app and check that the browser now shows **Manage**
- In a chat, type **@** and pick the browser
- In every one except Opera you can also open ChatGPT beside a page, and ask about it or a YouTube video with captions

### Which website permission should I pick?

| Button | What it means | Our advice |
| --- | --- | --- |
| **Allow once** | This one time | Use this by default |
| **Allow for this site** | It won't ask again there | Fine for sites with nothing private |
| **Allow for all sites** | It never asks | Leave it. OpenAI marks it as a higher risk |
| **Decline** | It can't use the site | Banks, health, anything at work you're unsure of |

### Can it use my other programs?

Yes, with Computer Use. Turn on **Any App** in **Settings**, **Computer Use**, choose a thinking level above Instant and mention **@Computer** or the program. It asks for each program. On Windows it takes over your mouse while it works.

It can't run terminal programs, control ChatGPT itself, or approve an administrator password. Stay at the computer when a job comes near a payment or a password. What it does on a site where you're signed in counts as you.

```text
@[Notes] In the note called [Trip list], sort the items into three groups: buy, pack, book.
Keep my words. Don't delete an item.
Don't open any other app.
Stop and tell me when you're done.
```

### Is this the same as Skydive?

No. [Skydive](https://automationsquad.ai/learn/chatgpt/skydive/) works with you live, by voice or typing, and only some plans have it. Computer Use works on a job from a normal chat.

### Chat, Work or Codex?

Use a normal chat for questions. If you see **Work**, choose it when you want a finished file. **Codex** is for code. [ChatGPT for work](https://automationsquad.ai/learn/chatgpt/chatgpt-for-work/) shows how to hand over a whole job, and when the computer has to stay on.

### Did the app send my code to OpenAI with sharing turned off?

If you used it in a folder tracked by Git, a tool programmers use to record changes, it may have. Testers found that the app sent unsaved code changes and new files from those folders to OpenAI, even with analytics and model training switched off. Normal chats weren't part of it.

OpenAI confirmed it, switched the feature off and says its servers now throw that data away. It also says the data wasn't used for training if you had turned training off. You don't have to change a setting.

Our advice: if a password or key sat in one of those folders in a file Git wasn't told to ignore, replace it with a new one.

### How do I take a permission back?

- **A website:** **Settings**, **Computer Use**, **Manage** next to the browser, then remove it or block it
- **A program:** remove it from the always-allowed list under **Computer Use**
- **Everything:** turn **Any App** off, and remove the extension from your browser
- **On a Mac:** the switches in **Privacy & Security** cut off screen access too

## Sources

- OpenAI docs: ChatGPT desktop app: https://learn.chatgpt.com/docs/app
- OpenAI docs: Appshots: https://learn.chatgpt.com/docs/appshots
- OpenAI docs: Browser extension: https://learn.chatgpt.com/docs/chrome-extension
- OpenAI docs: Computer Use: https://learn.chatgpt.com/docs/computer-use
- The Decoder: OpenAI's desktop app sent local code: https://the-decoder.com/openais-desktop-app-kept-sending-local-code-to-its-servers-despite-privacy-opt-outs/
- GitHub: the bug report: https://github.com/openai/codex/issues/71902

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. Facts checked December 26, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/chatgpt/desktop-app/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

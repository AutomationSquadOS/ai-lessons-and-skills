# Gemini in Gmail, Docs, Sheets and Chrome

**Lesson page:** [automationsquad.ai/learn/gemini/gmail-docs-sheets/](https://automationsquad.ai/learn/gemini/gmail-docs-sheets/)  
**Course:** [Gemini](../README.md), lesson 4

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to ask Gemini about your own mail and files, without letting it change anything.

**Have ready:** a Google account with some real email. A free account works for the prompt below.

## What you get in Gmail

By our count, a free personal account gets three of Google's nine Gmail features in the US, and one elsewhere.

| Feature | What it does | Who gets it |
| --- | --- | --- |
| Conversation summary | Sums up a long thread at the top | Everyone, including free |
| Help me write | Drafts an email or rewrites yours | Free in the US. Paid plans everywhere |
| Suggested Replies | Offers replies under a thread | Free in the US. Paid plans everywhere |
| Answers in search | Answers a question from your own mail | Paid and work plans, with country limits |
| AI Inbox | Lists what needs you first | Paid and work plans, US, English |
| Proofread | Suggests clearer wording | Paid and work plans, English, on the web |
| Gmail Live | You talk to your inbox out loud | Personal paid plans, English, phone app |
| Help me schedule | Offers meeting times in an email | Work plans, US, English, on the web |
| Summarize and draft on request | You ask Gemini about your mail | Work plans |

## Steps

1. **Connect Google Workspace.** Do it in the Gemini app, under connected apps. It covers Gmail, Calendar and Drive, and needs **Gemini History** switched on.
2. **Paste the prompt below.** Pick a person or company you know well.
3. **Open two of the emails it used.** A summary can miss the one line that mattered.
4. **Ask for a draft.** Ask for a reply to one message, and read it before you send it.
5. **Disconnect it if you stop using it.** Removing an app doesn't delete what is already in your Gemini History.

## Prompt: Ask your inbox what you owe

It only reads.

```text
Look in my Gmail for messages from [name or company] in the last [30] days.
List what they asked for, any dates, and anything I still owe them.
Give the date and subject line of each email you used.
Do not send, change or delete anything.
```

## How to tell it worked

- Each item has the date and subject line of an email you can open.
- Nothing was sent, moved or deleted.
- It found the one thing you already knew you owed.

## If you get stuck

It says it can't see your mail? Check that History is on and that you connected the right account.

## More, when you need it

### How do I use it in Docs?

Open a document on a computer and click **Ask Gemini** at the top right. The side chat disappears if you refresh, so insert what you want to keep. It won't look things up online unless you add "Use Google Search".

### How do I use it in Sheets?

Ask it to explain a formula before you let it change one, and work on a copy.

### Can it take notes in Meet?

On Pro, Ultra, Business Standard and up. Personal plans get it in select countries. Tell people first, because some places require their consent.

### What does it see in Chrome?

The page you have open, and up to 10 tabs that you add. Close your bank page before you ask. The version that clicks around for you, auto browse, is for paid plans in the US and India only.

### Can Chrome repeat a job for me?

Yes, on a computer, where Gemini in Chrome is available. A saved job is called a skill. Open Gemini in Chrome, say what you want done, and ask it to make a skill. Type / to run it.

You can add a file to a skill, such as a checklist or your family's food restrictions. Gemini may also use a skill by itself when it fits the page. To stop that, open Chrome's three-dot menu, then **Extensions and skills**, **Manage skills**, and turn off automatic use for that skill.

```text
Help me make a skill called "Compare these".
When I run it, look at the tabs I added and make one table:
name, price with delivery, return rule, and one drawback.
Use only what the pages say. If something is missing, write "not shown".
My budget is [amount]. Mark anything over it.
Don't add anything to a cart.
```

### Which plan do I need for each app?

| Where | Free | AI Plus | AI Pro and Ultra | Work plans |
| --- | --- | --- | --- | --- |
| Gemini app | Yes | Yes, 2× the free limits | Yes, 4× or more | Yes, limited on Starter |
| Gmail: summaries of long threads | Yes | Yes | Yes | Yes, on eligible plans |
| Gmail: Help me write, suggested replies | US only | Yes | Yes | Yes, on eligible plans |
| Gmail: answers in search | No | Yes, but not in the EEA, UK, Switzerland or Japan | Same as Plus | Same, on eligible plans |
| Gmail: AI Inbox | No | US, English | US, English | US, English, on eligible plans |
| Docs, Sheets, Slides and Drive | No | Check. Google lists these under Pro | Yes | Standard and up |
| Meet: notes | No | Not confirmed | Yes, in some countries | Standard and up |
| Chrome: ask about a page | Yes, in supported countries | Yes | Yes | If an admin allows it |
| Chrome: browse for you | No | US and India | US and India | Not confirmed |
| Images | Yes | Yes | Yes | Not confirmed |
| Video | No | Yes | Yes | Not confirmed |

### How do I turn it off in Gmail?

On a computer, open the gear, **See all settings**, **General**, **Manage Workspace smart feature settings**. Turn off **Smart features in Google Workspace** and save. You also lose flight and booking events in Calendar.

## Sources

- Google: Gemini features in Gmail: https://support.google.com/mail/answer/16831098
- Google: smart features and controls: https://support.google.com/mail/answer/15604322
- Google: Gemini in Docs: https://support.google.com/docs/answer/14206696?hl=en
- Google: Gemini in Chrome: https://support.google.com/chrome/answer/16283624?hl=en-en&co=GENIE.Platform%3DDesktop
- Google: three updates to skills in Chrome, December 10, 2026: https://blog.google/products-and-platforms/products/chrome/gemini-chrome-skills-update/
- Google AI plans and prices: https://one.google.com/about/google-ai-plans/
- Google: connected apps by country: https://support.google.com/gemini/table/17434654?hl=en
- Google: notes in Meet for Pro and Ultra: https://blog.google/products-and-platforms/products/workspace/take-notes-for-me/

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. Facts checked December 26, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/gemini/gmail-docs-sheets/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

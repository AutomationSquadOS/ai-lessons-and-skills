# Set up your first bot

**Lesson page:** [automationsquad.ai/learn/grok-bot/set-up-your-first-bot/](https://automationsquad.ai/learn/grok-bot/set-up-your-first-bot/)  
**Course:** [Grok Bot](../README.md), lesson 3

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to install Grok Bot and get one small, safe job done.

**Have ready:** a plan that includes Grok Bot, a Mac, Windows or Linux computer, and a Gmail account.

## Rule first, mail second

Once Gmail is connected, a bot can search, read, draft, send and label mail. So add the safety rule before you connect it, and start with a job that only reads.

## Steps

1. **Install the desktop app.** Get it from [grok.com/product/bot](https://grok.com/product/bot).
2. **Sign in through your browser.** Already on SuperGrok or X Premium+? Choose **Link Grok Account** instead.
3. **Open the bot the app made for you.** It is called Grok Bot. If the app asks for a primary bot, choose this one.
4. **Add the safety rule.** Go to **Settings**, **General**, **Auto-review**. Add an **Ask first** rule for sending any message.
5. **Connect Gmail.** Open **Connect apps**, search for Gmail and sign in on the page that opens. It then shows under **Installed**.
6. **Give it the job below.** If the list is off, tell the bot what it got wrong and ask again.

## Prompt: Find the emails that need a reply

It only reads, so nothing in your inbox changes. In Claude, connect Gmail first.

```text
Check the last 20 emails in my Gmail inbox. List every message that needs a reply from me, with the sender and subject.
Read only. Do not send, delete, move or label anything.
If you are unsure about a message, put it under "Not sure".
```

## How to tell it worked

- You got a short list with senders and subjects.
- You opened two of those emails, and the bot was right.
- Nothing in your inbox was sent, moved or deleted.

An example written by Automation Squad, not a real result:

```text
Needs a reply (2)
- Dana at Oak Street Dental: "Can we move Thursday?"
- Lee Morgan: "Question about the quote"

Not sure (1)
- Parkside Suppliers: "Your account update"
```

## If you get stuck

If Gmail says **Needs auth**, the sign-in did not finish, so connect it again. On a phone you need iOS 18 or Android 9, or later.

## More, when you need it

### Which apps can I connect?

Search under **Connect apps**. Gmail, Google Calendar, Drive, Outlook and Slack are common starts. HubSpot, Shopify and QuickBooks came with the small business connections in December 2026.

A connected app is more reliable than sending the bot to a website. If your app isn't listed, the bot can use the website in its own browser, though some sites block that.

### My work account says an admin must review it

Only your admin can approve it. Send them the name of the app and what you want the bot to do with it.

### A site asks for a code or a "prove you are human" check

Choose **Open computer**, then **Take control**, and do that step yourself. Then tell the bot to go on. Never type a password or a one-time code in the chat.

### Something isn't working

| What you see | Do this |
| --- | --- |
| Gmail says Needs auth | The sign-in did not finish. Connect it again. You have about 10 minutes |
| The bot looks stuck | It may be waiting for a login or a question. Open its computer and look, or send Stop now |
| It says it is done, but it isn't | Ask for links or counts as proof, and check two yourself |
| The cloud computer won't open | Choose Retry, then restart the app. Keep Reset for last |

## Sources

- Get started: https://docs.grok.com/grok-bot/get-started
- Using the computer and apps: https://docs.grok.com/grok-bot/computer-and-apps
- Phone apps: https://docs.grok.com/grok-bot/mobile
- Troubleshooting: https://docs.grok.com/grok-bot/troubleshooting
- Small business connections: https://grok.com/news/grok-bot-small-business-connectors

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the maker's help pages and named reports, listed at the end of each lesson. On December 27, 2026, Claude ran the prompts in lessons 1, 6, 7 and 8 once in the Grok Bot Mac app, with made-up data. Lessons 2 to 5, 9 and 10 have not been run.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the maker's help pages and named reports, listed at the end of each lesson. On December 27, 2026, Claude ran the prompts in lessons 1, 6, 7 and 8 once in the Grok Bot Mac app, with made-up data. Lessons 2 to 5, 9 and 10 have not been run. Facts checked December 26, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/grok-bot/set-up-your-first-bot/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

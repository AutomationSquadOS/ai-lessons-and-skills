# Use your bot from X, Slack or Teams

**Lesson page:** [automationsquad.ai/learn/grok-bot/x-slack-and-teams/](https://automationsquad.ai/learn/grok-bot/x-slack-and-teams/)  
**Course:** [Grok Bot](../README.md), lesson 10

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to hand your bot a job from a post on X, a Slack thread or a Teams channel.

**Have ready:** a bot that already works in the Grok Bot app. For Slack and Teams you also need a team plan and an admin.

## Three places, three setups

X is the one you can do alone, in a few minutes. In the other two, somebody at work has to approve it first.

| Place | How you call it | Who sets it up |
| --- | --- | --- |
| X | Tag **@bot** in a post or reply | You. Not in the UK, the EU or Australia yet |
| Slack | **@Bot** in a thread, or a direct message | A team admin, then a Slack admin |
| Microsoft Teams | Mention the bot in a channel or chat | A Teams admin. Only for a published team bot |

## Steps

1. **Connect X to your Grok account.** At [grok.com](https://grok.com) open **Settings**, **Account**, and choose **Connect** beside **X Account**.
2. **Check that you have a bot of your own.** One that somebody shared with you can't take jobs from X.
3. **Find a post with something to do in it.** A long thread, a list of tools, or an event with a date.
4. **Reply with @bot and the job.** Everyone can read your reply, so leave names and plans out.
5. **Open the Grok Bot app.** On X you only get a short "sent". The work and the answer are in the app.

## Prompt: Turn a thread on X into notes

Reply to the thread with this. It's short on purpose, and public.

```text
@bot read this thread. Give me the 5 main points, each with the post it came from. Mark anything that is an opinion or an ad. Keep it in our chat and don't post.
```

## How to tell it worked

- @bot answered that it sent your request on.
- The notes are in your main bot's chat.
- Nothing else was posted in your name.

## If you get stuck

No reply on X? Look for a video or GIF in the post, or a tag for @grok in yours. Either one keeps @bot quiet.

## More, when you need it

### What do @bot's replies mean?

| It says | Do this |
| --- | --- |
| It sent your request | Open the app and read the result |
| "Sign up for Grok Bot" | Connect your X account at grok.com, then tag again |
| "You haven't connected Grok Bot to your X yet" | Make a bot of your own first |
| Nothing | See the next question |

### Why does @bot stay quiet?

- Your X account is based in a country where this isn't open. A VPN doesn't change that
- You replied under someone else's @bot without tagging it yourself
- The post, or the one it answers or quotes, has a video or GIF
- You tagged @grok in the same post
- Your weekly use is finished

### How do I add it to Slack?

An admin of your Grok team opens the [Slack setting](https://cursor.com/v2/grok-bot?focus=grok-bot-slack) once and chooses **Enable**. A Slack admin may have to approve it. After that, send **@Bot** a message, and it asks you to connect your own account.

### How do I add it to Microsoft Teams?

- A team admin turns on Microsoft Teams on the Grok Bot page of the dashboard, under **Shared Bots**
- The bot's owner opens its details and chooses **Connect Microsoft Teams**
- A Teams admin approves it under **Teams apps**, **Manage apps**. Microsoft doesn't tell them, so send the link
- Setup can take up to an hour. Then each person links an account on the first message

### What can it read in Slack or Teams?

In Teams it reads the thread it's in and the channels of the teams it joined. It works for the person who asked, uses that person's allowance, and checks before risky actions. Add it to one quiet channel first.

### A job for a Slack or Teams thread

```text
@Bot read this thread from the start.
List what we decided, who does what, and by when.
If a job has no name or no date, put it under "Not settled".
Post the list here as a reply. Don't create tasks or message anyone.
```

### Is it safe to tag it under a stranger's post?

Your bot reads that post, and a post can hold a trick. Ask for reading and notes, never for "do what this says". Keep [your safety rules](https://automationsquad.ai/learn/grok-bot/grok-bot-safety/) on, above all the one about asking you first.

## Sources

- Grok Bot: tag @bot on X: https://docs.grok.com/grok-bot/tag-on-x
- Grok Bot: add to Slack: https://docs.grok.com/grok-bot/slack
- Grok Bot: Microsoft Teams: https://docs.grok.com/grok-bot/microsoft-teams

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the maker's help pages and named reports, listed at the end of each lesson. On December 27, 2026, Claude ran the prompts in lessons 1, 6, 7 and 8 once in the Grok Bot Mac app, with made-up data. Lessons 2 to 5, 9 and 10 have not been run.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the maker's help pages and named reports, listed at the end of each lesson. On December 27, 2026, Claude ran the prompts in lessons 1, 6, 7 and 8 once in the Grok Bot Mac app, with made-up data. Lessons 2 to 5, 9 and 10 have not been run. Facts checked December 26, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/grok-bot/x-slack-and-teams/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

# Several bots together

**Lesson page:** [automationsquad.ai/learn/grok-bot/several-bots-together/](https://automationsquad.ai/learn/grok-bot/several-bots-together/)  
**Course:** [Grok Bot](../README.md), lesson 6

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to split a job between two bots, and stop them talking in circles.

**Have ready:** one bot that already does its job well. [Start with one](https://automationsquad.ai/learn/grok-bot/set-up-your-first-bot/).

## Do you need a second bot?

Usually not. Add one when a job has its own sources, rules or schedule, or when you want a separate check.

- **They share** one computer, its files and its sign-ins. So a role is not a lock: a bot told to stay out of the bills can still open them
- **They don't share** memory. Put facts that both need in a file
- **They can loop.** One reports, the other answers, and the first reads that as new work. Your wording has to end it

## Steps

1. **Say what the second bot would do differently.** If you can't, stay with one. The [team planner](https://automationsquad.ai/learn/grok-bot/several-bots-together/#tool) shows how to split your jobs.
2. **Create it and name it after its job.** Press **+**, type a name such as Checker Bot and choose **Create**. Then paste a filled-in [role card](https://automationsquad.ai/learn/grok-bot/several-bots-together/#files) into each bot's own chat.
3. **Start a group chat.** On a Mac, open **Search**, type "group" and choose **New group chat**. On a phone, press **+**, then **New Group Chat**. Add both bots.
4. **Paste the prompt below.** One bot writes. One checks. Neither sends anything.
5. **Watch the first round.** If they keep talking, send **Stop now** in each bot's own chat.

## Prompt: Run a writer and a checker

Paste this into the group chat. Pick each bot after the @ so the names match yours.

```text
Goal: one newsletter draft about [topic], under 300 words.
@Writer Bot writes one draft from the file [file name]. Use only facts in the file.
@Checker Bot lists every sentence the file doesn't support. It does not rewrite.
One message each. Then stop.
No thanks, no status messages, no replies to a message that says a step is done.
Nobody sends or publishes anything.
```

## How to tell it worked

- You got one draft and one list.
- The lines it flagged really aren't backed by the file. Expect a harmless one, such as the greeting.
- Both bots went quiet after one message each.

A real run by Claude on December 27, 2026, in the Grok Bot Mac app with made-up data. This is our summary. Both bots had the role card first, and the prompt hasn't been tried without it.

```text
Writer Bot: a short email about winter fence repairs. It added claims that weren't in the file, though the prompt said not to.

Checker Bot: 5 lines flagged, nothing rewritten. Three of them:
- File: "Loose posts are fixed free for one year." Draft: "If we fix a loose post, we fix it free for one year." That changes the promise.
- "reply to this email to get on the schedule": the file names no way to book.
- "Hi neighbor.": only the greeting.

Then both stayed quiet.
```

## If you get stuck

If the group goes silent, open each bot's own chat. Approval cards don't show in groups.

## More, when you need it

### Three small teams to copy

You say yes before anything goes out. These are our suggestions, not tested setups.

| Business | Lead | Second bot | Never automatic |
| --- | --- | --- | --- |
| Plumber or cleaner | Office Bot: inbox and calendar | Money Bot: bills and unpaid invoices | Sending invoices or paying |
| Online shop | Customer Bot: questions and order trouble | Content Bot: product text | Refunds and price changes |
| Newsletter or agency | Content Bot: the weekly draft | Checker Bot: links and facts | Publishing |

### Words that give a bot one role

Write it in the bot's own chat and ask it to remember. The Mac app also has an **About** box on the bot's page with "Add a description". We haven't tested what that box changes.

```text
Your name is [name] Bot. Remember this role until I change it.
YOUR JOB: [one job, and how often].
LIMITS: Don't [the work that belongs to someone else].
SOURCES: [apps or files]. If one is not connected, tell me and stop.
GIVE BACK: [a list, a table or a draft].
HAND-OFF: Report to me. Don't message other bots unless I ask.
QUIET RULE: No thank-yous, no status messages, no replies to a message that only says it is done.
ASK ME FIRST: before you send, publish, buy, delete or share anything.
STOP: after one round. If something is missing, tell me and wait.
Repeat this role back to me before you start.
```

### A form for passing work on

Messages between bots carry text only. So put the work in a file and pass the path. In our run on December 27, 2026, one bot saved a file in /workspace/team and another could read it. If the next bot needs a picture, send it yourself. The role card tells a bot not to message other bots unless you ask, so ask when you use this form.

```text
HAND-OFF
From / to: [bot] to [bot]
Goal: [one sentence]
File: /workspace/team/[folder]/[file name]
Done: [what is finished]
Missing or unsure: [list, or "nothing"]
Your step: [one action]
Finished when: [how we can tell]
Needs the owner's yes for: [send, publish, buy, delete]
Reply only if you are blocked.
```

### What exactly do my bots share?

| Thing | Shared? | What to do |
| --- | --- | --- |
| Files on the computer | Yes, all of them | Give each bot its own folder |
| Website logins | Yes | Sign in only where every bot may go |
| Saved skills | The help page says yes. One bot told us its new skill was only its own | Ask: "Save this where all my bots can use it." |
| Memory | Mostly no | Put facts all bots need in a file |
| Routines | No, one owner each | Check for doubles when you add a bot |

### Why do groups use so much allowance?

Every bot in a group reads every message. Ask one question and get one reply from each, and the messages are read 4 times with two bots, 9 times with three and 36 times with six. That is our sum, not a price.

Name one bot with @ when only that one should answer. For daily work, one lead bot that passes jobs on usually wastes less than a group.

### Stop a loop and find out what happened

Send Stop now in each bot's own chat first and pause the routines that start the work. Then send this to one bot, in its own chat.

```text
Stop now. Don't message any other bot.
Tell me in five lines: which bots you messaged, how many times, what you changed, what is unfinished, and what started this.
From now on, remember: a message that says something is done, received or approved needs no reply.
Send a bot one message per job. If that isn't enough, ask me.
```

### Can my staff share one bot?

Yes, with a Team or Enterprise plan. Seats with Grok Bot start at $30 per person a month. If you share an account with a Team Bot, anyone who talks to it can act as that account. So share only accounts with nothing sensitive in them.

## Sources

- Chats, groups and hand-offs: https://docs.grok.com/grok-bot/chat-and-collaboration
- Create and manage bots: https://docs.grok.com/grok-bot/bots
- How Grok Bot works: https://docs.grok.com/grok-bot/how-grok-bot-works
- Team Bots: https://docs.grok.com/grok-bot/team-bots
- Forum: a review loop that used the week: https://forum.cursor.com/t/grok-bot-weekly-usage-hits-100-after-bot-to-bot-reviews-the-user-asked-to-stop/170271
- Grok Bot team on X: every bot reads every message: https://x.com/ericzakariasson/status/2127466884501029343

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the maker's help pages and named reports, listed at the end of each lesson. On December 27, 2026, Claude ran the prompts in lessons 1, 6, 7 and 8 once in the Grok Bot Mac app, with made-up data. Lessons 2 to 5, 9 and 10 have not been run.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the maker's help pages and named reports, listed at the end of each lesson. On December 27, 2026, Claude ran the prompts in lessons 1, 6, 7 and 8 once in the Grok Bot Mac app, with made-up data. Lessons 2 to 5, 9 and 10 have not been run. Facts checked December 26, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/grok-bot/several-bots-together/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

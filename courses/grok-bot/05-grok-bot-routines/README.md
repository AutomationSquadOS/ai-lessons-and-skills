# Grok Bot routines

**Lesson page:** [automationsquad.ai/learn/grok-bot/grok-bot-routines/](https://automationsquad.ai/learn/grok-bot/grok-bot-routines/)  
**Course:** [Grok Bot](../README.md), lesson 5

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to put a job on a schedule, test it and pause it.

**Have ready:** a job that already works in the chat. [Get one here](https://automationsquad.ai/learn/grok-bot/set-up-your-first-bot/#prompt).

## A routine is a job on repeat

You set it up by asking in the chat. It runs in the cloud, even with your laptop closed.

- **Start with once a day.** Every weekday is about 21 runs in 30 days. Every 2 hours is 360, and each run uses your weekly allowance
- **It waits for its next time.** Saving it doesn't run it. Press **Test** to see it now

## Steps

1. **Send the prompt below.** Change the time and the job to suit you, or [build your own](https://automationsquad.ai/learn/grok-bot/grok-bot-routines/#tool).
2. **Read what the bot repeats back.** Check the hours, the time zone and the limits. In our run on December 27, 2026, a bot asked for "every 2 hours" chose weekdays from 8 AM to 6 PM by itself, and said so.
3. **Open the routine.** In the panel beside the chat, open the **Activity** tab. The help pages call it **Details**. Look at **When to run**.
4. **Press Test.** A test does real work and uses allowance. No Test button? Ask for the job once in the chat.
5. **Know the off switch.** It is on the routine's row on the **Activity** tab.

## Prompt: Sort your inbox every weekday at 8

It reads and reports. It doesn't touch your mail.

```text
Set up a routine called "Inbox sort".
When: every weekday at 8:00 AM, in my time zone.
Use: Gmail.
Job: read the mail that arrived since the last run. Sort it into three groups: needs my reply, good to know, can wait. Give the sender and what they want in one line.
Limits: read only. Don't send, delete, move or label anything.
If nothing new came in, say "No new mail" and stop. If Gmail is not connected, tell me. Don't guess.
Repeat the schedule and these limits back to me before you save.
```

## How to tell it worked

- The routine shows on the **Activity** tab with the right time.
- The test gave you a list that matches your inbox.
- The next scheduled run arrived without you asking.

An example written by Automation Squad, not a real result:

```text
Needs my reply
- Dana at Oak Street Dental: wants to move Thursday to next week

Good to know
- Parkside Suppliers: closed January 1

Can wait
- 6 newsletters
```

## If you get stuck

If a routine didn't run, check that it is on, the time zone is right and the app is still signed in.

## More, when you need it

### Which routine should I start with?

Start with one a day. Add a second after a week of results you didn't have to fix. These are our suggestions.

| Routine | When | Connect | Let it | Runs in 30 days |
| --- | --- | --- | --- | --- |
| Inbox sort | Weekdays, 8 AM | Gmail | Read or draft | About 21 |
| Daily brief | Weekdays, 7:30 AM | Calendar, Gmail | Read only | About 21 |
| Weekly report | Mondays, 9 AM | Google Drive | Create a new document | About 4 |
| Price or page watch | Once a day | Nothing | Read only | 30 |

### A daily brief to paste

It reads your calendar and mail, and changes nothing.

```text
Set up a routine called "Daily brief".
When: every weekday at 7:30 AM, in my time zone.
Use: Google Calendar and Gmail.
Job: list today's meetings with the time, who is coming and where. For each one, find the latest email about it and give me one line on what was last agreed. Then list any deadline that falls today or tomorrow.
Limits: read only. Don't accept, decline, move or send anything.
If an app is not connected, name it. Don't guess and don't use old data.
Keep it under 200 words. Repeat the schedule and these limits back to me before you save.
```

### A page watch to paste

Watch a public page for a price, a date or a notice.

```text
Set up a routine called "Page watch".
When: every day at 10:00 AM, in my time zone.
Job: open [page link] and read [what to watch, such as the price of X]. Compare it with the last run.
Tell me the old value, the new value and the time you read it. If nothing changed, say "No change" and stop.
If the page doesn't open or the value is missing, say so. Don't guess.
Don't log in, fill in forms or buy anything.
Repeat the schedule and these limits back to me before you save.
```

### Can it start when an email arrives?

Yes. A Gmail message, a Slack message or another event can start a routine. That suits rare events, such as mail from one customer. For a busy inbox, a daily schedule uses far fewer runs.

The shortest schedule is every 5 minutes. Watched web pages are checked every 15 minutes at most.

### Can it take meeting notes?

It can join Google Meet, Zoom and Microsoft Teams, but only on Super, Ultra, Team and Enterprise. Paste the meeting link into the chat, ask for notes and approve the card. The host must let it in.

Tell everyone first, because some places require consent to record. On Premium, paste your own notes and ask for a summary.

### A routine went wrong

| What you see | Do this |
| --- | --- |
| It didn't run | Check that it is on, then the time zone, then reconnect the app |
| An approval says Expired | These last about 30 minutes. Turn on the bot's notifications and ask it to try again |
| "Nothing new" for days | Ask when it last read the source, then run a test |

## Sources

- Skills and routines: https://docs.grok.com/grok-bot/skills-routines-and-automations
- Routine triggers and limits: https://docs.grok.com/grok-bot/routine-triggers
- Meetings: https://docs.grok.com/grok-bot/meetings
- Troubleshooting: https://docs.grok.com/grok-bot/troubleshooting

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the maker's help pages and named reports, listed at the end of each lesson. On December 27, 2026, Claude ran the prompts in lessons 1, 6, 7 and 8 once in the Grok Bot Mac app, with made-up data. Lessons 2 to 5, 9 and 10 have not been run.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the maker's help pages and named reports, listed at the end of each lesson. On December 27, 2026, Claude ran the prompts in lessons 1, 6, 7 and 8 once in the Grok Bot Mac app, with made-up data. Lessons 2 to 5, 9 and 10 have not been run. Facts checked December 26, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/grok-bot/grok-bot-routines/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

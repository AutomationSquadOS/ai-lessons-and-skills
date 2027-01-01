# Schedule a prompt in Gemini

**Lesson page:** [automationsquad.ai/learn/gemini/scheduled-actions/](https://automationsquad.ai/learn/gemini/scheduled-actions/)  
**Course:** [Gemini](../README.md), lesson 5

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to have Gemini send you the same useful thing every day or week, and stop it when you don't need it.

**Have ready:** a Google account and **Gemini History** switched on. Google is still adding schedules to personal accounts, so yours may not have them yet.

## Two kinds of schedule

A **chat schedule** sends you an answer. A **task schedule** can do work in your Google apps. Start with the first, because the worst it can do is bore you.

|  | Chat schedule | Task schedule |
| --- | --- | --- |
| What you get | A finished answer in a chat | Work done, such as a drafted reply |
| How often | Daily, weekly or monthly | Free and AI Plus: once a day, in a time window. AI Pro and Ultra: hourly, or when an email arrives |
| How many | 10 active at a time | 10 active, or 50 on AI Pro and Ultra |
| Where | Being added to all personal accounts | Not in the EEA, UK, Switzerland or Nigeria |
| Who | Personal, and some work accounts | Personal accounts, 18 or older |

## Steps

1. **Try the prompt once without a schedule.** Fix it until the answer is something you would read every day.
2. **Add when and how often.** Type the prompt again with "every weekday at 7 am" in it. Gemini answers with a summary of the schedule.
3. **Check the summary.** Look at the time, the days and the place. Wrong? Say so in the same chat.
4. **Allow notifications on your phone.** The app tells you when an answer is ready. On the web, the chat shows as unread.
5. **Look at Scheduled after a week.** It is in the sidebar. Pause what you didn't read.

## Prompt: A short Monday list for your town and trade

Change the brackets. It sends nothing to anyone but you.

```text
Every Monday at 7 am, send me a short list for my [bakery] in [town].
1. The weather for each day this week, and one thing it changes for me.
2. Local events this week that could bring people in, with a date and a link.
3. One idea for a sign or a post, based on 1 and 2.
Keep it under 150 words. If you find no events, say "none found". Don't fill the gap.
```

## How to tell it worked

- The first one arrived near the time you asked for.
- Every event has a link that opens and shows the same date.
- The schedule is listed under **Scheduled**.

## If you get stuck

It stopped coming? Google turns off schedules that seem unused. Open **Scheduled** and choose **Resume**.

## More, when you need it

### What is it bad at?

Anything that changes by the minute. Gemini prepares the answer during the hour before delivery, so a stock price is already old. Google also says that alerts on news or email are not made for jobs like buying tickets the moment they go on sale.

### How do I change, pause or delete one?

- **Change it:** open its chat and say what should be different, or edit it under **Scheduled**
- **Pause it:** point at it under **Scheduled**, then **More**, **Pause**
- **Delete it:** the same menu, **Delete**

### Can it use my Gmail and Calendar?

Yes, if Google Workspace is connected in Gemini's settings. [Gemini in Gmail and Docs](https://automationsquad.ai/learn/gemini/gmail-docs-sheets/) shows how. Ask it to read and list, and keep "don't send, move or delete anything" in the prompt.

```text
Every weekday at 6 am, look at my Google Calendar for today.
List each event with the time and place.
Point out two that overlap, or less than 20 minutes to get from one to the next.
Then name the one thing I should prepare first.
Read only. Don't change, accept or cancel anything.
```

### It shows the weather for the wrong city. Why?

A schedule remembers where you were when you made it. Write the city into the prompt, and change it when you travel.

### What about the daily brief?

That is Google's own morning summary of your Gmail, Calendar and chats. It is for adults in the US, in English, on personal accounts. Google says it is moving into the [Gemini agent](https://automationsquad.ai/learn/ai-agents/gemini-agent/), so you may see **Agent** in the sidebar instead of **Daily brief**.

### What makes a schedule worth keeping?

It ends in something you do. A list of headlines is easy to ignore. A list with one decision in it isn't.

```text
Every Friday at 3 pm, ask me these three questions, one at a time:
1. What did I finish this week?
2. What did I promise someone and not do yet?
3. What is the first job on Monday?
After I answer, write my Monday list in five lines or fewer.
```

## Sources

- Google: Schedules in Gemini Apps: https://support.google.com/gemini/answer/16316416
- Google: Create and manage schedules for tasks: https://support.google.com/gemini/answer/17094710
- Google: Your daily brief: https://support.google.com/gemini/answer/17077455
- Google: Task, schedule and skill explained: https://support.google.com/gemini/answer/17094296

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. Facts checked December 26, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/gemini/scheduled-actions/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

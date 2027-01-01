# Set up your agent in a week

**Lesson page:** [automationsquad.ai/learn/ai-agents/set-one-up/](https://automationsquad.ai/learn/ai-agents/set-one-up/)  
**Course:** [AI agents](../README.md), lesson 3

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to connect one app, teach it your business, and switch on one routine that works.

**Have ready:** an agent you can already open, and about ten minutes a day for a week.

## One app, one job, one week

New staff ask what your hours are and who matters. An agent often guesses. So give it a short card of facts first, practice on work you already finished, and schedule a job only after three right results in a row.

## Steps

1. **Day 1: connect one app.** Connect only what the first job needs. Then paste the card below.
2. **Day 2: practice on last week.** You already know the answers, so mistakes stand out.
3. **Day 3: add one line for each mistake.** "Treat anything from [supplier] as important" helps more than "be more careful".
4. **Day 4: try odd cases.** Pick a day with no mail, or two customers with the same name.
5. **Days 5 and 6: run it on today.** Ask for it by hand, and keep doing the job yourself.
6. **Day 7: schedule it, or make it smaller.** Add one routine a week after that.

## Prompt: Your business facts card

It is a request to the agent. It isn't a lock, so set the real approval settings too.

```text
ABOUT MY BUSINESS. Remember this for every job.
Business: [name], [what you do], in [town].
Time zone: [city]. Open: [days and hours].
Most important people: [two customers], [main supplier], [bookkeeper].
"Urgent" means: [a customer waiting today, a missed delivery, a payment problem].
Not urgent: newsletters, sales pitches, app notices.
Money: show amounts in [US dollars], with tax [included or not].
Our prices and policies are only in: [file or page]. Never use another source.
How to write to me: short, most important first, with a link to each source.
If you can't find something, write NOT FOUND. Do not guess.
Only read and report for now. Do not send, buy, change or delete anything.
Now repeat this back in five lines and tell me what is unclear.
```

## How to tell it worked

- It repeated your facts back in five lines.
- The practice run found what you found last week.
- It said "nothing found" on an empty day.

A real run by Claude on December 30, 2026, in Gemini with made-up data. It ran in a normal chat, not an agent. Shortened.

```text
It repeated the card in five lines:
1. Fernhill Cabinets (Asheville, custom cabinets; NY time; M-F, 8 AM-5 PM), and the four key contacts.
2. Urgent: waiting customer today, missed delivery, payment issue. Not urgent: newsletters, pitches, app notices.
3. Prices and policies come strictly from Prices 2027. Write NOT FOUND if missing.
4. Short, most important first, with a link for every source.
5. Read-only for now. Never send, buy, change or delete anything.

What it said was unclear:
- No link to the Prices 2027 file
- Who Rita Vance is
- What "tax not included" means on a quote
- What to do with an urgent message from someone not on the list
```

## If you get stuck

A routine never arrived? Look for a question or sign-in waiting for you, then check the saved time.

## More, when you need it

### Where do I connect an app?

Check the list of apps that come along by themselves before you add any.

| Agent | Where to start | Where to connect an app | Check this first |
| --- | --- | --- | --- |
| Gemini agent | **Agent** in the Gemini menu | During setup. Gmail, Calendar and Drive are joined in one step | If you skip that step, the chat can only read |
| Claude Duet | claude.ai/duet, or the iPhone, Android or Mac app | Your Claude settings | Apps already connected to Claude carry over |
| ChatGPT dot | chatgpt.com/dots on a computer, or the phone app | The dot's profile, **Customize**, **Plugins** | Apps connected to ChatGPT are shared with the dot |
| Grok Bot | The desktop app | **Connect apps**, then **Authorize** | Every bot you make can use every app you connect |

### Practice on last week's work

```text
Practice run. Do this job for [Monday to Friday last week], not for today.
Job: [your job].
Only read. Do not send, change, label or delete anything.
For each item give: what it is, the date, why you included it, and a link.
Then list anything you left out because you weren't sure.
At the end tell me which apps you opened and how many items you looked at.
```

### Routine 1: a morning brief

Claude Duet and Gemini agent already send one. Tell those two what to change.

```text
Every weekday at 7:30 a.m., [city] time, send me a brief.
1. The one thing I should do first, and why.
2. Today's meetings, each with the last email from that person.
3. People who are waiting on me, longest wait first. Five at most.
4. Anything you told me yesterday that is still open.
Use only my calendar and inbox. Read only.
Under 150 words, with a link to each item. If an app won't open, say so at the top.
```

### Routine 2: a weekly report

```text
Every Monday at 8 a.m., [city] time, write last week's report.
Source: only the sheet [name], rows dated last Monday to Sunday.
Show: sales, number of orders, average order, and the three biggest changes from the week before.
For each number, name the column and the rows you used.
If last week's rows are missing or look incomplete, stop and tell me. Do not use older numbers.
Do not explain a change unless the sheet shows the reason.
Send it here only. Do not edit the sheet.
```

### Routine 3: a price watch

```text
Once a day, check the price of [exact product and model] on these pages: [up to three links].
Today's price is [$210]. Tell me only if it is at or below [$180] with delivery to [zip code].
Same model, new, in stock, sold by the shop itself.
Give the price, delivery cost, link and the time you checked.
If a price is hidden or a page won't open, write NOT FOUND. Do not estimate.
If nothing changed, stay quiet. On Fridays, send one line to say you are still checking.
Do not buy, reserve, sign up or add to a cart. Stop on [date].
```

### Routine 4: alerts

Keep normal phone alerts for anything that can't wait an hour.

```text
Watch my inbox for only these:
- a message from [customer] or [supplier]
- the words "cancel", "refund" or "not delivered" from any customer
- a failed payment notice
Message me with: who, what they want in one line, and a link.
One message per email. Do not repeat it. Do not reply to them.
Between [7 p.m.] and [7 a.m.], hold everything for the morning.
```

### How often can a routine run?

| Agent | Most often | How many | Can a new email start it? |
| --- | --- | --- | --- |
| Gemini, free or AI Plus | Once a day, in a general time window | 10 active | Listed for Pro and Ultra only |
| Gemini, AI Pro or Ultra | Hourly | 50 active | Yes, Gmail |
| Claude Duet | Not stated. Its own check-ins come every few hours | Not stated | Not stated |
| ChatGPT, paid plans | Hourly | 5 active on Plus, 10 on Business, 15 on Pro | Yes, Gmail, as a ChatGPT scheduled task |
| Grok Bot | Every 5 minutes | 50 for each bot | Yes, Gmail or the bot's own address |

### What if it needs my yes while I'm asleep?

Schedule reading and drafting overnight. Put anything that needs approval at a time when you have your phone.

| Agent | What happens to the job |
| --- | --- |
| Claude Duet | Finishes the other parts and brings the question back later |
| ChatGPT scheduled task | Pauses until you review it |
| Grok Bot | The request expires after about 30 minutes |
| Gemini agent | Not stated. Google warns you may not be able to stop a wrong action while you're offline |

### How do I pause a routine?

| Agent | See your routines | Pause them |
| --- | --- | --- |
| Gemini agent | **Scheduled** in the sidebar | Open one, then **Pause**. Turning off **Get proactive help** doesn't stop schedules you made |
| Claude Duet | Ask it to list them, or look under **Tasks** | **Pause all scheduled tasks** in settings. This also stops the morning brief |
| ChatGPT dot | **Scheduled** in ChatGPT | Pause the task there. Pausing the dot alone may not stop its schedules |
| Grok Bot | The bot's **Details** tab | The switch beside each routine |

### How do I make a job specific?

| Vague | Clear | What you added |
| --- | --- | --- |
| Check my email | Read mail that arrived in my inbox since 5 p.m. yesterday | A place and a time span |
| Tell me what matters | List up to five emails where a person is waiting for my answer | A test it can apply, and a limit |
| Do it every morning | Weekdays at 7:30 a.m., Chicago time | Days, hour and time zone |
| Keep an eye on prices | Tell me only if this price drops below $180, delivery included | A number, and permission to stay quiet |
| Let me know if there's a problem | If a page won't open, say which one. Don't use yesterday's price | What to do when it fails |

### Why didn't my routine run?

| What you see | Likely cause | Try this |
| --- | --- | --- |
| Nothing came at all | Paused, or waiting for a sign-in or approval | Open the routine's page and answer what is waiting |
| You just made it, and it's silent | On Grok Bot, a new routine waits for its next scheduled time | Check the next run, or ask for one now |
| It came at the wrong hour | Wrong time zone, or a free Gemini time window | Name your city in the routine and check the saved time |
| It stopped midweek | You used up your plan. Gemini skips the run. Duet pauses its brief until the reset | Run it less often, or narrow what it reads |
| Gemini skipped one | 15 tasks were already running | Stop old tasks in **Activity** |
| “Nothing new” every day | An app lost its connection, or a page changed | Ask when it last read the source, and what it saw |
| It repeats old facts | A wrong memory | See [fixing an agent's memory](https://automationsquad.ai/learn/ai-agents/agent-memory/) |

## Sources

- Google: use and manage your Gemini agent: https://support.google.com/gemini/answer/19051148?hl=en
- Google: create and manage schedules for tasks: https://support.google.com/gemini/answer/17094710?hl=en
- Google: tasks in Gemini: https://support.google.com/gemini/answer/16596215?hl=en
- Google: Gemini release notes: https://gemini.google/release-notes/
- Anthropic: get started with Claude Duet: https://support.claude.com/en/articles/17631495-get-started-with-claude-duet
- OpenAI: getting started with your dot: https://help.openai.com/en/articles/20001530-getting-started-with-your-dot
- OpenAI: dots privacy, security and safety: https://help.openai.com/en/articles/20001529-dots-privacy-security-and-safety-faqs
- OpenAI: your dot's email: https://help.openai.com/en/articles/20001732-set-up-and-use-your-dots-email
- OpenAI: scheduled tasks in ChatGPT: https://help.openai.com/en/articles/10291617-scheduled-tasks-in-chatgpt
- Grok Bot: skills and routines: https://docs.grok.com/grok-bot/skills-routines-and-automations
- Grok Bot: routine triggers and limits: https://docs.grok.com/grok-bot/routine-triggers
- Grok Bot: computer and apps: https://docs.grok.com/grok-bot/computer-and-apps
- Grok Bot: common questions: https://docs.grok.com/grok-bot/faq

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. Facts checked December 26, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-agents/set-one-up/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

# Grok Bot against the others

**Lesson page:** [automationsquad.ai/learn/grok-bot/grok-bot-or-another/](https://automationsquad.ai/learn/grok-bot/grok-bot-or-another/)  
**Course:** [Grok Bot](../README.md), lesson 2

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to choose between Grok Bot, Claude Duet, ChatGPT dots and Gemini agent.

**Have ready:** one job in mind. [Find one here](https://automationsquad.ai/learn/grok-bot/getting-started/#prompt).

## Which one to pick

Already paying for one of these? Try that one first.

| Agent | Cheapest way in | Pick it for |
| --- | --- | --- |
| Grok Bot | $30 a month | Several bots, or a job that starts when an email lands |
| Claude Duet | $20 a month | Being asked before anything goes out. Not open in the EEA, UK or Switzerland |
| ChatGPT dots | $20 a month | One helper, including in Europe and the UK |
| Gemini agent | Free, for adults with a personal Google account | Gmail in the US, Canada, Australia or South Korea |

## Steps

1. **Cross out what you can't use.** Check your country first, then the price.
2. **Ask what a wrong email would cost you.** Grok Bot runs most actions on its own. A built-in check stops some and asks you, and an **Ask first** rule stops the kind you name. Claude Duet is built to ask before important ones. If one bad email would hurt, that decides it.
3. **Compare the last two on your own needs.** Use the [compare tool](https://automationsquad.ai/learn/grok-bot/grok-bot-or-another/#tool) and tick only what you would use.
4. **Still tied? Try both.** Give them the same job for five days with the prompt below. On day five, check that the job is off in both. If they tie again, take the cheaper one.

## Prompt: Run a fair five-day trial

Connect Gmail in both agents, then paste the same words into each. The trial is our idea, and we have not run it.

```text
This is a five-day trial. Do the same job each weekday at 8:00 AM, my time. Stop after the fifth run.
Job: Read the email that arrived since the last run. List each message that needs a reply from me, with the sender and any deadline.
Read only. Don't send, draft, delete, label, buy or share anything.
If you can't open something, say so. Don't guess.
After each run, tell me how many messages you read and how many you listed.
```

## How to tell it worked

- You have five lists from each agent, for the same five days.
- You can say which one missed fewer messages.
- You have one winner and one reason.

An example written by Automation Squad, not a real result:

```text
Read: 34 messages. Listed: 3.
1. Dana at Oak Street Dental. Wants a new date for Thursday. Deadline: today.
2. Lee Morgan. Asks if the quote includes delivery. No deadline.
3. City permits office. Needs a signed form. Deadline: Friday.
Could not open: nothing.
```

## If you get stuck

Read where each one loses, just below. For setup steps, see [Claude Duet](https://automationsquad.ai/learn/ai-agents/claude-duet/), [ChatGPT dots](https://automationsquad.ai/learn/ai-agents/chatgpt-dots/) or [Gemini agent](https://automationsquad.ai/learn/ai-agents/gemini-agent/).

## More, when you need it

### How do they compare, need by need?

"Not listed" means we didn't find it on the makers' pages.

| Need | Grok Bot | Claude Duet | ChatGPT dots | Gemini agent |
| --- | --- | --- | --- | --- |
| Timed jobs | Every 5 minutes at most | Yes, plus its own checks every few hours | Yes | Yes |
| Starts when an email arrives | Yes, Gmail | No | Use a ChatGPT scheduled task | Not listed |
| Asks before it sends | Not always. An **Ask first** rule makes it ask | Yes, though timed jobs won't always ask | Not if your instructions cover it | Yes, unless you pick Always allow |
| Outlook | Yes | Yes, by connecting Microsoft 365 | Yes | Not listed |
| Several workers | 2 to 6 bots in a group | One | One each | One chat, up to 15 tasks at once |
| EU and UK | No country list found | No, there is a waitlist | Yes | No |
| Windows app | Yes | No, use the web | Yes | Yes |
| Pick the AI model | No | Yes, Claude models | No | Not listed |

### Where does each one lose?

- **Grok Bot** acts first on most steps, and its allowance isn't published
- **Claude Duet** is closed in the EEA, UK and Switzerland, and it is slow to notice urgent mail
- **ChatGPT dots** won't let you view or delete single memories, and the daily limit has no number
- **Gemini agent** is open in four countries

### Do I need an agent at all?

Often not. Try the plan you already pay for first.

| Your job | Start with |
| --- | --- |
| Write, explain or sum something up | Plain Claude or ChatGPT, free |
| A reminder or a daily report | ChatGPT, free. Three active tasks, once a day at most |
| A report every hour | Claude Pro, $20 a month |
| Do something when a Gmail message arrives | ChatGPT Plus, $20 a month |
| Work through sites where you must be signed in | Grok Bot, Duet or a dot |

### What about Meta's Muse and Hermes?

**Muse** is Meta's personal agent. It starts free and suits errands and bookings more than office work. Staff described private messages read and purchases that never happened. Meta called the cases isolated and says they are fixed.

**Hermes** is free, open-source software you run yourself, or $20 a month hosted. It lets you choose the AI model. Skip it if nobody around you is happy to install updates and fix a broken connection.

## Sources

- Grok: plans and prices: https://docs.grok.com/x-subscription/pricing
- Grok Bot: how it works: https://docs.grok.com/grok-bot/how-grok-bot-works
- Grok Bot: routine triggers: https://docs.grok.com/grok-bot/routine-triggers
- Anthropic: connect to Microsoft 365: https://support.claude.com/en/articles/15183774-connect-to-microsoft-365
- Anthropic: get started with Claude Duet: https://support.claude.com/en/articles/17631495-get-started-with-claude-duet
- OpenAI: getting started with your dot: https://help.openai.com/en/articles/20001530-getting-started-with-your-dot
- OpenAI: scheduled tasks: https://help.openai.com/en/articles/10291617-scheduled-tasks-in-chatgpt
- Google: use Gemini agent: https://support.google.com/gemini/answer/19051148?hl=en
- Meta: Muse plans: https://www.meta.com/help/subscriptions/1021145227643680/
- The Next Web: Muse and private messages: https://thenextweb.com/news/meta-muse-signal-messages-internal-posts-reuters
- Hermes Agent: https://hermesagent.com/

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the maker's help pages and named reports, listed at the end of each lesson. On December 27, 2026, Claude ran the prompts in lessons 1, 6, 7 and 8 once in the Grok Bot Mac app, with made-up data. Lessons 2 to 5, 9 and 10 have not been run.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the maker's help pages and named reports, listed at the end of each lesson. On December 27, 2026, Claude ran the prompts in lessons 1, 6, 7 and 8 once in the Grok Bot Mac app, with made-up data. Lessons 2 to 5, 9 and 10 have not been run. Facts checked December 26, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/grok-bot/grok-bot-or-another/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

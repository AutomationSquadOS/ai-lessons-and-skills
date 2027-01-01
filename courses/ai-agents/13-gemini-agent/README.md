# The Gemini agent

**Lesson page:** [automationsquad.ai/learn/ai-agents/gemini-agent/](https://automationsquad.ai/learn/ai-agents/gemini-agent/)  
**Course:** [AI agents](../README.md), lesson 13

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to use Google's free agent on your Gmail and Calendar, without letting it send anything.

**Have ready:** a personal Google account in the US, Canada, Australia or South Korea.

## What it is

The agent is one long chat in the Gemini app that does jobs while you do something else. It is free where it is open.

| Country | Agent tab | Tasks, free | Business calls | Google Pay |
| --- | --- | --- | --- | --- |
| United States | Yes, English | Yes | Yes, in most states | Yes |
| Canada | Yes, English or French | Yes | Yes, to US businesses only | No |
| Australia | Yes, English | Yes | Yes, to US businesses only | No |
| South Korea | Yes, Korean | Yes | No | No |
| India and Japan | Not yet | Yes | No | No |
| New Zealand | Not yet | Not named as free | Yes, to US businesses only | No |
| EU and EEA, UK, Switzerland, Nigeria | No | No | No | No |

## Steps

1. **Choose your privacy settings first.** **Gemini History** must stay on. You can still turn off training and choose 3 months for auto-delete.
2. **Open the menu and choose Agent.** Follow the prompts to turn on tasks.
3. **Connect Google Workspace.** It is the switch for Gmail, Calendar and Drive, on personal accounts too.
4. **Paste the read-only job below.** A mistake costs you nothing.
5. **Choose Allow once.** Save **Always allow** for later, because it also covers your other task threads.
6. **Find Activity.** Tap the moving Gemini icon at the top. You can stop a job there.

## Prompt: A morning list from Gmail and Calendar

On the free plan it arrives in a general time window. An exact time needs AI Pro or Ultra.

```text
Every weekday at 7:30 a.m., look at my Gmail and Google Calendar.
Give me:
1. Today's events in order, and any that overlap.
2. Up to five emails that need a reply from me, with the sender and what they want.
3. Any bill or deadline in the next seven days.
Keep it under 150 words. Do not reply to, move or delete anything.
```

## How to tell it worked

- Each email names the sender and what they want.
- Overlapping events are pointed out.
- Nothing was replied to, moved or deleted.

## If you get stuck

No Agent in the menu? It may not have reached your account yet. Check your country in the [checker](https://automationsquad.ai/learn/ai-agents/gemini-agent/#tool).

## More, when you need it

### Draft replies I approve

```text
Find emails from the last three days where a [customer or supplier] is waiting for my answer.
Draft a reply to each one in a friendly, short style.
If you need a price, a date or a promise from me, leave a [blank] and tell me.
Save them as drafts. Do not send anything.
```

### Compare before I buy

```text
Compare three [card readers] for a small [cafe] in [city].
Use the makers' own websites for prices and fees.
Make a table: price, monthly fee, fee per sale, contract length, link.
Write "not found" when you can't find a number. Do not guess.
Do not sign up or buy anything.
```

### Book a table

```text
Book a table for [4] at [restaurant] on [Friday, January 8] between [6:00 and 7:30 p.m.].
If that is not possible, offer me two other times. Do not pick one yourself.
Do not agree to a deposit or a cancellation fee.
Show me the details before you confirm, then add it to my calendar.
```

### What does it ask before doing?

| Action | Does it ask? |
| --- | --- |
| Reading your mail for a morning update | No. These checks are read-only. They can't send, edit or browse. |
| Sending an email or changing an event | Yes, unless you chose **Always allow** |
| Using a website | Yes, unless you chose **Always allow**. Sign-in pages need your OK, or you take over |
| Deleting data or submitting a form | Google says yes |
| Sharing health, money or government ID details | Yes, even with Always allow on |
| Paying | Yes, unless you turn off **Purchase confirmation** |
| Bulk changes in Google Tasks | No |

### Can it make phone calls?

Yes, to businesses in the US that Google has verified, except in Indiana, Louisiana, Minnesota and Montana. It says at the start that it is an AI. It won't make sales calls or pay by phone.

### Can it buy things?

In the US, in English, with Google Pay. You set a budget of up to $1,000 and an end date within 14 days. Read the store's return rule first.

### Chat, Task, Agent or Skill?

| Name | What it is now | Use it for |
| --- | --- | --- |
| Chat | The normal Gemini conversation | Questions, writing, ideas |
| Task | A separate thread for one bigger job. It was called Spark during testing | One job with files or a schedule |
| Agent | One ongoing chat that starts tasks for you and sends updates | Daily errands, reminders, follow-ups |
| Skill | Saved instructions. Skills replaced Gems on personal accounts on December 17 | Work you repeat the same way |

### What are the limits?

Google doesn't publish how many jobs the free plan covers. Up to 15 tasks can run at once.

| Plan | Price a month | Usage | Usage compared with free |
| --- | --- | --- | --- |
| Free | $0 | Standard | 1× |
| Google AI Plus | $4.99 | 2× standard | 2× |
| Google AI Pro | $19.99 | 4× standard | 4× |
| Google AI Ultra, lower tier | $99.99 | 5× Pro | 20× |
| Google AI Ultra, higher tier | $199.99 | 20× Pro | 80× |

### Does it work with a work account?

Google says work content is not read by people or used for training without permission.

| Your plan | Where the agent works |
| --- | --- |
| Business Starter | Its own web and mobile app |
| Business Standard and Plus | Web and mobile, and inside Gmail, Docs, Drive, Calendar and Chat |
| Enterprise | Being added in stages. Enterprise Starter is left out for now |
| Education | Not included in this rollout |

### Gemini agent or a ChatGPT dot?

| What | Gemini agent | ChatGPT dot |
| --- | --- | --- |
| Lowest price | Free | $20 a month with Plus |
| Where | Four countries | Supported countries, including the EU, UK and Switzerland |
| Email | Works in your Gmail | Has its own address, and works with apps you connect |
| Phone calls to businesses | Yes, to US businesses | Not covered on the pages we checked |
| Paying for things | Google Pay, US, up to $1,000 | ChatGPT Wallet, US, but temporarily unavailable when checked |
| Published job limit | 15 at once. No total given | No total given |

## Sources

- Google: use and manage your agent: https://support.google.com/gemini/answer/19051148?hl=en
- Google: launch post, December 14, 2026: https://blog.google/innovation-and-ai/products/gemini-app/new-gemini-agent/
- Google: Gemini agent product page: https://gemini.google/overview/agent/
- Google: tasks and safety: https://support.google.com/gemini/answer/16596215?hl=en
- Google: Gemini release notes: https://gemini.google/release-notes/
- Google: phone calls to businesses: https://support.google.com/gemini/answer/18961634
- Google: purchases and payments: https://support.google.com/gemini/answer/18891937?hl=en&co=GENIE.Platform%3DDesktop
- Google: tasks by text message: https://support.google.com/gemini/answer/18941404?hl=en
- Google: limits by plan: https://support.google.com/gemini/answer/16275805?hl=en
- Google: Gemini Apps Privacy Hub: https://support.google.com/gemini/answer/13594961?hl=en
- Google Workspace Updates, December 16, 2026: https://workspaceupdates.googleblog.com/2026/12/bringing-gemini-agent-and-new-admin-controls-to-Google-Workspace-Business-plans.html?m=1
- OpenAI: getting started with your dot: https://help.openai.com/en/articles/20001530-getting-started-with-your-dot
- The Outpost: summary of ZDNET and New York Times tests: https://theoutpost.ai/news-story/google-s-gemini-agent-books-tables-and-clears-inboxes-but-testers-say-hold-the-spending-37457/

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. Facts checked December 26, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-agents/gemini-agent/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

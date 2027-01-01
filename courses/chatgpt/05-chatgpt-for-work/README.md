# Use ChatGPT for work

**Lesson page:** [automationsquad.ai/learn/chatgpt/chatgpt-for-work/](https://automationsquad.ai/learn/chatgpt/chatgpt-for-work/)  
**Course:** [ChatGPT](../README.md), lesson 5

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to hand ChatGPT a whole job, check the result, and put it on a schedule.

**Have ready:** files for one real job, with names and contact details removed. Work's tools are listed for Plus and up.

## Where each job goes

Since December 14, 2026, Chat and Work are one place on most paid plans. Set the slider to Medium or higher and ChatGPT can make slides, edit cloud files and use its own browser.

| Tool | Best for | Where it is | Uses your allowance? |
| --- | --- | --- | --- |
| Chat on Instant | Quick answers and short writing | Any chat | No, for text replies |
| Work's tools | Reports, slides, research and steps on websites | The same chat, at Medium or higher | Yes |
| [Codex](https://automationsquad.ai/learn/chatgpt/codex/) | Writing, running and testing code | Its own view, with its own history | Yes, the same one |
| [A dot](https://automationsquad.ai/learn/ai-agents/chatgpt-dots/) | Following up all day, with its own memory | The Dot tab, on Plus and up | It has a daily limit. Work it starts in Work or Codex counts |

## Steps

1. **Open a new chat.** Click the model name in the message box and move the slider to **Medium**.
2. **Add your files.** Use **+**. For a connected app, type **@** and pick its plugin.
3. **Say what finished looks like.** And when it must stop and ask you.
4. **Read its plan.** Correct it early, in the same chat.
5. **Check three facts.** Open the source for the biggest number, one date and one name. Then ask "What did you leave out, skip or fail to open?"
6. **Send it yourself.** A finished-looking file can still be wrong.

## Prompt: Turn a sales call into a proposal

Attach your call notes and price list. We wrote it from OpenAI's advice.

```text
Use my call notes and my price list, both attached.
Draft a one-page proposal for [a client who wants weekly office cleaning].
Sections: what they asked for, what we will do, price, start date, what is not included.
Take every price from my price list. If a price is not there, write PRICE NEEDED.
Mark anything the client did not clearly agree to as TO CONFIRM.
Then give me a separate list of questions to ask them. Do not send anything.
```

## How to tell it worked

- Every price matches your price list.
- Missing prices say PRICE NEEDED.
- Nothing was sent.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. The notes were pasted into a normal chat. Shortened.

```text
A quote for cleaning a small accounting office:
- Weekly clean: $140
- Extra bathroom: $15
- Supplies: included
- Total per weekly visit: $155
- Carpet cleaning: PRICE NEEDED
- Exact start date: TO CONFIRM

It listed 11 questions for the client. Two of them:
- What time on Friday evenings should cleaning begin?
- How will we access the office after business hours?

"Nothing has been sent to the client."
```

## If you get stuck

It describes slides but makes no file? You may be on Instant. Move to Medium and ask for the file by type.

## More, when you need it

### Find out what customers keep saying

```text
Read all the customer comments in the attached file.
Make a two-page report for [the owner of a small cafe].
Group the comments into no more than six themes. For each theme give the number of comments, two short examples with their row numbers, and one thing we could change.
Count each comment once. List the ones that fit no theme.
At the end, show that the counts add up to the number of rows in the file.
Do not guess why people feel something if they did not say it.
```

### Put the monthly update together

```text
Attached are this month's and last month's sales exports and my notes.
Write a one-page update for [my business partner].
Show total sales, number of orders and the three biggest changes since last month, with the sums you used.
Say which file and column each number came from.
If the two files use different dates or columns, stop and tell me before you compare them.
Finish with three questions the numbers raise. Do not explain a change unless my notes do.
```

### Check your website for old information

```text
Go through the public pages of [www.example.com].
The correct details are: hours [9 to 5, Monday to Friday], phone [555-0100], price of [a haircut] [$35].
Make a table with the page address, what the page says now, and what it should say.
Also list broken links and any past event or offer.
Look only. Do not fill in forms, sign in or contact anyone.
List any page you could not open.
```

### Write down how a job is done

```text
Here are my rough notes on how we [open the shop each morning].
Turn them into a guide a new hire can follow on their first day.
Use numbered steps, one action in each. Add who to call if a step fails.
Do not fill gaps with what shops usually do. Ask me about each gap, one question at a time, before you write.
End with a ten-line checklist that fits on one page.
```

### How do I put it on a schedule?

Do the job once in a normal chat. When the result is right, say "Run this every Monday at 8 a.m." and name your time zone. Open **Scheduled** to check the time.

| Plan | Active tasks | How often at most | Can an email start it? |
| --- | --- | --- | --- |
| Free | 3 | Once a day | No |
| Go | 3 | Not stated. Plan on once a day | No |
| Plus | 5 | Every hour | Yes |
| Business | 10 | Every hour | Yes |
| Pro | 15 | Every hour | Yes |

```text
Every Monday at 8 a.m. [New York time], prepare my team agenda.
Look at [the Slack channel #orders] and [the Drive folder Team meeting] for the last seven days.
List: decisions we still owe, work that is late, and customers waiting for us. Link each item to its source.
Keep it under 200 words. If you can't open a source, say which one at the top.
If nothing changed, write only: Nothing new this week.
Give me a draft here. Do not post or send it.
```

### Can I close the laptop?

| How you started it | Whose computer | Can yours be off? | Can it use a folder on yours? |
| --- | --- | --- | --- |
| Chat on the web or phone | OpenAI's | Yes | No, uploads only |
| Desktop app, with your files | Yours | No. Keep it on, online and the app open | Yes, with your permission |
| Scheduled task on the web | OpenAI's | Yes | No |
| Scheduled task on a desktop project | Yours | No, and the app must be running | Yes |
| Codex Cloud | OpenAI's | Yes | No |

### Which jobs should I keep?

- Sending money, or changing a supplier's bank details
- Choosing who to hire, fire or refuse
- Final tax, legal or medical decisions
- Anything you couldn't explain to a customer afterward

### Can I save my way of doing it?

Skills are listed for Business, Enterprise, Healthcare and Edu. On other plans, save this in a Project's instructions.

```text
Name: Client proposal
Use it when: I ask for a proposal, quote letter or estimate for a client.
You need: call notes and the current price list. Ask for them if they are missing.
Steps:
1. List what the client asked for, in their words.
2. Match each item to a price. Write PRICE NEEDED if there is none.
3. Draft one page: what we will do, price, start date, what is not included.
4. List open questions.
Never: invent a discount, promise a date I did not give, or send anything.
Before you finish: add up the prices again and show the sum.
```

### When it goes wrong

| What you see | Likely reason | Try this |
| --- | --- | --- |
| No Work tab | It merged with Chat | Click the model name and choose **Medium** |
| It describes slides but makes no file | You may be on Instant | Move to **Medium** and ask for the file by type |
| A tool is missing in a Project | Shared and project-only memory Projects can limit tools | Use a normal chat for that job |
| It stopped halfway | It needs an answer, a sign-in or an approval, or you hit a limit | Reopen the chat, then look at **Usage** |
| It can't change a file on your computer | On the web it reads a copy | Use the desktop app and allow one folder |
| A scheduled run failed | The computer was off, or the run needed access it doesn't have | Open **Scheduled**, read the run, then do it once by hand |
| The option is missing at work | An admin controls it | Ask the workspace owner about your role |

## Sources

- OpenAI: Bringing Chat and Work together: https://help.openai.com/en/articles/20001733-bringing-chat-and-work-together-in-chatgpt
- OpenAI: Agentic tools in ChatGPT: https://help.openai.com/en/articles/20001275-agentic-tools-in-chatgpt
- OpenAI: Managing usage in ChatGPT and Codex: https://help.openai.com/en/articles/20001516-managing-usage-with-gpt-6-astra-in-chatgpt-and-codex
- OpenAI: Use ChatGPT for work: https://learn.chatgpt.com/docs/get-started-with-work.md
- OpenAI: Long-running work: https://learn.chatgpt.com/docs/long-running-work.md
- OpenAI: Scheduled tasks, product docs: https://learn.chatgpt.com/docs/automations?surface=web
- OpenAI: Scheduled tasks, plan limits: https://help.openai.com/en/articles/10291617-scheduled-tasks-in-chatgpt
- OpenAI: ChatGPT release notes: https://help.openai.com/en/articles/6825453-chatgpt-release-notes
- OpenAI: Skills in ChatGPT: https://help.openai.com/en/articles/20001066-skills-in-chatgpt
- OpenAI: Plugins in ChatGPT: https://help.openai.com/en/articles/20001256-plugins-in-chatgpt
- OpenAI: Managing app permissions: https://help.openai.com/en/articles/20001495-managing-app-permissions-in-chatgpt
- OpenAI: Projects in ChatGPT: https://help.openai.com/en/articles/10169521-projects-in-chatgpt
- OpenAI: Getting started with your dot: https://help.openai.com/en/articles/20001530-getting-started-with-your-dot
- OpenAI: Choosing a model: https://help.openai.com/en/articles/20001354-choosing-a-model-in-chatgpt
- ChatGPT: plans and prices: https://chatgpt.com/pricing/
- OpenAI: Business pricing: https://openai.com/business/pricing/

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. Facts checked December 26, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/chatgpt/chatgpt-for-work/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

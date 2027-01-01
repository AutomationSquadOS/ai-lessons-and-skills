# Get started with AI as a project manager

**Lesson page:** [automationsquad.ai/learn/ai-for-project-managers/getting-started/](https://automationsquad.ai/learn/ai-for-project-managers/getting-started/)  
**Course:** [AI for project managers](../README.md), lesson 1

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to hand AI the paperwork and keep the judgment calls.

**Have ready:** one project's goal, end date and rough plan.

## It knows projects. It doesn't know yours.

AI has read a million project plans, so it's good at spotting what people forget. It doesn't know that legal takes three weeks or that your tester is out in March. Ask it for the gaps, then fill them with what you know.

| Good job for AI | Keep it with you |
| --- | --- |
| List tasks people forget | Who does them |
| Turn notes into a report | Whether it's red, yellow or green |
| Suggest risks | Which ones matter here |
| Draft the awkward email | The talk before the email |
| Do the sums on an estimate | The numbers that go in |

## Steps

1. **Pick one app.** Open [ChatGPT](https://chatgpt.com), [Claude](https://claude.ai) or [Gemini](https://gemini.google.com). Use your company's approved one if there is one.
2. **Choose a real project.** One that's going on now, described without names.
3. **Send the request below.** It looks for holes. It doesn't write a new plan.
4. **Take three findings to the team.** Ask "are we missing this?" They'll know in a minute.

## Prompt: What did we forget?

Use roles instead of names, and leave out the client.

```text
Look for gaps in my project plan. Don't rewrite it.

Goal: [what will be true when it's done]
End date, and why that date: [date, reason]
Who's on it: [roles, and how much time each has]
The plan so far: [paste the task list]

1. List tasks that projects like this usually need and that I don't have. Look at approvals, testing, training, handover, data clean-up and holidays.
2. List tasks that can't start until something else is done, where I haven't said so.
3. List words in my goal that two people could read differently.
4. Ask me the five questions whose answers would change the plan most.

Mark each item as "almost always needed" or "depends". Don't guess how long things take.
```

## How to tell it worked

- The team agreed on at least one missing task.
- You know why the end date is the end date.
- Nothing you typed names a person or a client.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Our summary of a long answer. The project was a clinic moving to a new booking system by March 31.

```text
Tasks that were missing. "Almost always needed":
- Name one owner, and who approves the switch
- Clean up duplicate patient records and back them up
- Test booking, canceling and moving appointments
- Plan what happens if the new system fails
"Depends":
- Cover for people in training
- Telling patients that booking is changing

Can't start until: calendars need the doctors' hours agreed first. The switch needs testing and approval first.

A word people read differently: "uses". Installed, used sometimes, or the only system?

Its first question: "What exactly must be working by March 31 for you to consider the project successful?"
```

## If you get stuck

Forty generic items? Say "only the five most likely to hurt this project".

## More, when you need it

### How many project managers work with AI?

The Association for Project Management in the UK published a survey of 1,000 project professionals in September 2025. 70% said their organization uses AI, up from 36% two years before. The top worry among users was a lack of know-how and training, at 49%.

### Will it replace project managers?

It can take over a good part of the typing. It can't sit with a worried sponsor or get two teams to agree. If your job is mostly updating a chart, use the time you save to do more of the other part.

### Does it work with Jira, Asana or Trello?

Some apps connect directly, and several project tools have AI built in. Ask who owns the account before you connect anything. For the general idea, see [connect your apps](https://automationsquad.ai/learn/claude/connect-your-apps/).

## Sources

- Association for Project Management, September 2025: AI use nearly doubles: https://www.apm.org.uk/news/ai-use-in-project-management-nearly-doubles-in-just-two-years-apm-survey-finds/

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the Association for Project Management, a state law survey, NPR and a project management reference, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. Your company's method and contracts win.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the Association for Project Management, a state law survey, NPR and a project management reference, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. Your company's method and contracts win. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-project-managers/getting-started/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

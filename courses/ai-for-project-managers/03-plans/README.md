# Turn a goal into a plan

**Lesson page:** [automationsquad.ai/learn/ai-for-project-managers/plans/](https://automationsquad.ai/learn/ai-for-project-managers/plans/)  
**Course:** [AI for project managers](../README.md), lesson 3

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to go from one sentence to a first plan the team can argue with.

**Have ready:** a goal, a sponsor and a rough end date.

## Draft it fast, then let the team break it

A blank page gets silence. A wrong plan gets opinions. Let AI make the wrong plan in five minutes, then put it in front of the people who'll do the work and watch them fix it.

## Steps

1. **Write what done looks like.** One sentence someone could check with their eyes.
2. **Send the request below.** It breaks the goal into pieces you can hand over.
3. **Cross out what's silly.** There will be some.
4. **Walk through it with the team.** Ask "what's wrong with this?", not "does this look okay?"
5. **Put names on it together.** People keep promises they made out loud.

## Prompt: A first plan to argue with

Roles, not names. A made-up client is fine.

```text
Draft a first project plan for my team to correct.

Done means: [one checkable sentence]
Not included: [what we won't do]
Team: [roles and days a week for each]
Fixed dates: [list]
Things we wait on others for: [list]

1. Break it into 4 to 7 results, not phases. Each is something you could show someone.
2. Under each, 3 to 6 tasks. Each task starts with a verb and has one role as owner.
3. For each task, say what has to be finished first.
4. Mark the chain of tasks that decides the end date, as you see it. I'll check.
5. List the three places where I'm most likely to be wrong.

Don't give durations. My team will do that. Show it as a table I can paste into a spreadsheet.
```

## How to tell it worked

- Every task has a verb and one owner.
- The team changed at least five things.
- You can say what isn't included.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened from a table of six results. The job was a new phone system for 40 people.

```text
Result 2: Confirmed outside arrangements
- Submit the number transfer request. Owner: IT lead. Needs first: the call list and an approved spec
- Get into the wiring closet. Owner: project manager. Needs first: nothing
- Confirm the transfer date with the phone company. Owner: project manager

The chain that decides the end date: agree the spec, book the number move, move the numbers, check live calls, switch off the old system.

Where I'm most likely wrong:
1. The number move may not be the slowest part. Getting into the closet could be.
2. Staff may not be able to log in before the numbers move. That would change the order.
3. Seven person-days a week is tight.
```

## If you get stuck

Tasks too big? Ask it to split anything that would take one person more than a week.

## More, when you need it

### Write a one-page brief first

If you can't get a sponsor to agree to one page, the plan won't save you.

```text
Help me write a one-page project brief. Ask me one question at a time, eight at most, then write it.
Sections: why now, what done looks like, what we won't do, who decides, what it costs in people's time, the biggest risk.
Under 300 words. If my answer is vague, ask again. Mark anything I didn't answer as [OPEN].
```

### Break work down for a software team

The team should size it, not AI.

```text
Split this feature into small pieces of work that could each be finished in one to three days.
Feature: [describe it, no client names]
For each: what the user can do afterward, how we'd check it works, and what it depends on.
Put the piece that teaches us the most first. Don't estimate the size.
```

## Sources

- Association for Project Management: where AI helps most, by users: https://www.apm.org.uk/news/ai-use-in-project-management-nearly-doubles-in-just-two-years-apm-survey-finds/

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the Association for Project Management, a state law survey, NPR and a project management reference, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. Your company's method and contracts win.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the Association for Project Management, a state law survey, NPR and a project management reference, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. Your company's method and contracts win. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-project-managers/plans/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

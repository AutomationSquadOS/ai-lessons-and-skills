# Meetings that end with owners

**Lesson page:** [automationsquad.ai/learn/ai-for-project-managers/meetings/](https://automationsquad.ai/learn/ai-for-project-managers/meetings/)  
**Course:** [AI for project managers](../README.md), lesson 6

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to turn messy notes into decisions, owners and dates the same day.

**Have ready:** your notes from a recent meeting, with names swapped for roles.

## Write down decisions, not discussion

Nobody rereads who said what. They need to know what was decided, who's doing what and by when. AI is quick at pulling that out. It's also quick to invent an owner, so make it leave blanks.

## Steps

1. **Name the decision first.** If there isn't one to make, send an update instead.
2. **Take rough notes.** Mark D for a decision and A for an action as you go.
3. **Send the request below.** It makes the summary and lists what's unclear.
4. **Fill the blanks before you send.** Ask "Who's got this one?" in the chat, not next week.
5. **Send it within the hour.** Ask people to correct it by tomorrow.

## Prompt: Notes to decisions and actions

Roles, not names, unless your tool is approved for this.

```text
Turn these meeting notes into a summary people will act on.

1. Decisions: one line each, and who made it
2. Actions: what, who, by when. Start each with a verb
3. Open questions, and who can answer them
4. Anything that sounded agreed but wasn't clearly decided

Rules:
- Only what's in the notes
- If an action has no owner or date, write [WHO?] or [WHEN?]. Never fill it in
- Leave out who argued with whom, jokes and side talk
- Under 200 words

Notes:
[paste]
```

## How to tell it worked

- Every action has an owner you heard say yes.
- The "sounded agreed" list caught something.
- Someone who missed it knows what to do.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. The whole answer, in list form. The notes were invented and left out some owners and dates on purpose.

```text
1. Decisions
- Use the blue layout. Design Lead.

2. Actions
- Fix the login page. Dev, Thursday
- Inform Support about the new menu. [WHO?] [WHEN?]
- Check the budget. Finance Lead, [WHEN?]

3. Open questions
- Does Legal need to review the form? [WHO?]

4. Apparent agreement, not confirmed
- Moving the launch to March 9 received general support, but no final decision was recorded.
```

## If you get stuck

Lots of [WHO?] marks? The notes are fine. The meeting ended too early. Keep the last five minutes for owners.

## More, when you need it

### Plan the meeting

Best sent the day before.

```text
Plan a [30]-minute meeting. The decision we need: [one line].
Who's coming, by role: [list]. What they disagree about: [one line]
Give me an agenda with minutes that add up, what people should read first (two minutes at most), an opening line, and a fallback if we can't decide.
If this should be an email instead, say so and write the email.
```

### Follow up without nagging

Short, specific, easy to answer.

```text
Write a message to a teammate whose task is [number] days late. No names.
The task: [one line]. What's waiting on it: [one line].
Under 50 words. Assume something got in the way. Ask what they need, and give two choices: a new date, or handing it over.
```

## Sources

- Justia: recording calls and conversations, 50-state survey: https://justia.com/50-state-surveys/recording-phone-calls-and-conversations

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the Association for Project Management, a state law survey, NPR and a project management reference, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. Your company's method and contracts win.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the Association for Project Management, a state law survey, NPR and a project management reference, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. Your company's method and contracts win. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-project-managers/meetings/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

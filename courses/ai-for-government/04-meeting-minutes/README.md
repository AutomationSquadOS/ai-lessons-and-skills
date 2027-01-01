# Minutes without the long night

**Lesson page:** [automationsquad.ai/learn/ai-for-government/meeting-minutes/](https://automationsquad.ai/learn/ai-for-government/meeting-minutes/)  
**Course:** [AI for government](../README.md), lesson 4

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to get from a recording to draft minutes you can stand behind.

**Have ready:** the agenda, and a transcript or your notes from an open meeting.

## What was done, not what was said

Most of us write too much. Action minutes record the motion, who made it, who voted how, and what happened. They leave out who sighed. Check your state first, though. Massachusetts, for one, wants enough on the discussion that someone who wasn't there can follow it.

- **Always:** body, date, time, place, who was there and who wasn't.
- **Each motion:** the words, who moved it, who seconded it, the vote by name if you need it, passed or failed.
- **Closed session:** when it started and ended, and the reason you're allowed to give.

## Steps

1. **Fill in the top of the [minutes template](https://automationsquad.ai/learn-files/ai-for-government/meeting-minutes.md).** Date, place, who's there. You know this part. AI doesn't.
2. **Send the request below.** With the agenda and the transcript of the open part only.
3. **Check every motion against the recording.** The words, the names, the count. All of them.
4. **Mark it DRAFT.** It isn't the record until the body approves it.
5. **Ask the clerk what to keep.** The transcript may be a record too.

## Prompt: Draft the action minutes

Open session only. Nothing from a closed one.

```text
Draft action minutes for a public meeting. Use only what I paste.

Body: [council, board, commission]
Members: [names, as they should appear]
Agenda: [paste]
Transcript or notes, open session only: [paste]
Style: [action minutes only, or action minutes plus two sentences on each discussion]

For each agenda item write: the item, what was presented and by whom, the motion word for word, who moved, who seconded, the vote, and the result.

Rules:
- If you can't tell who moved, who seconded or how someone voted, write [CHECK: what's unclear, and the time in the transcript]. Never guess
- A suggestion isn't a motion. If it's not clear a vote was taken, say so
- Don't say who was angry, and don't quote anyone except for motions
- For public comment write how many people spoke and the topics. No home addresses
- Keep the order of the agenda

Then list: every CHECK in order, agenda items with nothing in the transcript, and promises somebody made, with who and by when.
```

## How to tell it worked

- Every motion has a mover, a second and a result.
- No [CHECK] is left.
- You listened to each vote yourself.

An example written by Automation Squad, not a real result:

```text
5. Mower for the parks crew

Parks director presented two quotes.

Motion: to buy the mower from the second quote for no more than $14,200, from the equipment fund.
Moved: Ortiz. Second: [CHECK: two people spoke at 0:41:10].
Vote: 4 yes, 1 no (Hale).
Result: passed.

6. Public comment
Three people spoke, about parking and the library's hours.

CHECK
1. Who seconded item 5? 0:41:10
2. Item 7 is on the agenda, but not in the transcript. Was it moved to next time?

Promised: Ortiz will ask about the warranty before Friday.
```

## If you get stuck

Is it mixing up two members? Put each person's name before what they said for the first ten lines, then try again.

## More, when you need it

### Can a bot just listen in?

Ask your attorney about recording rules first, because some states want everyone to agree. Keep it out of closed sessions. And its summary isn't your minutes: general notetakers can mix up a motion with somebody thinking out loud.

### How long do we have to post them?

Your state says. In Massachusetts, open session minutes should be approved within the next three meetings or 30 days, whichever is later. Look up yours, and put the date in your calendar when the meeting ends.

### What does Minnesota ask for?

At least the subject of each motion, who made it and who seconded it, the roll call vote, and whether it passed. It's a good short list to borrow if your state's is vague.

### Notes from a staff meeting?

That's easier. Use the [notes into minutes prompt](https://automationsquad.ai/learn/ai-for-executive-assistants/briefings-and-minutes/) from our assistants' course.

## Sources

- MRSC: action minutes: https://mrsc.org/stay-informed/mrsc-insight/august-2023/action-minutes
- Massachusetts Attorney General: minutes checklist (PDF): https://www.mass.gov/doc/110624-oml-minutes-checklist/download
- Minnesota State Auditor: meeting minutes (PDF): https://www.auditor.state.mn.us/media/i3jpm3am/meeting-minutes.pdf
- Route Fifty: AI notetakers and public meetings: https://www.route-fifty.com/artificial-intelligence/2026/08/beyond-note-taker-what-city-managers-should-demand-meeting-intelligence/415169/

This course was written with AI help, using Claude, which Anthropic makes. The facts come from US federal rules, state agencies, the University of North Carolina's School of Government, Harvard's procurement guides, national surveys and the other sources listed at the end of each lesson. The prompts and examples are ours, the towns and numbers in them are invented, and the prompts have not been run. It isn't legal, tax or procurement advice. Your state's law comes first, and your attorney knows it.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from US federal rules, state agencies, the University of North Carolina's School of Government, Harvard's procurement guides, national surveys and the other sources listed at the end of each lesson. The prompts and examples are ours, the towns and numbers in them are invented, and the prompts have not been run. It isn't legal, tax or procurement advice. Your state's law comes first, and your attorney knows it. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-government/meeting-minutes/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

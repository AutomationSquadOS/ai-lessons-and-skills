# A calendar that works

**Lesson page:** [automationsquad.ai/learn/ai-for-executive-assistants/calendar/](https://automationsquad.ai/learn/ai-for-executive-assistants/calendar/)  
**Course:** [AI for executive assistants](../README.md), lesson 4

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to plan a week around what matters, and untangle a clash across time zones.

**Have ready:** next week's calendar on your own screen, not pasted anywhere.

## Protect the work, then place the meetings

Start with what only they can do this week. Put that in the hours they're sharpest. Fit the rest around it. AI helps you think it through with made-up labels. You check every time zone, because AI gets those wrong.

## Steps

1. **Turn the week into labels.** "Board prep, 2 hours". "Vendor call, 30 minutes". No names or places.
2. **Send the request below.** It suggests a layout and what to cut.
3. **Check times yourself.** Use your calendar's own time zone view. Clocks change on different dates in the US and Europe.
4. **Offer three times, not a question.** "Tuesday 10, Wednesday 2 or Thursday 9, all New York time."
5. **Look back on Friday.** What got moved twice? Fix that kind of meeting.

## Prompt: Lay out the week

Labels only. No names, companies or addresses.

```text
Help me plan my executive's week. I'm using labels, not real names.

Working hours: [such as 8 to 5, New York time]
Best focus time: [such as before 11]
Must happen this week: [label, length, any fixed time]
Would like to happen: [label, length]
Rules: [such as no meetings before 9, 15 minutes between calls, lunch]

1. Suggest a layout for Monday to Friday as a table
2. Leave one free hour a day for surprises
3. List what doesn't fit, and which items could be shorter, an email or someone else's
4. Point out any day that would wear a person out
5. Add up the hours for each day and show the sum

If two things clash, don't choose. Give me the trade-off in one line.
```

## How to tell it worked

- The most important work has a protected slot.
- Each day's hours add up when you check them.
- You have a list of things to shorten.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened. We checked the daily sums.

```text
Monday: 8-9 Board prep, 9-10 Team meeting, 10:15-10:45 Hiring chat
Tuesday: 8-10 Board prep, 10-11 Podcast, 1-1:30 Hiring chat
Wednesday: 10-11:30 Budget review, 11-11:45 Client A. CLASH
Thursday: 9-12 Site visit, 1-1:30 Hiring chat
Friday: 9-9:30 Hiring chat, no afternoon meetings
One free hour is held every day.

Trade-off: keep Budget review at 10 and move Client A to 1 pm, or keep Client A at 11 and move Budget review to 1 pm.

Most tiring day: Thursday. Avoid adding another demanding meeting that afternoon.

Planned hours: 2.5 + 3.5 + 2.25 + 3.5 + 0.5 = 12.25
```

## If you get stuck

It put two things at the same time? Ask it to list each day in time order and check for overlaps.

## More, when you need it

### Say no to a meeting

Offer something smaller.

```text
Someone wants [60] minutes with my executive about [topic, no names].
Write a reply that offers a smaller step instead: [a written question / 15 minutes / a colleague by role].
Under 60 words, warm, no made-up reason.
Add two questions that would help me judge if a meeting is worth it.
```

### Check a time zone

Don't ask AI. Use your calendar's world clock or search "3 pm London in Chicago on March 12". The date matters. For a few weeks each spring and fall, the usual gap between the US and Europe is an hour off.

## Sources

- ASAP, May 2026: AI and administrative professionals: https://www.asaporg.com/articles/the-ai-conversation-is-missing-something-about-administrative-professionals/

This course was written with AI help, using Claude, which Anthropic makes. The facts come from a professional association, a state law survey and news reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. Your company's policies win.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from a professional association, a state law survey and news reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. Your company's policies win. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-executive-assistants/calendar/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

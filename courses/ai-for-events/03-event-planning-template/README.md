# A planning checklist that counts backward

**Lesson page:** [automationsquad.ai/learn/ai-for-events/event-planning-template/](https://automationsquad.ai/learn/ai-for-events/event-planning-template/)  
**Course:** [AI for events and venues](../README.md), lesson 3

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to turn a date into a list of what to do this week.

**Have ready:** the date, even a rough one.

## Start at the day and walk backward

Most checklists have 90 lines and no dates. Then everything feels late. Start at the event and go back. What has to be true the night before? The week before? You'll see that only a few things are urgent, and they're rarely the ones you worry about.

| When | What must be done |
| --- | --- |
| 6 months out | Why, how many, how much. Place and date booked |
| 4 months | Food, music, anything that sells out |
| 2 months | Invitations out. Insurance and permits checked |
| 1 month | First run of show. Chase the answers |
| 1 week | Final count to the kitchen. Call every vendor |
| Day before | Walk the room. Print everything |
| Day after | Thank people. Send the survey |

## Steps

1. **Open the [planning checklist](https://automationsquad.ai/learn-files/ai-for-events/event-planning-checklist.md).** Put your date on top.
2. **Cross out what doesn't fit.** Be rough.
3. **Send the request below.** It puts real dates on what's left.
4. **Give each line one name.** "We" never does anything.
5. **Look at it every Monday.** Only this week's lines.

## Prompt: Put dates on my checklist

Have less time than the checklist says? Tell it. That's normal.

```text
Turn my event checklist into dates, working backward from the day.

Event: [type], [number] people, on [weekday, date]
Today is: [date]
Already done: [list]
My helpers: [jobs or initials]
Days nobody can work: [holidays, trips]
My list:
[paste]

1. Give each job a "must be done by" date. Say what depends on it
2. If there's less time than usual, tell me what to do out of order and what to drop. Don't squeeze everything in
3. Show the three jobs where one day late hurts most
4. Suggest one owner for each job from my helpers. Nobody gets more than a third of them
5. Then show me ONLY this week, as a list I can tick

Rules: check the weekday for each date, and tell me if you're unsure. Don't invent deadlines for permits or the venue. Write [ASK THE VENUE] there.
```

## How to tell it worked

- Every job has a date and one name.
- You checked three weekdays on a real calendar.
- This week has fewer than ten lines.

An example written by Automation Squad, not a real result:

```text
THIS WEEK (by Friday, March 5)
[ ] Sign with the caterer. Owner: you
[ ] Ask two bands for June 12. Owner: R.
[ ] Liquor permit: [ASK THE CITY how long it takes]. Owner: you

ONE DAY LATE HURTS MOST
1. The tent. June is busy.
2. The permit.
3. The final count.

DROP IT: printed programs. You have 14 weeks, not 24.
```

## If you get stuck

Only three weeks left? Place, food, sound, invitations. In that order. Skip the rest.

## More, when you need it

### Do I need a permit?

Maybe: for alcohol, a tent, a closed street, a food truck or loud music. Cities differ a lot. Ask the venue first, then the city. Don't take a chatbot's word for it.

### Is a spreadsheet better?

If several people work on it, yes. Ask AI to turn the list into a table with date, job, owner and done, and paste it into Google Sheets. There's more in [project plans](https://automationsquad.ai/learn/ai-for-project-managers/plans/).

### How long does a big event take to plan?

It depends on the place. Popular halls go first, so ask about dates before you plan anything else.

## Sources

This course was written with AI help, using Claude, which Anthropic makes. The facts come from The Knot, Cvent, Amadeus, PCMA, the ADA National Network, the NIAAA, Ohio's attorney general and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, Copperline Events is invented, and the prompts have not been run. It isn't legal, insurance or medical advice.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from The Knot, Cvent, Amadeus, PCMA, the ADA National Network, the NIAAA, Ohio's attorney general and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, Copperline Events is invented, and the prompts have not been run. It isn't legal, insurance or medical advice. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-events/event-planning-template/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

# Who works Saturday

**Lesson page:** [automationsquad.ai/learn/ai-for-retail/staff-schedule/](https://automationsquad.ai/learn/ai-for-retail/staff-schedule/)  
**Course:** [AI for retail](../README.md), lesson 8

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to draft next week's schedule and spot the gaps before you post it.

**Have ready:** your opening hours, your busy hours and when people can't work.

## Start with the busy hours, not the people

Most schedules begin with names. Begin with the door instead: how many people do you need at 11 on Saturday? Then fit the names in. Use initials, and leave out why somebody can't come in.

## Steps

1. **Find your busy hours.** Your till has sales by hour.
2. **Send the request below.** Initials only. No reasons, no ages.
3. **Count it yourself.** Hours for each person, and who closes then opens. AI miscounts.
4. **Fill in the [weekly schedule](https://automationsquad.ai/learn-files/ai-for-retail/weekly-schedule.csv).** Put it up, and ask who sees a problem.

## Prompt: Draft next week's shop schedule

You check it. Then you post it.

```text
Draft a schedule for a small shop. Week of [date].

Open: [hours for each day]. Somebody must be in [ ] minutes before and after.
People needed: [for example, 1 on weekday mornings, 2 from 3 to 6, 3 on Saturday 11 to 4]
Team, by initials: [initials, most and fewest hours, times they can't work, who can open, who can close]
Last week's closers and weekend shifts: [so we share them]
Our rules on breaks and notice: [type them in]

1. Make a table with days across and people down
2. Under it, list every hour where we're short. Don't hide a gap by stretching somebody
3. Add up the hours for each person and show the sum
4. List anybody who closes one night and opens the next morning
5. Say who got the worst shifts, so I can swap next week

Don't guess what the law says. Ask me if a rule is missing.
```

## How to tell it worked

- Every busy hour is covered, or you can see that it isn't.
- You added up the hours yourself.
- People got it in time to plan their week.

An example written by Automation Squad, not a real result:

```text
| | Fri | Sat | Sun |
| AK | 9 to 3 | 10 to 4 | off |
| JM | 2 to 7 | 11 to 7 | 12 to 5 |
| RS | off | 10 to 4 | 12 to 5 |

Short: Friday 3 to 6. You asked for 2 and I have 1.

Hours, Friday to Sunday: AK 12, JM 18, RS 11.

Close then open: JM closes Saturday and opens Sunday.

Worst shifts: JM again. Swap next week.

Missing: you didn't say how long a break is.
```

## If you get stuck

Is somebody always short of hours? Ask for a second version that fixes only that, and look at what it breaks.

## More, when you need it

### Is there a law about notice?

In some places. In New York City, a retail employer under the city's Fair Workweek Law must give the schedule 72 hours before the first shift and can't use on-call shifts. Oregon has a statewide law for some employers, and cities such as Chicago, Los Angeles, Philadelphia, San Francisco and Seattle have their own. Many only cover bigger companies. Check your city or state labor office.

### Can I use Square or Homebase instead?

If your till has scheduling, use it. It knows who clocked in, and it can text people. The chat is good for the first draft, or when a tool costs more than it saves.

### Two people want the same Saturday off

That's yours to decide. AI can count who had the last one. Don't tell it why they're asking, and don't let it pick.

## Sources

- New York City: Fair Workweek for retail employers: https://www.nyc.gov/site/dca/businesses/fair-workweek-retail-employers.page
- Fisher Phillips: scheduling laws and retailers, April 2026: https://www.fisherphillips.com/en/insights/insights/predictive-scheduling-laws-are-a-growing-challenge-for-retailers

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the FTC, New York City, Google, Square, Shopify, the National Retail Federation and the other sources listed at the end of each lesson. The prompts and examples are ours, the shops and numbers in them are invented, and the prompts have not been run. It isn't legal, tax or accounting advice.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the FTC, New York City, Google, Square, Shopify, the National Retail Federation and the other sources listed at the end of each lesson. The prompts and examples are ours, the shops and numbers in them are invented, and the prompts have not been run. It isn't legal, tax or accounting advice. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-retail/staff-schedule/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

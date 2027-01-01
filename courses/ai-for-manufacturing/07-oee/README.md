# Where the hours went

**Lesson page:** [automationsquad.ai/learn/ai-for-manufacturing/oee/](https://automationsquad.ai/learn/ai-for-manufacturing/oee/)  
**Course:** [AI for manufacturing](../README.md), lesson 7

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to work out OEE for one machine and see which loss to fix first.

**Have ready:** yesterday's count for one machine, and a guess at how long it stood still.

## You were open 450 minutes. You made 321 minutes of good parts.

That's the example on this page, and it's an OEE of 71.3%. The score isn't the useful part. This is: stops took 65 minutes, running slow took 55, and bad parts took 9. So stop arguing about scrap and go find out why it keeps stopping.

## Steps

1. **Pick one machine.** The one everybody waits for.
2. **Fill in the calculator.** It's [on this page](https://automationsquad.ai/learn/ai-for-manufacturing/oee/#tool). One shift is enough to start.
3. **Write down every stop for a week.** Time, minutes, reason. A clipboard works.
4. **Send the request below with the log.** It groups the reasons. You decide what to fix.

## Prompt: What keeps stopping this machine?

Paste the log as it is, spelling mistakes and all.

```text
This is a week of stops for one machine. Each line has the date, the minutes and what the operator wrote: [paste]

Planned minutes that week: [number]. From a calculator: OEE [ ]%, minutes lost to stops [ ], running slow [ ], bad parts [ ].

1. Group the stops by reason. Use the operators' words for the group names. Put anything unclear in "Ask"
2. Make a table: reason, how many times, total minutes, share of all stop minutes. Show the totals so I can check they match mine
3. Point out which one is biggest by minutes and which happens most often. They may not be the same
4. For the top two, give me three questions to ask the operators. Don't tell me the cause
5. Say what's missing from this log that would make next week's better

Count only what's in the log. Don't add an industry average, and don't blame a shift or a person.
```

## How to tell it worked

- You know which of the three losses is biggest.
- The stop minutes add up to your own total.
- You fixed one reason and measured again.

An example written by Automation Squad, not a real result:

```text
| Reason | Times | Minutes | Share |
| Waiting for material | 6 | 142 | 44% |
| Tool change | 11 | 88 | 27% |
| "Alarm again" | 9 | 54 | 17% |
| Ask | 4 | 40 | 12% |
| Total | 30 | 324 | 100% |

Biggest: waiting for material. Most often: tool changes.

Ask the operators:
1. Who do you tell when you're low, and how?
2. How low is it when you tell them?
3. Is it the same material each time?

Next week: write the alarm number, not "alarm again".
```

## If you get stuck

Is "performance" over 100%? Your ideal cycle time is set too slow, or a count is off. Time ten parts when it's running well.

## More, when you need it

### What does OEE mean?

Overall equipment effectiveness. It's three numbers multiplied: how much of the planned time it ran, how close to full speed, and how many parts were good. Breaks you planned don't count against you.

### What's a good OEE?

People quote 85% as world class. OEE.com says that came from one 1984 book and isn't a universal standard, and that most manufacturers are closer to 60%. Beat your own number from last month.

### Should I pay people on it?

Don't. They'll find out fast which stops not to write down, and then your log is fiction. Use it to fix the machine, not to rank the people.

### Do I need software?

Not to begin. Do it on paper for a month on one machine. If you're fixing things and want it live, then look at a machine monitor. To draw the chart each week, use [Claude in Excel or Sheets](https://automationsquad.ai/learn/claude/docs-and-sheets/).

## Sources

- Lean Production: OEE and its formulas: https://www.leanproduction.com/oee/
- OEE.com: where 85% came from: https://www.oee.com/world-class-oee/

This course was written with AI help, using Claude, which Anthropic makes. The facts come from OSHA, the Bureau of Labor Statistics, ASQ, NIST, the federal rules and the other sources listed at the end of each lesson. The prompts and examples are ours, the shops and parts in them are invented, and the prompts have not been run. It isn't legal, export or safety advice.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from OSHA, the Bureau of Labor Statistics, ASQ, NIST, the federal rules and the other sources listed at the end of each lesson. The prompts and examples are ours, the shops and parts in them are invented, and the prompts have not been run. It isn't legal, export or safety advice. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-manufacturing/oee/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

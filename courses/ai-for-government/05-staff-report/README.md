# A staff report they'll read

**Lesson page:** [automationsquad.ai/learn/ai-for-government/staff-report/](https://automationsquad.ai/learn/ai-for-government/staff-report/)  
**Course:** [AI for government](../README.md), lesson 5

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to write a report with the ask on top and the cost where people look for it.

**Have ready:** one item for the next agenda, and the real cost of it.

## Put the ask on top

Your council got 180 pages on Friday. They'll read yours on Monday night, at the kitchen table. So the first thing they see should be the exact words you want them to vote on, and the second thing should be what it costs.

| Part | What goes in |
| --- | --- |
| Recommendation | The exact motion, word for word |
| Short version | Three sentences: what, why now, how much |
| Background | Only what they need to decide |
| Options | Two or three, with what each one costs, and doing nothing |
| Money | Total, which fund, in the budget or not, and next year's cost |
| Attachments | The long stuff |

## Steps

1. **Write the motion first.** If you can't, the report isn't ready.
2. **Fill in the [staff report](https://automationsquad.ai/learn-files/ai-for-government/staff-report.md).** Your facts. AI doesn't know what the fund has in it.
3. **Send the request below.** It asks what the council will ask.
4. **Open every source yourself.** Every one. No exceptions.
5. **Have finance read the money part.** Before it goes in the packet.

## Prompt: Read my report like a tired council member

For reports that will be public. Nothing from a closed session.

```text
You're on a small town council. It's 10 at night and this is item 9 of 14. Read my draft staff report.

[paste]

1. In one sentence, say what I'm asking you to vote on. If you can't, tell me why
2. List the eight questions you'd ask me at the meeting, hardest first. Mark each one ANSWERED (quote the line) or NOT ANSWERED
3. Check the money: total cost, which fund, in the budget or not, cost every year after this, what happens if we wait. Mark what's missing
4. Is "do nothing" treated fairly? Say what's unfair about how I wrote the options
5. List every number, date, law and source in the draft, so I can check each one. Don't check them for me and don't add any
6. Show me the five longest sentences and a shorter version of each
7. Flag words residents won't know

Don't write a recommendation for me. Don't add facts. Don't tell me it's good.
```

## How to tell it worked

- The motion is the first thing on the page.
- Next year's cost is in there.
- You opened every source.

An example written by Automation Squad, not a real result:

```text
You want me to vote to: replace the pump at the north well for $61,400.

Hardest questions
1. What happens if we wait until July? NOT ANSWERED
2. Is this in the budget? ANSWERED: "from the water reserve"
3. How much is left in the reserve after this? NOT ANSWERED
4. Who else gave a price? NOT ANSWERED

Doing nothing: you gave it one line, and the line is "not recommended". Say what the risk is.

Check these yourself: $61,400, 1998, 340 homes, the state rule in paragraph 4.
```

## If you get stuck

Did it add a law or a study you didn't give it? Take it out. If you need one, find it yourself.

## More, when you need it

### Draft a resolution too

AI can put it in the usual shape. Your attorney makes it right.

```text
Put these facts in the shape of a resolution for a [town council]: a title, short WHEREAS lines, then BE IT RESOLVED with numbered actions.
Facts: [list]
What the council would do: [exact action, amount, fund, who signs]
Use only my facts. Don't cite a law. Where one is needed, write [ATTORNEY: law]. Under 250 words. Then list what an attorney should check.
```

### How long should it be?

Two pages for most things. If yours goes past five, put a summary at the front. San Rafael, California tells its staff to do the same.

### "Staff feels"

Leave feelings out. "Staff recommends" or "staff found" is stronger, and it makes you say what you found.

## Sources

- City of San Rafael: how to write a staff report: https://employees.cityofsanrafael.org/write-staff-report

This course was written with AI help, using Claude, which Anthropic makes. The facts come from US federal rules, state agencies, the University of North Carolina's School of Government, Harvard's procurement guides, national surveys and the other sources listed at the end of each lesson. The prompts and examples are ours, the towns and numbers in them are invented, and the prompts have not been run. It isn't legal, tax or procurement advice. Your state's law comes first, and your attorney knows it.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from US federal rules, state agencies, the University of North Carolina's School of Government, Harvard's procurement guides, national surveys and the other sources listed at the end of each lesson. The prompts and examples are ours, the towns and numbers in them are invented, and the prompts have not been run. It isn't legal, tax or procurement advice. Your state's law comes first, and your attorney knows it. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-government/staff-report/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

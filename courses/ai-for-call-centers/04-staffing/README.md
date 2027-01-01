# How many people do you need?

**Lesson page:** [automationsquad.ai/learn/ai-for-call-centers/staffing/](https://automationsquad.ai/learn/ai-for-call-centers/staffing/)  
**Course:** [AI for call centers](../README.md), lesson 4

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to know how many people the busiest half hour needs.

**Have ready:** calls in your busiest half hour, and how long a call takes.

## One person fewer can double the wait

Calls come in clumps. Say 60 calls come in half an hour and take 6 minutes each. 12 people would be busy every second, and the line would still grow. You need 16. With 15, the wait roughly doubles. That's what the Erlang formula is for, and it's more than 100 years old. Don't ask a chatbot to do it. Use [the calculator](https://automationsquad.ai/learn/ai-for-call-centers/staffing/#tool).

- **80/20** is the usual goal: 80% of calls answered within 20 seconds.
- **Minutes per call** counts the notes after, not just the talking.
- **What you lose** is breaks, training, sick days and meetings. 30% is a common start. Count your own.

## Steps

1. **Find your busiest half hour.** It's in the phone report. Mondays are a good guess.
2. **Put it in the calculator.** It's [on this page](https://automationsquad.ai/learn/ai-for-call-centers/staffing/#tool).
3. **Do the whole day.** The [staffing sheet](https://automationsquad.ai/learn-files/ai-for-call-centers/day-staffing.csv) has every half hour.
4. **Look for the gap.** Usually lunch. Move a break before you hire.
5. **Send the request below.** To plan the shifts around it.

## Prompt: Plan shifts around the busy hours

Use the numbers from the sheet. First names only, or letters.

```text
Help me fit people to our phone hours. I've already worked out how many I need, so don't change those numbers.

People needed on the phones, by half hour:
[paste from the sheet: 8:00 4, 8:30 5 ...]

People I have: [A, B, C ...], with hours each can work: [list]
Rules we can't break: [longest shift, breaks, lunch, days off, anything a contract or the law says]
Wishes people told me: [list]

Give me:
1. A table by half hour: needed, planned, and the gap. Mark every gap
2. Each person's start, breaks, lunch and end
3. The two worst gaps, and the smallest change that closes each: move a lunch, start one person later, ask for call backs
4. Any rule or wish you couldn't keep, and whose

Count each half hour again before you show it. If it can't be done with these people, say so plainly and say how many short we are.
```

## How to tell it worked

- You counted two half hours yourself.
- Every break is there.
- The worst gap has a fix, or a name for who decides.

An example written by Automation Squad, not a real result:

```text
12:00: needed 9, planned 7, GAP 2
12:30: needed 9, planned 7, GAP 2

Smallest change: move C and F from a 12:00 lunch to 1:30. Gap closed.

Couldn't keep: E asked to finish at 3. You're one short until 3:30.

Friday 8:00 can't be done with these people. You're one short. Offer call backs, or open at 8:30.
```

## If you get stuck

Can't hire? Offer a call back. The people who take it stop waiting in line, and you call when it's quiet.

## More, when you need it

### Why does the calculator ask for so many?

Because callers don't take turns. The formula also thinks nobody hangs up, so in a big rush it asks for a little too much. Use it as a start, then look at last week.

### What if AI takes some of the calls?

Take those calls out, then check the minutes again. The easy ones go first, so the calls that are left get longer.

### How busy is too busy?

Many teams try to stay under about 85% of the time on a call. Above that, people have no gap to breathe, and they start to leave.

## Sources

- Call Centre Helper: the Erlang C formula, with an example: https://www.callcentrehelper.com/erlang-c-formula-1608.htm

This course was written with AI help, using Claude, which Anthropic makes. The facts come from Gartner, the FCC, the PCI Security Standards Council, SQM Group, the US Bureau of Labor Statistics and the other sources listed at the end of each lesson. The prompts and examples are ours, the company in them is invented, and the prompts have not been run. It isn't legal advice. Check your state's rules on recording and AI calls before you switch anything on.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from Gartner, the FCC, the PCI Security Standards Council, SQM Group, the US Bureau of Labor Statistics and the other sources listed at the end of each lesson. The prompts and examples are ours, the company in them is invented, and the prompts have not been run. It isn't legal advice. Check your state's rules on recording and AI calls before you switch anything on. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-call-centers/staffing/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

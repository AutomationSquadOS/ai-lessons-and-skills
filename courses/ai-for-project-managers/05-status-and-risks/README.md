# Status reports and risks

**Lesson page:** [automationsquad.ai/learn/ai-for-project-managers/status-and-risks/](https://automationsquad.ai/learn/ai-for-project-managers/status-and-risks/)  
**Course:** [AI for project managers](../README.md), lesson 5

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to say how it's going in 150 words, and keep a risk list people use.

**Have ready:** this week's rough notes.

## Lead with the thing they'd be angry to find out later

You choose the color. AI will pick green every time, because your notes sound busy. Decide first, then let it help you say so plainly.

## Steps

1. **Pick the color yourself.** Green: on track. Yellow: needs help. Red: won't make it as planned.
2. **Write rough notes.** Done, not done, stuck, need. Ten lines is enough.
3. **Send the request below.** It has to use your color and your facts.
4. **Update the risk log.** Use the [blank risk log](https://automationsquad.ai/learn-files/ai-for-project-managers/risk-log.csv). Five risks at most that you really watch.
5. **Warn people before they read it.** Nobody should learn that they're the red item from a report.

## Prompt: A status report with the truth on top

Roles, not names. Take out the client.

```text
Write a weekly status report from my notes. Under 150 words.

Color, chosen by me: [green / yellow / red]
Why: [one line]

Order:
1. One sentence: where we are and whether the date still holds
2. What got finished, as results
3. What's stuck, and what we're doing about it
4. What I need, from which role, by when
5. What's next

Rules:
- Only my facts. Don't soften bad news or add good news
- No "on track" unless I said so
- No "good progress", "working closely" or "moving forward"
- If my notes don't match my color, tell me before you write

Notes:
[paste]
```

## How to tell it worked

- Someone who reads only the first line isn't misled.
- There's one clear ask with a date.
- It told you if your notes and your color disagreed.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened. We picked green on purpose, with notes that didn't fit. It said so first, then kept our color.

```text
Color mismatch: the overdue vendor account is blocking refund testing and puts the launch date at risk. Amber would better reflect the schedule risk. I've kept your chosen green.

Weekly Status Report: GREEN

Status: Most of the work is complete. The February 2 launch date still holds but will slip by one week if the vendor account is not received by January 15.
Completed: New booking page finished. 14 of 20 test cases passed.
Stuck: The payment vendor's test account is six days overdue, preventing refund testing.
Needed: Finance lead to call the payment vendor by Friday.
Next: Fix the six failing test cases.
```

## If you get stuck

Too long? Ask "What would a busy person need to do something about?" Keep that.

## More, when you need it

### Find risks we haven't thought of

Imagine it already went wrong. It works better than "list the risks".

```text
It's [end date] and our project failed. Here's what it was: [goal, team by role, fixed dates, what we depend on].
Write eight different short stories of what went wrong. Make them specific to this project. Include two that are nobody's fault and one we'd be embarrassed about.
For each: the first sign we'd have seen, and a cheap thing we could do this week.
Then let me pick five. Don't score them.
```

### Tell a sponsor it will be late

Call first. Send this after.

```text
Help me tell my sponsor that [project] will be late. Leave names out.
New date: [date]. Why, in one honest line: [reason]. What we've done: [list]. Their choices: [such as less scope, more people, later date]
Write what I'd say in the first 30 seconds of the call. Then a follow-up note under 120 words with the choices and what each one costs.
No excuses, no blame, no "unfortunately".
```

## Sources

- Association for Project Management: AI in reporting and risk work: https://www.apm.org.uk/news/ai-use-in-project-management-nearly-doubles-in-just-two-years-apm-survey-finds/

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the Association for Project Management, a state law survey, NPR and a project management reference, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. Your company's method and contracts win.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the Association for Project Management, a state law survey, NPR and a project management reference, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. Your company's method and contracts win. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-project-managers/status-and-risks/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

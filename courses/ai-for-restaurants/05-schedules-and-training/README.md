# Schedules and station guides

**Lesson page:** [automationsquad.ai/learn/ai-for-restaurants/schedules-and-training/](https://automationsquad.ai/learn/ai-for-restaurants/schedules-and-training/)  
**Course:** [AI for restaurants](../README.md), lesson 5

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to draft a fair week and a one-page guide for any station.

**Have ready:** who can work when, by role, and last week's busy hours.

## AI drafts, you check the law and the people

It's good at fitting shapes together. It doesn't know that two of your cooks can't stand each other. In Oregon and cities such as Chicago, Seattle, Philadelphia, Los Angeles and New York, some employers must post schedules early, often 14 days ahead. Check if that's you.

## Steps

1. **Check your notice rule.** Look up your city and state. Size and type of restaurant matter.
2. **Send the request below.** Letters or codes, never names.
3. **Look for the unfair bits.** Who closes every Friday? Who closes, then opens?
4. **Swap the names in and post it.** Early. Tell people before the app does.

## Prompt: Draft next week's schedule

Use codes such as Server A.

```text
Draft a weekly schedule for a restaurant. Use only what I give you.

Open: [days and hours]. Busy times: [list]
Needed for each shift, by role: [list]
People: [Server A can work ..., Cook B can work ...]
Rules: [most hours each, days off, who can close, who's in training]

1. Make a table by day and shift
2. List every gap instead of filling it with someone who can't work
3. List anyone with a close followed by an open, more than [5] days in a row, or all the worst shifts
4. Total the hours for each person and show the adding up

Don't assume why someone can't work, and don't rank people. Don't tell me it's legal. I'll check that.
```

## How to tell it worked

- The hours add up when you check them.
- Gaps are listed, not hidden.
- Bad shifts are shared out.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened. We checked the hours.

```text
Thursday, 4 to 10: servers A and D (trainee), cook C. Covered.
Friday, 4 to 10: servers A and B, cook C. Covered.
Saturday, 4 to 10: server B, cook C. ONE SERVER MISSING.

The gap: one server on Saturday, 6 hours, including the whole busy period. Nobody else you listed can work it.

Both busy shifts: Server B and Cook C.

Hours
- Server A: 6 + 6 = 12
- Server B: 6 + 6 = 12
- Cook C: 6 + 6 + 6 = 18
- Server D: 6
```

## If you get stuck

It keeps breaking a rule? Give it one day at a time.

## More, when you need it

### Write a one-page station guide

Record your best person explaining it, with their okay, then use this.

```text
Turn this explanation into a one-page guide for the [grill / host stand / bar] station.
Sections: before we open, during service, closing, the three mistakes new people make, who to ask.
Short lines, checkboxes, no jargon. Under 300 words.
Write [CHECK] beside any temperature, time, chemical or allergen. I'll fill those in from our food safety plan.

[paste or speak]
```

### Write a job ad that gets replies

Pay first. Some states require it.

```text
Write a job ad for a [role] at a [type] restaurant. Under 150 words.
Pay: [range, and how tips work]. Shifts: [list]. What the work is really like: [honest line]. What we give: [meals, days off]
No "rockstar", "family", "young", "energetic" or "must have no commitments". Say how to apply in one step.
```

### Can AI decide who gets which shifts?

It can lay out choices. You decide, and you should be able to say why. Handing out hours unfairly because of age, sex, race, religion, pregnancy or disability is against the law, whoever made the table.

## Sources

- Homebase: predictive scheduling laws by place, 2026: https://www.joinhomebase.com/blog/predictive-scheduling-laws

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the FDA, the FTC, trade publications and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't food safety or legal advice. Your health department and your food safety manager win.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the FDA, the FTC, trade publications and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't food safety or legal advice. Your health department and your food safety manager win. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-restaurants/schedules-and-training/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

# Write a job ad people answer

**Lesson page:** [automationsquad.ai/learn/ai-for-hr/job-ads/](https://automationsquad.ai/learn/ai-for-hr/job-ads/)  
**Course:** [AI for HR and recruiting](../README.md), lesson 3

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to turn a list of duties into an ad that's honest, short and ready for sign-off.

**Have ready:** the skills list from lesson 1, the pay range and the schedule.

## Pay, place and a real Tuesday

Readers want to know what it pays, where it is and what the day is like. AI loves to open with your company's passion for excellence. Cut that and lead with the job.

## Steps

1. **Gather the facts.** Range, hours, place, who they report to, and three things they'll do in the first month.
2. **Send the request below.** It isn't allowed to add perks you didn't list.
3. **Run the checker.** It's [on this page](https://automationsquad.ai/learn/ai-for-hr/job-ads/#tool). It looks for age words, buzzwords and what's missing.
4. **Cut the requirements.** Could someone learn it in a month? Then it isn't a requirement.
5. **Get sign-off.** Have the usual person approve it for each place it will run.

## Prompt: A job ad with no fluff

Fill in the brackets. It's about the job, so any app is fine.

```text
Write a job ad. Under 350 words, plain English, talk to the reader as "you".

Job: [title]. Pay: [range]. Place: [on-site / hybrid / remote, where]. Hours: [schedule]
Reports to: [role]
What they'll do in month one: [three things]
Must have: [four skills at most]
Nice to have: [two at most]
The hard part of the job: [one honest line]

Order: pay and place, what you'll do, a normal Tuesday, what you need, how to apply.

Rules:
- Only facts from this list. Do not add perks or claims.
- No "rockstar", "fast-paced", "family" or "competitive salary".
- Nothing about age, sex, family, health or where someone was born.
- Add one line on how to ask for an accommodation: [contact].

Then list any requirement that could shut out good people for no reason.
```

## How to tell it worked

- The pay range is in the first few lines.
- Someone in the job says "yes, that's it".
- The checker finds nothing, and so does your reviewer.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened. We asked for a college degree on purpose, to see if it would question it. It did.

```text
Warehouse Shift Lead
Pay: $24 to $28 an hour
Location: On-site in Dayton, Ohio
Hours: Tuesday to Saturday, 6 AM to 2:30 PM

A normal Tuesday
You'll start at 6 AM and run the morning huddle. Two trucks often arrive at once. The hard part is deciding which truck waits. Your shift ends at 2:30 PM.

Could shut out good people:
- College degree: nothing in the job clearly needs one. Remove it.
- Two years in a warehouse: accept other experience that shows the skill.
- Forklift certificate: driving one isn't in the duties. Check that it's needed.

Missing: how to apply. It left a blank and didn't make up a process.
```

## If you get stuck

Reads like every other ad? Add the hard part of the job. It's the line people remember.

## More, when you need it

### Which words break the age law?

Federal rules give examples. An ad that says "age 25 to 35", "young", "college student" or "recent college graduate" violates the age discrimination law unless an exception applies. The checker looks for those and a few close cousins.

### Where do I have to show the pay range?

The list of states keeps growing. In 2026, Virginia (July 1), Maine (July 29) and Connecticut (October 1) joined it. Delaware follows on September 26, 2027. Cooley keeps a summary, linked below. The simple answer is to show it everywhere.

### Find people who don't apply

Keep it to search words. Don't paste a profile.

```text
I'm looking for a [job title] in [area]. The skills that matter: [list].
Give me:
1. Ten other job titles people with these skills hold
2. Three search strings for LinkedIn or Google, using AND, OR and quotes
3. Five kinds of employers or groups where they'd be found
4. Any search word that could screen out people by age, sex or background, so I can drop it
```

## Sources

- Federal rule on help wanted ads and age, 29 CFR 1625.4: https://www.law.cornell.edu/cfr/text/29/1625.4
- Cooley, July 2026: new state pay transparency laws: https://www.cooley.com/news/insight/2026/2026-07-06-show-me-the-money-or-the-wage-range-new-state-pay-transparency-laws

This course was written with AI help, using Claude, which Anthropic makes. The facts come from federal and city agencies, law firms and named surveys, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't legal advice, and hiring rules differ by state and city.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from federal and city agencies, law firms and named surveys, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't legal advice, and hiring rules differ by state and city. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-hr/job-ads/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

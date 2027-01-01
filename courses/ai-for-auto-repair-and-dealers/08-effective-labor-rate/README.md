# What one hour really earns

**Lesson page:** [automationsquad.ai/learn/ai-for-auto-repair-and-dealers/effective-labor-rate/](https://automationsquad.ai/learn/ai-for-auto-repair-and-dealers/effective-labor-rate/)  
**Course:** [AI for auto repair shops and car dealers](../README.md), lesson 8

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to see why a busy week made no money.

**Have ready:** last week's labor sales and hours.

## The sign says $120. You got $97

The sign on the wall is your posted rate. What you really get for an hour you bill is your effective labor rate. Discounts, free tests and cheap oil changes pull it down. Two numbers tell you most of it: what you get for an hour, and how many hours you sell.

| Number | How you get it | AutoZone's handbook says |
| --- | --- | --- |
| Effective labor rate | Labor sales ÷ hours billed | Good: $100 or more |
| Hours sold | Hours billed ÷ hours techs were there | Look at it each week |
| What labor leaves you | (Labor sales − what techs cost) ÷ labor sales | Good: 70 to 75%, but only for the hours on a job |

## Steps

1. **Type in last week.** The calculator is [on this page](https://automationsquad.ai/learn/ai-for-auto-repair-and-dealers/effective-labor-rate/#tool).
2. **Do it every Friday.** In the [weekly labor sheet](https://automationsquad.ai/learn-files/ai-for-auto-repair-and-dealers/labor-week.csv). One line.
3. **Send the request below.** When the number falls two weeks in a row.
4. **Fix one leak.** Usually it's free testing.

## Prompt: Find out why my hour earns less

No tech names. Call them A, B and C.

```text
My repair shop's effective labor rate is lower than my posted rate. Help me find out why.

Posted rate: [amount]. Effective: [amount]
Hours techs were here last week: [number]. Hours billed: [number]
Jobs last week: [paste: kind of job, hours it took, hours billed, labor charged, discount]
What we do for free: [tests, rides, re-checks]

1. Sort the jobs by what an hour really earned. Show the sum for the three worst
2. Put the gap into groups: discounts, jobs that took longer, free work, cheap menu jobs, waiting. Dollars for each
3. Which group should I look at first, and what would I see on the shop floor?
4. Ask me two questions before you blame a person
5. Suggest ONE change for next week and the number that shows if it worked

Use only my numbers. Don't tell me to just raise my rate.
```

## How to tell it worked

- You know both numbers for last week.
- You found one leak with a dollar sign on it.
- Nobody got blamed for waiting on parts.

An example written by Automation Squad, not a real result:

```text
WORST THREE
Oil change specials: $15 of labor, 0.5 hours. That's $30 an hour.

THE GAP LAST WEEK
Free tests: about $340. Discounts: $180. Jobs that ran over: $95.

NEXT WEEK
Say what a test costs on the phone, before they come in. Watch: how many tests got paid?
```

## If you get stuck

You don't track hours? Write two numbers on each job this week: how long it took and how many you billed. That's all you need.

## More, when you need it

### What do other shops charge for an hour?

In a September 2025 survey of nearly 700 US shops, $100 to $119 was the most common, and almost half were between $100 and $139. About one in eight charged $180 or more. Your town matters more than the country.

### What does a tech cost me for an hour?

More than the pay. Add payroll taxes, insurance, days off and tools. Use that number here, or the result looks too good. Our calculator counts the whole day, waiting too, so it comes out lower than numbers that only count hours on a job.

### Should oil changes make money?

They bring cars in. That's fine if you decided it, and if somebody really looks at the car while it's up.

## Sources

- AutoZone: handbook of shop numbers (PDF): https://www.autozone.com/cdn/images/B2B/Content/LandingPage/GYB/AutoZone_KPI_Handbook.pdf
- Ratchet+Wrench: labor rates in US shops, August 2026: https://www.ratchetandwrench.com/news/researchreports/article/55398631/industry-insights-us-auto-repair-shops-and-labor-rate-trends-2025

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the FTC, NHTSA, California's Bureau of Automotive Repair and DMV, Cox Automotive, AutoZone, ALLDATA and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, the shop and the cars in the examples are invented, and the prompts have not been run. It isn't legal advice, and nothing here tells you that a car is safe to drive.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the FTC, NHTSA, California's Bureau of Automotive Repair and DMV, Cox Automotive, AutoZone, ALLDATA and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, the shop and the cars in the examples are invented, and the prompts have not been run. It isn't legal advice, and nothing here tells you that a car is safe to drive. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-auto-repair-and-dealers/effective-labor-rate/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

# Repairs without three phone calls

**Lesson page:** [automationsquad.ai/learn/ai-for-property-managers/repairs/](https://automationsquad.ai/learn/ai-for-property-managers/repairs/)  
**Course:** [AI for property managers](../README.md), lesson 5

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to get the right facts the first time, and send a work order a vendor can use.

**Have ready:** your last three repair requests, and your emergency number.

## Ask better questions, save a trip

"The sink is broken" can mean ten things. Six good questions and a photo tell the plumber which part to bring. Decide what counts as an emergency yourself, in advance, and put it at the top of every form.

| Call right now | Send a request |
| --- | --- |
| Gas smell: leave, then call the gas company or 911 | Dripping tap |
| Fire or sparks: 911 | One dead outlet |
| Water you can't stop | Slow drain |
| No heat in freezing weather | Sticking door |

## Steps

1. **Write your emergency list first.** Use local rules and your insurer's advice, not AI's.
2. **Send the request below.** It writes questions for each kind of repair.
3. **Put them in your form.** Use the [repair intake sheet](https://automationsquad.ai/learn-files/ai-for-property-managers/repair-intake.csv) if you don't have one.
4. **Turn answers into a work order.** The second prompt below does that.
5. **Tell the tenant when.** Silence is what starts most fights about repairs.

## Prompt: Questions that save a visit

It's about repairs, so nothing private is needed.

```text
Write intake questions for repair requests from tenants. Buildings: [type, age, heating, water heater, appliances].

For each of these: [no hot water, leak, no heat, clogged drain, dead outlet, appliance, lock, pests]
1. Five questions at most, in everyday words, that a tenant can answer without touching anything risky
2. Which photo or short video would help most
3. What answer means "stop and call the emergency line"
4. What a vendor would want to know before coming

Rules:
- Never tell a tenant to open a panel, relight a gas appliance, touch wiring or climb
- Start each list with: "Smell gas? Leave now and call 911 or the gas company from outside."
- Mark anything that depends on local law, such as how fast heat must be fixed
```

## How to tell it worked

- The vendor shows up with the right part.
- Emergencies never sit in a form.
- The tenant knows the day and the window.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened to one of three problems.

```text
Water leak
Smell gas? Leave now and call 911 or the gas company from outside.

Ask the tenant
1. Where do you see the water coming from?
2. Is it dripping, flowing steadily or pooling on the floor?
3. When did you first notice it?
4. Does it happen all the time or only when someone uses water?
5. Is the water near anything electrical, coming through the ceiling, or does it look or smell like sewage?

Best video: 10 to 15 seconds, taken from a safe, dry location.

Stop and call the emergency line if:
- Water is flowing rapidly
- Water is near outlets, lights or appliances
- The ceiling is sagging or bulging
- Sewage is backing up

[LOCAL LAW] Emergency repair deadlines
```

## If you get stuck

Tenants skip the form? Cut it to four questions and a photo.

## More, when you need it

### Turn answers into a work order

Use a unit code, not a name.

```text
Turn these answers into a work order for a [plumber]. No tenant name.
Include: the problem, where, when it started, what's been tried, make and model if given, access and pets, photos attached, the spending limit before calling me: [amount].
Use only what's here. List what's missing as questions.

[paste answers]
```

### Compare three quotes

Take out company names if the quotes are private.

```text
Compare these quotes for the same job. Vendors are A, B and C.
Table: what's included, what's not, materials, warranty, start date, price.
Point out where they're not quoting the same work, and give me the question to ask each one. Don't pick a winner.

[paste]
```

### Plan the seasons

Cheaper than the emergency.

```text
Make a 12-month upkeep calendar for [type of building] in [region].
For each month: up to four jobs, who does it (me, vendor, licensed trade), what happens if it's skipped.
Mark items that local code or insurance may require, so I can check.
```

## Sources

- Nolo: landlord and tenant laws by state: https://www.nolo.com/legal-encyclopedia/chart-landlord-tenant-state-laws-29016.html

This course was written with AI help, using Claude, which Anthropic makes. The facts come from federal rules, the FTC, law firms, news reports and an industry survey, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't legal advice. Landlord rules differ by state and city.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from federal rules, the FTC, law firms, news reports and an industry survey, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't legal advice. Landlord rules differ by state and city. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-property-managers/repairs/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

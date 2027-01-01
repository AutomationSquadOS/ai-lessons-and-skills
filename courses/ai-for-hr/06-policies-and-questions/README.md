# Policies and staff questions in plain English

**Lesson page:** [automationsquad.ai/learn/ai-for-hr/policies-and-questions/](https://automationsquad.ai/learn/ai-for-hr/policies-and-questions/)  
**Course:** [AI for HR and recruiting](../README.md), lesson 6

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to turn a dense policy into something people read, and answer the same question once.

**Have ready:** one policy people keep asking about, with approval to put it in an AI tool.

## Simpler words, same rule

The danger is a rewrite that quietly changes the rule. "May" becomes "will". A deadline drops out. So ask for a table that matches each line to the original, and read it.

## Steps

1. **Check you may share it.** Many handbooks are internal. Use your approved tool, or start from your own bullet points.
2. **Send the request below.** It keeps every condition and shows its work.
3. **Read the match-up table.** Look hardest at may, must, days, dollars and exceptions.
4. **Test it on one person.** Ask "What would you do if your flight was canceled?" and see if they can answer.
5. **Get approval.** The original stays the official one until someone signs off.

## Prompt: Rewrite a policy without changing it

Use an approved tool for internal policies.

```text
Rewrite this policy in plain English for all staff. Short sentences, everyday words.

Format: what it's for (one line), who it covers, what to do, what happens next, who to ask.

Rules:
- Do not change, add or drop a rule, number, deadline or exception
- Keep "must" and "may" exactly as they are
- If something is unclear, list it under "Ask the policy owner". Do not fix it yourself

Then show a table: each line of yours, and the original sentence it came from. Mark any original sentence you left out.

Policy:
[paste it]
```

## How to tell it worked

- Every must and may survived.
- A new hire can say what to do after one read.
- The policy owner approved the new wording.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened, with the line-by-line comparison left out. We put vague words in the policy on purpose, and it flagged them.

```text
What it's for: Requesting time off.
Who it covers: Regular employees.
What to do: Employees must ask for time off at least fourteen (14) days in advance. Supervisors may waive this rule if there is an urgent need.
What happens next: If you do not get a response within a reasonable period, your request counts as approved.
Who to ask: Contact the People Team.

Ask the policy owner
- What counts as an urgent need?
- How long is a reasonable period?
- Are the fourteen (14) days calendar days or working days?
- Who is covered by the term "regular employees"?
```

## If you get stuck

Still too long? Ask for the version that fits on one phone screen, with a link to the full policy.

## More, when you need it

### Build an answer page

Use the questions people really send you, with names removed.

```text
Here are questions staff ask about [topic], in their words, and our policy text.
Write a question-and-answer page. Group similar questions. Answer in three sentences or fewer, using only the policy text.
If the policy doesn't answer one, write "Ask HR" and add it to a list of gaps for me.

Questions:
[list]

Policy text:
[paste it]
```

### Plan a short training

Good for new managers.

```text
Plan a 30-minute session for new managers on [topic, such as giving feedback].
One opening question, two short exercises in pairs, one handout. Timings must total 30 minutes.
Use made-up situations from a [type of workplace].
Mark anything that depends on our policy or on employment law as [CHECK WITH HR].
```

### What should never go through AI?

Leave these with people, in your HR system:

- Complaints and investigations
- Medical or leave details
- Firing or discipline decisions
- Performance reviews with names
- Pay for a named person

## Sources

- Digital.gov: federal plain language guide: https://digital.gov/guides/plain-language
- Crowell: Illinois rules reach beyond hiring, through firing: https://www.crowell.com/en/insights/client-alerts/artificial-intelligence-in-employment-update-illinois-requires-notice-and-prohibits-discriminatory-impact-in-use-of-ai

This course was written with AI help, using Claude, which Anthropic makes. The facts come from federal and city agencies, law firms and named surveys, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't legal advice, and hiring rules differ by state and city.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from federal and city agencies, law firms and named surveys, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't legal advice, and hiring rules differ by state and city. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-hr/policies-and-questions/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

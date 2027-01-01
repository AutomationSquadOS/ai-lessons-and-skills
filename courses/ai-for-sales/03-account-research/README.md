# Research an account in ten minutes

**Lesson page:** [automationsquad.ai/learn/ai-for-sales/account-research/](https://automationsquad.ai/learn/ai-for-sales/account-research/)  
**Course:** [AI for sales](../README.md), lesson 3

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to walk into a first call knowing what matters to them, with a link for every fact.

**Have ready:** a company name and its website. An app with web search turned on.

## Find one thing that changed

A new site, a new boss, a new rule, a round of hiring. Change is why people buy. AI can find it fast, but it can also find the wrong company with the same name. Click every link.

## Steps

1. **Turn on web search.** Without it, the app answers from memory and may be years out of date.
2. **Send the request below.** It has to give a link and a date for each fact.
3. **Open the links.** Drop anything without one, and anything over a year old.
4. **Fill in the call planner.** Use the [one-page planner](https://automationsquad.ai/learn-files/ai-for-sales/call-planner.csv).
5. **Pick one reason to call now.** If there isn't one, call someone else today.

## Prompt: A one-page account brief

Public information only.

```text
Search the web and build a one-page brief on [company], website [address].
I sell [one plain line] to [job title].

For every fact give a link and its date. If you can't find something, write "not found". Don't guess.

1. What they do and who pays them, in two sentences
2. What changed in the last 12 months: leaders, sites, products, hiring, funding, rules
3. Two problems that change might cause for a [job title]. Mark these as your guesses
4. What they likely use today instead of us. Mark as a guess unless you have a link
5. Five questions I should ask that their website doesn't answer
6. One reason this might be a bad fit

Leave out anything about a person's family, health, home or private social posts.
```

## How to tell it worked

- Every fact has a link that says what AI claims it says.
- You can finish "I'm calling now because..."
- Guesses are marked as guesses.

## If you get stuck

Thin results on a small company? Try their job ads. They tell you what hurts.

## More, when you need it

### Read a job ad for clues

Companies describe their problems in job ads.

```text
Here is a public job ad from a company I may sell to.
What does it suggest about what they're building, fixing or struggling with? Quote the line for each point.
Then write three questions I could ask about it without sounding like I've been spying.

[paste the ad]
```

### Make a list of companies to call

Ask for the kind of company first, then find names yourself in your CRM or a directory. AI lists of companies often include ones that closed, moved or never existed.

### How far should I dig into a person?

Their role, a talk they gave, an article they wrote. Stop there. Mentioning someone's kids or vacation in a first email doesn't come across as friendly.

## Sources

- Salesforce: sellers expect AI to cut research time by about a third: https://salesforce.com/news/stories/state-of-sales-report-announcement-2026

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the FTC, the FCC, a state law survey and a Salesforce report, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't legal advice, and we don't promise results.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the FTC, the FCC, a state law survey and a Salesforce report, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't legal advice, and we don't promise results. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-sales/account-research/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

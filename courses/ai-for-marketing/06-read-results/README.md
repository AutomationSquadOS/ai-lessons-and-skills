# Read results and report them

**Lesson page:** [automationsquad.ai/learn/ai-for-marketing/read-results/](https://automationsquad.ai/learn/ai-for-marketing/read-results/)  
**Course:** [AI for marketing](../README.md), lesson 6

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to say what happened, why you think so and what's next, in five sentences.

**Have ready:** one table of results, with totals only.

## AI can do the sum. It doesn't know the reason.

Ask why sales rose and it'll say "improved engagement". It doesn't know you were out of stock in May. You bring what happened that month. It helps you test the story.

## Steps

1. **Export a small table.** Totals by week or month. No customer rows.
2. **Write down what else happened.** Price change, holiday, outage, a mention in the news.
3. **Send the request below.** It has to show its math.
4. **Recheck two numbers by hand.** Pick the biggest and the most surprising.
5. **Send five sentences.** Put the table under them for people who want it.

## Prompt: What happened, and how sure are we?

Totals only. No customer data.

```text
Here is a table of marketing results and a list of what else happened.

1. What changed the most? Show the math for each percentage.
2. Which changes are too small, or based on too few people, to mean much? Say why.
3. Give three possible reasons for the biggest change, including a boring one. For each, say what number would support it or rule it out.
4. What's missing from this table that I should pull?
5. Write a five-sentence update for my boss: what happened, our best guess why and how sure we are, what we'll do next, what we need.

Don't say something caused something unless the data shows it. No "engagement", "synergy" or "leverage".

Table:
[paste]
What else happened:
[list]
```

## How to tell it worked

- Two numbers rechecked, both right.
- The update says how sure you are.
- There's a decision in it.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened. We checked the math. It also worked out the sign-up rate, which wasn't in our table.

```text
What changed, May to June
- Website visits: 8,000 to 10,400, up 30%
- Email sign-ups: 200 to 208, up 4%
- Sales from email: 12 to 9, down 25%
- Ad spend: $500 both months
- Sign-up rate: 2.5% to 2.0%

Might not mean much
Sales from email: a difference of just three sales produces a large percentage change because the starting number is small.

Possible reasons for more visits
- Local newspaper coverage on June 9. Weaker if most of the extra visits came before June 9.
- Ads did better for the same money. Weaker if paid traffic stayed flat.
- The boring one: normal monthly or seasonal variation.

Pull next: daily visits, daily sign-ups and where visitors came from.
```

## If you get stuck

It gets the math wrong? Ask it to write and run code for the sums, or give you the spreadsheet formula.

## More, when you need it

### Plan a fair test

Change one thing at a time.

```text
Help me plan a simple A/B test for [email / page / ad].
What I want to change: [one thing]. People who see it each week: [number]. Current rate: [percent].
Tell me honestly whether I have enough people to learn anything, and about how long it would take. Show how you worked it out.
Then write down: what we measure, when we stop, and what we'll do for each outcome.
```

### Can I connect my analytics to AI?

Some apps can read Google Analytics or a spreadsheet directly. Check with whoever owns the data first, and start with a read-only link.

## Sources

- HubSpot: State of AI in marketing, 2026: https://blog.hubspot.com/marketing/state-of-generative-ai

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the FTC, the US Copyright Office, Google and a HubSpot survey, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't legal advice, and we don't promise results.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the FTC, the US Copyright Office, Google and a HubSpot survey, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't legal advice, and we don't promise results. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-marketing/read-results/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

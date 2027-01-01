# One page for the board

**Lesson page:** [automationsquad.ai/learn/ai-for-finance/board-pages/](https://automationsquad.ai/learn/ai-for-finance/board-pages/)  
**Course:** [AI for finance](../README.md), lesson 6

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to put the answer first and get ready for the questions.

**Have ready:** final numbers, tied to your system. In an approved tool, or with blanks.

## Headline, three numbers, one ask

Boards read the first line and the chart. So the first line should say what happened and if it's okay. Everything else is there to back it up.

## Steps

1. **Write the first line yourself.** "We'll finish the year $200,000 under plan, and here's why."
2. **Send the request below with blanks.** Fill the figures in afterward.
3. **Tie each number to its source.** Tick every one against the system, not the last draft.
4. **Ask for the questions you'd hate.** The second prompt below does that.

## Prompt: A one-page summary, answer first

Write [A], [B] and so on for figures. Add them later.

```text
Write a one-page finance summary for a board. They've got three minutes. I'll add the figures, so keep my letters.

My headline: [one sentence]
Three numbers that matter: [A: what it is, better or worse than plan], [B: same], [C: same]
Why: [my reasons]
Biggest risk: [one]. What we're doing about it: [action]
What I need from them: [decision, or nothing]

Format:
1. The headline, in bold
2. Three numbers, each with one line on what it means
3. What changed since last time
4. The risk and the plan
5. The decision, with a date

Under 250 words. No "headwinds", "robust" or "going forward". Don't soften bad news, and don't add reasons I didn't give.
```

## How to tell it worked

- The first line would make sense on its own.
- Every figure is ticked back to the system.
- It fits on one page without shrinking the type.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. The company is invented. A, B and C are blanks for your figures.

```text
We kept costs down, but two big customers left.

Three numbers that matter
- A, revenue: worse than plan.
- B, operating costs: better than plan.
- C, cash on hand: in line with plan.

What changed since last time
Two major customers did not renew, leaving revenue below plan. We delayed three hires, keeping operating costs below plan.

The risk and the plan
A third major customer is due to renew in May. Losing this customer is our biggest risk. The CEO will meet with the customer in February, ahead of the renewal.

Decision required
Approve deferring the three hires until July.
```

## If you get stuck

Can't write the headline? Say it out loud to someone at home. Write down what you said.

## More, when you need it

### What will they ask me?

Get the nasty ones first.

```text
You're on a board. You've read this summary and you're worried. [paste the version with letters, not figures]
Ask me the seven questions I'd least like to get. For each, say what a good answer would include. Don't answer for me.
Then tell me which sentence in the summary you trust least and why.
```

### Pick the right chart

One message, one chart.

```text
I want one chart for a board page. The message: [one sentence]. The data: [what it is, how many points]
Suggest the simplest chart type and say why. Give me a title that states the message, what to put on each axis, what to leave out, and steps to make it in Excel.
Start the axis at zero if it's a bar chart. Warn me if my message isn't what the chart would show.
```

## Sources

- Reed Smith, April 2026: board materials belong in approved tools: https://www.reedsmith.com/articles/using-ai-to-review-draft-sec-filings-and-other-sensitive-documents-six-rules-for-public-companies/

This course was written with AI help, using Claude, which Anthropic makes. The facts come from Gartner, a law firm, published research and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't legal, tax or investment advice. Your company's policy and your auditors win.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from Gartner, a law firm, published research and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't legal, tax or investment advice. Your company's policy and your auditors win. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-finance/board-pages/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

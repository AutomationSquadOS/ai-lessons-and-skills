# Emails without promises

**Lesson page:** [automationsquad.ai/learn/ai-for-financial-advisors/client-emails/](https://automationsquad.ai/learn/ai-for-financial-advisors/client-emails/)  
**Course:** [AI for financial advisors](../README.md), lesson 4

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to catch the word that turns a kind email into a guarantee.

**Have ready:** an email you're about to send to more than one client.

## "You'll be fine" is a forecast

You meant to be kind. On paper it reads as a promise. AI drafts are full of them, because it likes to reassure people. The SEC's rule for advisers says you need to be able to back up what you claim, and to be fair about the risks.

## Steps

1. **Run your draft through the checker.** It's [on this page](https://automationsquad.ai/learn/ai-for-financial-advisors/client-emails/#tool). Leave out client details.
2. **Send the request below for a rewrite.** With [client] where the name goes.
3. **Add the risk next to the benefit.** Same size, same paragraph.
4. **Send it through your firm's review.** The checker isn't a compliance officer.

## Prompt: Plain, warm and no promises

No names, balances or holdings.

```text
Rewrite this email from a financial advisor. [paste with names, numbers and holdings replaced by BLANKS]

It should be warm, plain and under 150 words.

Take out:
- Any promise or hint about future results
- "Best", "safe", "guaranteed", "can't lose", "don't worry"
- Pressure to act fast
- Any fact I'd have to prove and didn't

Put any risk right beside the benefit it goes with. Don't add advice. Then show a table: my words, yours, and why you changed them. List any sentence a reviewer might still question.
```

## How to tell it worked

- Nothing in it predicts the future.
- The risk isn't hidden at the bottom.
- It still sounds like you.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened. No compliance team reviewed it.

```text
Hi [NAME],

I understand that market uncertainty can be unsettling, and I wanted to check in with you.

I'd be happy to review your financial plan with you and discuss any questions or concerns you may have.

We can also discuss a new fund, including its potential benefits, the risk of losing money, and its costs.

Please feel free to reach out whenever it's convenient for you.

What went, and why
- "They always come back": implies future market recovery
- "Your plan is safe": implies protection against losses
- "Grab it before Friday": purchase advice and urgency

A reviewer might still question the line about the new fund.
```

## If you get stuck

Now it's cold? Put back one human line that isn't about money: "I know this month has been a lot."

## More, when you need it

### Do my texts count?

Yes, if they're about business. Firms have paid large fines over messages on apps they didn't keep. Use the channel your firm records, and move the chat there if a client starts it somewhere else.

### Explain a fee

Clear beats clever.

```text
Help me explain my fee to a client. How it works: [such as a percentage of assets, billed quarterly]. What they get: [list]. What costs extra or goes to someone else: [list]
Under 120 words. Say the cost in dollars for a made-up $100,000 account. Don't compare me to others, and don't say it's low.
Then write the two questions a careful client would ask next, and leave the answers to me.
```

## Sources

- SEC: adviser marketing rule, small firm guide: https://www.sec.gov/resources-small-businesses/small-business-compliance-guides/investment-adviser-marketing

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the SEC, FINRA, the CFP Board and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't investment, legal or compliance advice. Your firm's policy and your compliance officer win.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the SEC, FINRA, the CFP Board and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't investment, legal or compliance advice. Your firm's policy and your compliance officer win. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-financial-advisors/client-emails/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

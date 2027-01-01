# Get started without a client file

**Lesson page:** [automationsquad.ai/learn/ai-for-financial-advisors/getting-started/](https://automationsquad.ai/learn/ai-for-financial-advisors/getting-started/)  
**Course:** [AI for financial advisors](../README.md), lesson 1

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to explain one confusing idea better than the brochure does.

**Have ready:** a term your clients nod at and don't understand.

## Your best use is explaining, not picking

AI can't know a client's fears, their brother-in-law or their tax return. It also shouldn't pick a fund. But can it find a fifth way to explain a Roth conversion to someone who hates math? That it can do all day.

| Good job for AI | Keep it with you |
| --- | --- |
| Explain a term in plain words | Say if it fits this client |
| Draft an agenda | What you'll recommend |
| Play a nervous client | The real call |
| Find the page in a long filing | The conclusion |

## Steps

1. **Ask compliance which tool is approved.** And for what. Get it in writing.
2. **Pick one term.** Basis, sequence risk, required distributions.
3. **Send the request below.** It has no client in it.
4. **Check the facts, then try it on someone.** Your neighbor is a better test than your colleague.

## Prompt: Explain it five ways

Education only. No client.

```text
Explain [term] to a smart person who doesn't work in finance. Education only, not advice.

Give me five short versions:
1. One sentence
2. A comparison from daily life, and where the comparison stops working
3. A made-up example with round numbers. Show the math
4. What people usually get wrong about it
5. The question they should ask their advisor

Rules: sixth grade words, no product names, no "you should", no promise of a result. If a limit, rate or age is part of it, write [CHECK CURRENT NUMBER] instead of the number.
```

## How to tell it worked

- Someone outside finance could say it back.
- You checked the math and the current limits.
- Nothing in it sounds like a recommendation.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened. We checked the math.

```text
1. One sentence: Dollar-cost averaging means investing the same amount of money at regular times, no matter whether prices rise or fall.

2. From daily life: Imagine spending $20 on apples each week. When apples are cheaper, $20 buys more. Where it stops working: apples are bought to be eaten, while investments can gain or lose value.

3. Made-up example: $100 a month for three months.
Month 1, $10 a share: 10 shares
Month 2, $5 a share: 20 shares
Month 3, $20 a share: 5 shares
$300 / 35 shares = $8.57 each, on average

4. What people get wrong: it "does not guarantee a profit, prevent losses, or always work better than investing all the money at once".

5. Ask your advisor: "What are the benefits, costs, and risks of investing my money a little at a time instead of all at once?"
```

## If you get stuck

The numbers are from last year? They often are. That's why the blanks are there.

## More, when you need it

### Can I ask AI which fund is better?

Don't. It may have old data, it doesn't know the client, and you couldn't show a reasonable basis for what it says. Use your firm's research tools. AI can help you explain what you found.

### Will clients just use AI instead of me?

Some already ask it things first. Ask them what it said. It gives you a good opening, and it often shows you what they're really worried about.

## Sources

- CFP Board: generative AI ethics guide: https://www.cfp.net/ethics/compliance-resources/2025/02/generative-ai-ethics-guide

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the SEC, FINRA, the CFP Board and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't investment, legal or compliance advice. Your firm's policy and your compliance officer win.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the SEC, FINRA, the CFP Board and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't investment, legal or compliance advice. Your firm's policy and your compliance officer win. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-financial-advisors/getting-started/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

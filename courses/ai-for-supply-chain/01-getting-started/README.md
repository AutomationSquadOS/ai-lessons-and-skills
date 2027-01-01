# Your supply chain, job by job

**Lesson page:** [automationsquad.ai/learn/ai-for-supply-chain/getting-started/](https://automationsquad.ai/learn/ai-for-supply-chain/getting-started/)  
**Course:** [AI for supply chain](../README.md), lesson 1

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to see every step from supplier to shelf and pick the first one for AI.

**Have ready:** a rough idea of who you buy from and who you sell to.

## You don't need a control tower

Search for this and you'll read about global companies with sensors on everything. You have a warehouse, a spreadsheet, and a supplier who answers at 2 in the morning. Good news: the jobs that eat your week are mostly reading, comparing and writing. That's what a chatbot does well. The sums go in a calculator.

| The job | What AI is good for | Where to go |
| --- | --- | --- |
| Find and check suppliers | Questions to ask, things that don't match | [Is this supplier real?](https://automationsquad.ai/learn/ai-for-supply-chain/check-a-supplier/) |
| Ask for prices | A clear request, and quotes side by side | [Compare quotes](https://automationsquad.ai/learn/ai-for-supply-chain/compare-quotes/) |
| Know the full cost | Costs you forgot. The calculator adds | [Landed cost](https://automationsquad.ai/learn/ai-for-supply-chain/landed-cost/) |
| Tariff codes | A short list to check, never the answer | [HTS codes](https://automationsquad.ai/learn/ai-for-supply-chain/hts-code/) |
| Place the order | Finding the blanks | [Purchase order](https://automationsquad.ai/learn/ai-for-supply-chain/purchase-order/) |
| Shipping papers | Comparing three papers | [Invoice and packing list](https://automationsquad.ai/learn/ai-for-supply-chain/shipping-papers/) |
| Decide how much to buy | Questions. The calculator does the number | [How much to order](https://automationsquad.ai/learn/ai-for-supply-chain/how-much-to-order/) |
| Know when to reorder | Nothing. It's a sum | [Reorder calculator](https://automationsquad.ai/tasks/ecommerce/#reorder) |
| Keep or drop a supplier | A fair, short email | [Scorecard](https://automationsquad.ai/learn/ai-for-supply-chain/supplier-scorecard/) |
| Trucks and freight | Reading the small print | [AI for logistics](https://automationsquad.ai/learn/ai-for-logistics/) |

## Steps

1. **Send the request below.** In [ChatGPT](https://chatgpt.com), [Claude](https://claude.ai) or [Gemini](https://gemini.google.com).
2. **Answer one question at a time.** What you sell, who makes it, what went wrong last month.
3. **Pick one job.** The one that cost you money, not the one that sounds clever.
4. **Open that lesson.** One is enough for today.

## Prompt: Find my first supply chain job for AI

It asks. You answer.

```text
I run a small [import, wholesale, distribution] business. What we sell: [list]. Where we buy it: [countries or local]. Suppliers: [number]. Who we sell to: [shops, other businesses, the public]. Who does the buying: [me, one person].

Help me find the first job to do with AI. Ask me one question at a time, up to seven, and wait for each answer. Cover: finding suppliers, comparing quotes, orders that arrive wrong, late orders, paperwork, too much stock, and running out.

Then make a table: the job, how many times a month, what a mistake costs, and how I'd check AI's work.

Pick ONE to start with and say why. Put sums under "use a calculator". Put tariff codes, duty rates and customs rules under "ask a customs broker".

Don't name products to buy. Don't tell me how much I'd save. If none of this is worth doing, say so.
```

## How to tell it worked

- You have one job, not six.
- It's reading, comparing or writing.
- You know how you'll check it.

An example written by Automation Squad, not a real result:

```text
Start with: comparing quotes.

Why: you ask four suppliers a month, and you said two of them quote by the carton and two by the piece. You picked the wrong one in August.

How to check: every price it puts in the table has to be in the email. Look.

Use a calculator: what each piece costs once it's here.

Ask a customs broker: the code for the bamboo lids.

Later: purchase orders. Yours have no ship date on them.
```

## If you get stuck

Does it talk about visibility and digital twins? Say: "We are four people and a forklift."

## More, when you need it

### Can AI forecast what we'll sell?

Be careful. In published tests, chatbots asked to choose order sizes made the same mistake people do. They drifted toward the average, and missed high or low. Start with your own sales from the last few months and the [order calculator](https://automationsquad.ai/learn/ai-for-supply-chain/how-much-to-order/#tool).

### Do we need supply chain software?

Maybe later. If your stock count is wrong, software will show you the wrong number faster. Count first.

### Is anybody our size using this?

Some. A US Census survey that ran from December 2025 to May 2026 found 18% of firms used AI in at least one part of the business. Wholesalers were under that.

## Sources

- MDM: Census numbers on AI use, May 2026: https://www.naw.org/mdm/news/census-ai-adoption-accelerating-across-u-s-businesses-but-use-cases-remain-narrow/
- AI chatbots making stock decisions, 2025 study: https://arxiv.org/html/2512.12552v1

This course was written with AI help, using Claude, which Anthropic makes. The facts come from US customs law and guidance, the FBI, a university operations text, published studies and the other sources listed at the end of each lesson. The prompts and examples are ours, the companies and numbers in them are invented, and the prompts have not been run. It isn't customs, legal, tax or financial advice. A licensed customs broker can give you that.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from US customs law and guidance, the FBI, a university operations text, published studies and the other sources listed at the end of each lesson. The prompts and examples are ours, the companies and numbers in them are invented, and the prompts have not been run. It isn't customs, legal, tax or financial advice. A licensed customs broker can give you that. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-supply-chain/getting-started/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

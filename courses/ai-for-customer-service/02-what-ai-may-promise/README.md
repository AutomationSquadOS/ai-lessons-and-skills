# What AI may promise, and what to keep out

**Lesson page:** [automationsquad.ai/learn/ai-for-customer-service/what-ai-may-promise/](https://automationsquad.ai/learn/ai-for-customer-service/what-ai-may-promise/)  
**Course:** [AI for customer service](../README.md), lesson 2

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to stop AI from making up a policy, and know which customer details never go in.

**Have ready:** your refund, shipping and warranty rules.

## If AI says it, your company said it

Air Canada's chatbot told a customer he could claim a bereavement fare after his trip. The airline's own policy said no. In 2024 a tribunal in British Columbia ordered the airline to pay damages of 812.02 Canadian dollars, and said it's responsible for all the information on its website, chatbot included.

So give AI the exact rule, and never let it fill a gap.

## Steps

1. **Fill in the promise sheet.** Download the [promise sheet](https://automationsquad.ai/learn-files/ai-for-customer-service/promise-sheet.csv). One line for each thing customers ask for.
2. **Get it approved.** Your manager should agree on every "yes" and every dollar limit.
3. **Take the customer out.** Use the picker [on this page](https://automationsquad.ai/learn/ai-for-customer-service/what-ai-may-promise/#tool) if you're not sure what counts.
4. **Add the rule to your prompt.** The request below makes AI quote the line it used.
5. **Check the quote.** If it can't point to a line, the answer isn't ready to send.

## Prompt: Answer only from the policy

Describe the situation without the person. Paste the policy your customers can already read.

```text
Draft a reply using only the policy below.

The situation, with no personal details: [a customer wants to return an opened blender after 40 days]

Rules:
- Use only what the policy says. Do not guess, soften or add to it
- After the draft, quote the exact line you relied on
- If the policy doesn't cover it, write "NOT COVERED" and tell me who I should ask
- Never offer a refund, credit, date or exception that isn't in the policy
- Under 100 words, kind and direct

Policy:
[paste it]
```

## How to tell it worked

- Every promise has a line behind it.
- "NOT COVERED" shows up when it should.
- Nothing in the chat points to one customer.

A real run by Claude on December 30, 2026, in Gemini with made-up data. A customer wanted to return an opened blender after 40 days.

```text
Thank you for reaching out about your blender. Unfortunately, we cannot accept this return because it has been more than 30 days. If the blender stops working within one year, it is covered by the maker's warranty.

Exact lines relied on:
"After 30 days we can't take returns."
"Items that stop working within one year are covered by the maker's warranty."
```

## If you get stuck

It keeps adding "we'd be happy to make an exception"? Tell it: "No exceptions exist. Do not mention them."

## More, when you need it

### What should never go in my own account?

Anything about one customer:

- Names, emails, phone numbers and addresses
- Order numbers and account numbers
- Card or bank details, even partly hidden
- Health, legal or family details they shared
- Screenshots of your support system

### Can AI write reviews or ask for them?

It can word a request for an honest review. It can't write the review. The FTC's 2024 rule bans fake reviews, including AI-made ones by people who don't exist. It also bans paying for a review that has to be positive.

### What if a wrong answer already went out?

Tell your lead the same day. Don't quietly correct it. Whether to honor it is their call, and the longer it sits, the worse it looks.

## Sources

- McMillan: Air Canada and its chatbot's wrong answer: https://mcmillan.ca/insights/a-word-of-caution-company-liable-for-misrepresentations-made-by-chatbot/
- FTC: final rule banning fake reviews: https://www.ftc.gov/news-events/news/press-releases/2024/08/federal-trade-commission-announces-final-rule-banning-fake-reviews-testimonials

This course was written with AI help, using Claude, which Anthropic makes. The facts come from Gartner, a law firm's summary of a tribunal ruling and the FTC, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't legal advice, and your company's policies win.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from Gartner, a law firm's summary of a tribunal ruling and the FTC, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't legal advice, and your company's policies win. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-customer-service/what-ai-may-promise/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

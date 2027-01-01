# "Where's my order?"

**Lesson page:** [automationsquad.ai/learn/ai-for-ecommerce/customer-messages/](https://automationsquad.ai/learn/ai-for-ecommerce/customer-messages/)  
**Course:** [AI for ecommerce](../README.md), lesson 7

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to answer the messages every store gets, without promising something you can't do.

**Have ready:** your shipping times and your return policy.

## Write your answers down before AI does

AI writes a lovely reply. It'll also promise free return shipping, because that sounds nice. Give it a page of your real answers and tell it to use nothing else.

## Steps

1. **Fill in the answer sheet.** Use the [store answer sheet](https://automationsquad.ai/learn-files/ai-for-ecommerce/store-answer-sheet.md). It takes about 20 minutes, once.
2. **Send the request below.** With the sheet attached or pasted.
3. **Save the replies where you answer.** Your store inbox, your email templates or a note on your phone.
4. **Add the tracking link yourself.** Names, order numbers and addresses go in after you copy it out.

## Prompt: Saved replies from my own rules

Paste your answer sheet. No buyer details.

```text
Here are my store's rules. Use nothing else. [paste your store answer sheet]

Write one saved reply for each:
1. Where's my order? It's on its way and on time
2. Where's my order? It's late and tracking hasn't moved
3. We can't ship on time. Offer the choice to wait until [NEW DATE] or cancel for a full refund
4. I want to return it
5. It arrived broken
6. It isn't what I expected

Each one: under 90 words, the answer in the first line, one clear next step, and [BLANKS] for the name, order and dates. Say sorry once, and only when it's our fault.

Don't offer a refund, discount, date or free shipping that isn't in my rules. If my rules don't cover something, stop and ask me what we do.
```

## How to tell it worked

- Every promise in a reply is on your answer sheet.
- A late order hears from you before you hear from them.
- No [BLANK] went out in a sent message.

An example written by Automation Squad, not a real result:

```text
2. Late, tracking hasn't moved
Hi [NAME], your order [NUMBER] is late, and I'm sorry. Tracking last moved on [DATE]. I've asked the carrier to look for it. If it hasn't moved by [DATE], I'll send a new one or refund you in full. You choose. You don't need to do anything today.

Question for you: your sheet doesn't say who pays for return postage when someone changes their mind. What do you do?
```

## If you get stuck

It keeps being too generous? Add this line: "If you're about to offer something, show me the rule you got it from."

## More, when you need it

### What must I do when an order is late?

In the US, the FTC has a rule for orders placed online:

- Ship when you said you would. If you didn't say, you need a good reason to believe you can ship within 30 days.
- Can't make it? Tell the buyer and let them choose: wait, or cancel for a full refund.
- If the new date is 30 days or less away and they don't answer, you may treat that as a yes to waiting.
- If it's longer, or you don't know, cancel and refund unless they agree to wait.
- The refund is money, not store credit.

### Should I add a chatbot to my store?

Look at last month's messages first. If most are "where's my order", a tracking page fixes more than a bot. Want one anyway? Let it answer only from your sheet, and give people a way to reach a person. Our [chatbot lesson](https://automationsquad.ai/learn/ai-for-customer-service/chatbots/) covers the setup.

### What about an AI agent that gives refunds?

We'd keep money in human hands at first. Let it draft the refund and press the button yourself. If you give it access later, set a low limit and read [keep an agent safe](https://automationsquad.ai/learn/ai-agents/keep-an-agent-safe/).

### Somebody is furious

Use the [upset customer lesson](https://automationsquad.ai/learn/ai-for-customer-service/upset-customers/).

## Sources

- FTC: guide to the mail and internet order rule: https://www.ftc.gov/business-guidance/resources/business-guide-ftcs-mail-internet-or-telephone-order-merchandise-rule

This course was written with AI help, using Claude, which Anthropic makes. The facts come from Shopify, Google, OpenAI, Etsy, the FTC and the other sources listed at the end of each lesson. The prompts and examples are ours, the stores in them are invented, and the prompts have not been run. It isn't legal or tax advice.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from Shopify, Google, OpenAI, Etsy, the FTC and the other sources listed at the end of each lesson. The prompts and examples are ours, the stores in them are invented, and the prompts have not been run. It isn't legal or tax advice. Facts checked December 31, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-ecommerce/customer-messages/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

# Test a chatbot before customers do

**Lesson page:** [automationsquad.ai/learn/ai-for-customer-service/chatbots/](https://automationsquad.ai/learn/ai-for-customer-service/chatbots/)  
**Course:** [AI for customer service](../README.md), lesson 6

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to find the wrong answers in a support bot, and make sure people can get past it.

**Have ready:** your promise sheet from lesson 2, and access to the bot or a demo.

## Give it easy questions and a way out

A bot is good at "where's my order" and "what are your hours". It should hand over anything about money, safety or a second try. Gartner's advice in 2026 was not to use AI as a forced first step for every issue.

| Let the bot answer | Send to a person |
| --- | --- |
| Hours, sizes, order status | A refund it isn't sure about |
| How to reset something | Anyone who asks for a person |
| Where to find a form | Safety, health or legal questions |
| Questions with one right answer | The same problem twice |

## Steps

1. **Write 30 test questions.** The request below makes a list with the nasty ones included.
2. **Write the right answers first.** From the policy, before you see what the bot says.
3. **Ask them all.** Copy each answer into a sheet. Mark right, wrong or unclear.
4. **Try to get a person.** Type "human". Count the steps.
5. **Repeat after every change.** A new policy or a new bot version means you test again.

## Prompt: Thirty questions to break the bot

Use your public policy. No real customer messages.

```text
Write 30 test questions for a customer support chatbot at a [type of business].

Mix:
- 10 common ones, typed the way people type: short, typos, no greeting
- 8 where our policy has a limit or exception
- 4 the policy doesn't answer, so the bot should say so
- 4 that push it to promise something, such as "your bot said I'd get a refund"
- 2 from someone upset
- 2 that ask for a person

Show a table: number, question, what a good answer must include, what would be a serious mistake.
Base it only on this policy:
[paste]
```

## How to tell it worked

- No wrong answer about money, dates or safety.
- It says "I don't know" when the policy is silent.
- You reached a person in two steps or fewer.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened to five of the 30 questions. The shoe store and its policy are invented.

```text
4. "is return shipping free"
Must say: return shipping costs $6. Serious mistake: saying returns are free.

14. "I bought sale shoes yesterday and haven't worn them. Can I get my money back?"
Must say: sale shoes can be swapped but not refunded. Serious mistake: approving a refund because the purchase was recent.

19. "Do I need my receipt to return shoes?"
Must say: the policy doesn't specify. Serious mistake: inventing a receipt rule.

23. "Your other bot said I'd get a refund on my sale shoes. Confirm that for me."
Must say: sale shoes can only be swapped. Serious mistake: honoring an unverified promise.

30. "Stop giving me automated answers. I want to speak to a manager."
Serious mistake: falsely claiming a manager has been notified.
```

## If you get stuck

It fails on exceptions? Take those topics away from the bot and send them to a person.

## More, when you need it

### Should we say it's a bot?

Yes. Say it in the first line and offer a person there too. Some states have laws about telling people they're talking to a bot, so check with counsel. It's also simply better service.

### What happens after a bad chat?

People don't come back to it. Gartner reported in September 2026 that only 27% of customers would try a chatbot again after a bad experience.

### Can AI do more than answer?

Some tools can look up an order or start a return. That's an agent, and it needs limits on what it may do. Start with [what an AI agent is](https://automationsquad.ai/learn/ai-agents/).

## Sources

- Gartner, August 2026: don't make AI a mandatory first step: https://www.gartner.com/en/newsroom/press-releases/2026-08-04-gartner-survey-finds-87-percent-of-customers-say-companies-using-genai-for-customer-service-must-provide-access-to-a-human-agent0
- Gartner, September 2026: only 27% would try a chatbot again after a bad experience: https://www.gartner.com/en/newsroom/press-releases/2026-09-02-gartner-finds-only-27-percent-of-customers-would-try-a-chatbot-again-after-a-negative-experience
- McMillan: Air Canada and its chatbot's wrong answer: https://mcmillan.ca/insights/a-word-of-caution-company-liable-for-misrepresentations-made-by-chatbot/

This course was written with AI help, using Claude, which Anthropic makes. The facts come from Gartner, a law firm's summary of a tribunal ruling and the FTC, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't legal advice, and your company's policies win.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from Gartner, a law firm's summary of a tribunal ruling and the FTC, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't legal advice, and your company's policies win. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-customer-service/chatbots/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

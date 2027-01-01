# Keep customer data out

**Lesson page:** [automationsquad.ai/learn/ai-for-small-business/keep-data-safe/](https://automationsquad.ai/learn/ai-for-small-business/keep-data-safe/)  
**Course:** [AI for small business](../README.md), lesson 3

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to set one simple rule that your whole team can remember.

**Have ready:** five minutes, and whoever else uses AI in your business.

## Would you say it in a crowded cafe?

The SBA's advice is plain: try not to feed AI any sensitive data or proprietary information. The cafe test covers most of it. Your prices on a sign? Fine. Mrs. Alvarez's unpaid bill? No.

## Steps

1. **Use the picker.** It's [on this page](https://automationsquad.ai/learn/ai-for-small-business/keep-data-safe/#tool).
2. **Swap names for blanks.** "A customer who's 30 days late" works just as well.
3. **Check your settings.** Look for the switch that lets the app train on your chats. Turn it off.
4. **Tell your team.** Fill in the [one-page AI rule](https://automationsquad.ai/learn-files/ai-for-small-business/team-ai-rule.md). They may be using it already.

## Prompt: Find what I should take out

Describe the task. Don't paste the real thing.

```text
I want to use AI for this job in my small business: [describe the job, no real names or numbers]

Before I start:
1. List what this kind of document usually holds that I should take out first
2. For each, give me a stand-in, such as [CUSTOMER] or [AMOUNT]
3. Tell me which parts you need to do the job, and which you don't
4. Write me a blank version I can reuse every time

If the job can't be done without private details, say so, and suggest a way to do it by hand faster.
```

## How to tell it worked

- Your team can say the rule in one sentence.
- You have a blank version to reuse.
- No customer's name is in your chat history.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened. The job was a quote letter for house painting.

```text
Take out, and use a stand-in:
- Customer's name: [CUSTOMER]
- Address: [PROPERTY_ADDRESS]
- Phone: [PHONE]
- Total price: [AMOUNT]
- Start date: [START_DATE]

Leave out completely: door codes, and anything about the customer's private life.

AI needs: rooms, surfaces, rough sizes, prep work, number of coats, and what's not included.
AI doesn't need: who lives there, or how much you make.

A blank to reuse:
Customer: [CUSTOMER]
Property: [PROPERTY_ADDRESS]
Rooms to be painted:
Current condition:
Preparation required:
Number of coats:
Work excluded:
Total price: [AMOUNT]

Put the real details in yourself before you send it.
```

## If you get stuck

Already pasted something? Delete the chat, change any password that was in it, and ask a lawyer if it was health, card or ID data.

## More, when you need it

### Is a paid plan safer?

Business plans usually have better terms than personal ones. Read what yours says about training and how long chats are kept. Paying doesn't change what you've promised your customers.

### Is that email from my bank real?

AI makes scam emails read well, so bad spelling is no longer a clue. Don't click. Call the number on your card or statement. Agree on a code word with anyone who can move money for you.

## Sources

- SBA: AI risks and sensitive data: https://legacy.sba.gov/business-guide/manage-your-business/ai-small-business

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the SBA, the FTC and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It isn't legal, tax or money advice.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the SBA, the FTC and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It isn't legal, tax or money advice. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-small-business/keep-data-safe/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

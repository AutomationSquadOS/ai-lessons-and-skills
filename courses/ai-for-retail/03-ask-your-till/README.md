# Ask your till

**Lesson page:** [automationsquad.ai/learn/ai-for-retail/ask-your-till/](https://automationsquad.ai/learn/ai-for-retail/ask-your-till/)  
**Course:** [AI for retail](../README.md), lesson 3

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to get a plain answer from your sales report in one sentence.

**Have ready:** your till's login, and one thing you've been wondering about.

## You may already own this

Square has Square AI and Shopify has Sidekick. You type "what are my worst sellers on weekends?" and it looks in your own numbers. No AI in your till? Export last month's sales by item and give the file to a chatbot.

## Steps

1. **Look for the assistant.** In the Square Dashboard it's Square AI, not on the till screen itself. In Shopify it's Sidekick.
2. **Or export a report.** Sales by item, last three months, no customer or staff columns.
3. **Send the request below.** With the file attached, or one question at a time.
4. **Check one number by hand.** Find the same number in the till's own report. If they don't match, stop.

## Prompt: Tell me what this report says

Attach sales by item. No names.

```text
Attached is a sales report from my shop, by item. Dates: [from] to [to]. Columns: [list them]. We were closed on: [days].

First, tell me how many rows you read, the total units and the total sales, so I can check them against my till. Stop there and wait for me to say they match.

Then answer:
1. Which ten items made the most money, and which ten sold the most units? Say where the lists differ
2. Which items sold nothing at all?
3. What sells on weekends that doesn't sell on weekdays? Only if the file has dates
4. What can't you tell from this file that you'd want to know?

Show the numbers behind each answer. Don't guess reasons. If a column is missing, say so and don't fill it in.
```

## How to tell it worked

- Its totals match your till.
- You learned one thing you didn't know.
- You walked over and looked at the shelf.

An example written by Automation Squad, not a real result:

```text
I read 212 rows: 1,904 units and $31,760. Does that match your till?

(You say yes.)

Most money: wool throws. Most units: greeting cards. Cards are 31% of what you sell by count and 6% of the money.

Sold nothing: 14 items. The list is below.

Weekends: I can't tell. The file has one total for each item and no dates. Export "sales by day" and I can.

I'd also want to know how many of each you have left.
```

## If you get stuck

Did it make up a column? Ask for the row numbers it used. If it can't show them, start a new chat and attach the file again.

## More, when you need it

### Is Square AI free?

Square's help page says it's free and optional, and still a beta. Only owners and people with full permissions can use it. It can't change anything in your account. Square says it can make mistakes, so check before you act on it.

### What should I ask first?

"What sold nothing last month?" It's easy to check, and it usually stings. Then try "what did people buy together?" if your report has orders in it.

### Can it tell me why sales dropped?

It can give you a list of maybes. The road works outside aren't in your till. Ask it for five things to check, then go and check.

### How do I do this every week?

Save the request and run it each Monday with a fresh file. In Excel or Sheets, [an AI can work in the file itself](https://automationsquad.ai/learn/chatgpt/spreadsheets/).

## Sources

- Square help: Ask AI about your business: https://squareup.com/help/ca/en/article/8516-use-ask-ai-to-get-insights-about-your-business
- Shopify help: what Sidekick does: https://help.shopify.com/en/manual/shopify-admin/productivity-tools/sidekick/features

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the FTC, New York City, Google, Square, Shopify, the National Retail Federation and the other sources listed at the end of each lesson. The prompts and examples are ours, the shops and numbers in them are invented, and the prompts have not been run. It isn't legal, tax or accounting advice.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the FTC, New York City, Google, Square, Shopify, the National Retail Federation and the other sources listed at the end of each lesson. The prompts and examples are ours, the shops and numbers in them are invented, and the prompts have not been run. It isn't legal, tax or accounting advice. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-retail/ask-your-till/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

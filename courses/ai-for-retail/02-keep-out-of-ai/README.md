# What to keep out

**Lesson page:** [automationsquad.ai/learn/ai-for-retail/keep-out-of-ai/](https://automationsquad.ai/learn/ai-for-retail/keep-out-of-ai/)  
**Course:** [AI for retail](../README.md), lesson 2

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to tell what's safe to paste, and what AI should never decide in your shop.

**Have ready:** nothing. This takes five minutes.

## Never let AI pick who to follow around

That last one isn't a small thing. Rite Aid used AI to spot shoplifters. The FTC says it gave thousands of wrong matches, and staff followed, searched and accused people who had done nothing. Rite Aid was banned from using it that way for five years.

- **Customers.** Names, phone numbers, emails and what they bought.
- **Your team.** Pay, health, and why somebody needs Tuesday off.
- **Supplier prices.** Many price lists are private. Check before you paste one.
- **Faces.** No photos of shoppers, and no asking if somebody looks like a thief.

## Steps

1. **Try the picker.** It's [on this page](https://automationsquad.ai/learn/ai-for-retail/keep-out-of-ai/#tool).
2. **Strip the report first.** Delete the customer and staff columns before you upload a sales file.
3. **Send the request below.** It writes the rule for your back room wall.
4. **Tell everybody, out loud.** Weekend staff too. They have AI on their phones already.

## Prompt: Write our back room AI rule

Change the list to fit your shop.

```text
Write a one-page rule about AI for the staff of a small shop. It goes on the back room wall, so a 17-year-old on their first day must understand it.

OK to put in AI: product facts, our own stock counts, our public policies, messages with names taken out.
Never: customer names, numbers or purchases, staff pay or health, passwords, supplier price lists, photos of shoppers.
AI never decides: who looks suspicious, who gets a refund, who gets hours.
Tools we use: [list]
Who to ask: [name on the wall, not in this chat]

Rules for you:
- Under 150 words, no legal words
- Three short lists with those headings
- One line on what to do if somebody already pasted something they shouldn't have. Make it safe to own up
- Don't say this covers the law where we are

Then give me two questions I could ask at the next team chat to see if it makes sense to them.
```

## How to tell it worked

- It fits on one page.
- Your newest person can say it back to you.
- No report goes in with names on it.

An example written by Automation Squad, not a real result:

```text
USING AI AT WORK

Fine: what a product is made of, how many we have, our return policy, a message with the name taken out.

Never: anything about a customer, anything about a coworker, passwords, supplier prices, photos of people in the shop.

AI doesn't decide: who looks suspicious, who gets a refund, who gets hours. A person does.

Pasted something by mistake? Tell [NAME] today. You're not in trouble. We'd rather know.
```

## If you get stuck

Is the name baked into the report? Most tills let you export by item instead of by order. Use that one.

## More, when you need it

### What about AI cameras that count people?

Counting heads is different from matching faces, and some cameras do both. Ask the seller in writing: does it store faces, can we turn that off, and who can see the video? Some states have strict rules on face data, so get advice before you switch it on.

### Can AI help after a theft?

With the paperwork, yes: a tidy list of what went missing and when, without naming or describing anybody. Who did it is a question for people and the police.

### Is it safe if I pay for the AI?

Safer, often, because you can usually stop your chats being used for training. It still doesn't make a customer's phone number yours to share. [Set one simple rule](https://automationsquad.ai/learn/ai-for-small-business/keep-data-safe/).

## Sources

- FTC: Rite Aid and AI facial recognition, 2023: https://www.ftc.gov/node/82185

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the FTC, New York City, Google, Square, Shopify, the National Retail Federation and the other sources listed at the end of each lesson. The prompts and examples are ours, the shops and numbers in them are invented, and the prompts have not been run. It isn't legal, tax or accounting advice.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the FTC, New York City, Google, Square, Shopify, the National Retail Federation and the other sources listed at the end of each lesson. The prompts and examples are ours, the shops and numbers in them are invented, and the prompts have not been run. It isn't legal, tax or accounting advice. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-retail/keep-out-of-ai/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

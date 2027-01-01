# Is this supplier real?

**Lesson page:** [automationsquad.ai/learn/ai-for-supply-chain/check-a-supplier/](https://automationsquad.ai/learn/ai-for-supply-chain/check-a-supplier/)  
**Course:** [AI for supply chain](../README.md), lesson 3

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to check a new supplier before you send the first dollar.

**Have ready:** one supplier's page, emails or quote.

## A badge checks the company, not your order

On Alibaba, a Verified Supplier has had an outside company visit and write a report. That's worth something. Alibaba's own page also says the badge doesn't replace evidence about your product or your order. So read the report, order a sample, and call a number you found yourself.

- **Ask for:** the business license, the name on the bank account, and a video of your product being made.
- **Order a sample** at the normal price, and keep one in a drawer.
- **Stop if** the bank account is in a person's name, or in a different company's.

## Steps

1. **Write down every name and address.** From the site, the license, the quote and the bank details. They should be the same.
2. **Send the request below.** It finds what doesn't match and writes your questions.
3. **Find a phone number on your own.** From a business register, a trade group or a customer of theirs. Not from their email.
4. **Order a sample.** Test it the way your worst customer would.
5. **Start small.** A first order you could stand to lose.

## Prompt: What doesn't match about this supplier?

Leave account numbers out. The name on the account is enough.

```text
I'm thinking of buying from a new supplier. Compare what I have and tell me what doesn't match. Don't tell me if they're real. You can't know that.

What I'm buying: [product, quantity]
1. From their website or marketplace page: [paste]
2. From their license or inspection report: [paste the text]
3. From their quote or emails: [paste, with the full address it came from]
4. Name and country on the bank account: [ ]

Make a table: company name, address, what they make, years in business, email address after the @, bank account name. Put each source side by side, word for word. Mark each row SAME, DIFFERENT or MISSING.

Then:
- List signs they're a trading company and not the factory. That's fine, I just want to know
- Write eight short questions, most important first. Include one only the real maker could answer
- Write a polite email asking for a sample and for two customers I can call
- List anything that pushes me to hurry or pay another way

Don't look anything up for me. Don't say "looks safe."
```

## How to tell it worked

- All the names match, or you know why not.
- You spoke to a person on a number you found.
- You have a sample in your hand.

An example written by Automation Squad, not a real result:

```text
| | Website | License | Quote | Bank |
| Name | Lakeview Housewares Co. | Lakeview Housewares Co. | Lake View Trading | Lake View Trading | DIFFERENT
| Makes | Steel bottles | Plastic goods | Steel bottles | | DIFFERENT

May be a trader: the license says plastic, and they sell steel.

Ask first:
1. Which factory makes the bottle, and can we do a video call from there?
2. Why does the bank account have another name?
3. What thickness is the steel, and how do you test the seal?

Pushing you: "Price good until tonight only."
```

## If you get stuck

They won't send a sample or get on a video call? You have your answer, and it was free.

## More, when you need it

### My old supplier emailed new bank details

Don't reply and don't pay. Call the number on an old invoice and ask. In 2025 the FBI got 24,768 reports of this kind of email fraud, and $3.046 billion was lost.

### I already paid the wrong account

Call your bank right now and ask them to recall the money. Then report it at [ic3.gov](https://www.ic3.gov). The FBI says time is critical, so do it today, whatever the amount.

### How do I find suppliers in the first place?

Turn over the product you like and read the label. Ask at a trade show. Ask a shop that doesn't compete with you. Chatbots can suggest names too, and some of those won't exist, so look each one up.

### What's Trade Assurance?

Alibaba's payment protection for an order. It's separate from the Verified badge, and a badge doesn't put your order under it. Read what it covers before you count on it, and don't pay outside the site if you want it.

## Sources

- Alibaba.com: what Verified Supplier means: https://seller.alibaba.com/blogs/alibaba-verified-supplier-meaning
- FBI: business email compromise: https://www.ic3.gov/PSA/2023/psa230609
- Adams and Reese: the FBI's 2025 numbers: https://www.adamsandreese.com/the-ledger/fbi-releases-2025-internet-crime-report-key-takeaways-for-the-payments-industry

This course was written with AI help, using Claude, which Anthropic makes. The facts come from US customs law and guidance, the FBI, a university operations text, published studies and the other sources listed at the end of each lesson. The prompts and examples are ours, the companies and numbers in them are invented, and the prompts have not been run. It isn't customs, legal, tax or financial advice. A licensed customs broker can give you that.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from US customs law and guidance, the FBI, a university operations text, published studies and the other sources listed at the end of each lesson. The prompts and examples are ours, the companies and numbers in them are invented, and the prompts have not been run. It isn't customs, legal, tax or financial advice. A licensed customs broker can give you that. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-supply-chain/check-a-supplier/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

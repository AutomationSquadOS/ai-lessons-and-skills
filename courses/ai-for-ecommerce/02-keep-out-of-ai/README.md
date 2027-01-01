# What to keep out

**Lesson page:** [automationsquad.ai/learn/ai-for-ecommerce/keep-out-of-ai/](https://automationsquad.ai/learn/ai-for-ecommerce/keep-out-of-ai/)  
**Course:** [AI for ecommerce](../README.md), lesson 2

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to tell what's safe to paste, and what AI must never make up.

**Have ready:** nothing. This takes five minutes.

## Two rules cover most of it

The second one gets stores in trouble. A chatbot will happily call your mug dishwasher-safe. It has never met your mug.

- **Don't put buyers in.** Names, addresses, emails and order exports stay in your store system.
- **Don't let AI make things up.** No reviews, no test results, no "handmade", no numbers you can't show.

## Steps

1. **Try the picker.** It's [on this page](https://automationsquad.ai/learn/ai-for-ecommerce/keep-out-of-ai/#tool).
2. **Export without people.** Want help with orders? Delete the name, email, phone and address columns first. Keep product, date and amount.
3. **Send the request below.** It checks a page you already have for claims you may need to prove.
4. **Fix or cut each one.** No proof? Take it off the page today.

## Prompt: Find the claims I can't prove

Paste a page that's already public.

```text
Here is a product page from my store. [paste the text]

Here is what I can prove, and how: [label, supplier paper, my own measurement, or "nothing yet"]

Make a table with every claim on the page. Columns: the exact words, what kind of claim it is (material, size, safety, health, origin, comparison, results, popularity), and whether my proof covers it.

Then list the ones with no proof, riskiest first. For each, give me a true version using only my proof, or say "cut it".

Don't assume a claim is fine because other stores say it. If something needs a lawyer or a lab test, say so.
```

## How to tell it worked

- No buyer's name is in your chat history.
- Each claim on the page has a paper, a label or a measurement behind it.
- Every review came from a person who bought the thing.

An example written by Automation Squad, not a real result:

```text
The page: "Our best-selling non-toxic candle. Burns for 60 hours. Loved by thousands."
My proof: a supplier sheet that says soy wax, 8 oz.

- "Best-selling": popularity. No proof. Cut it, or say best-selling in your store if your sales show it.
- "Non-toxic": safety. No proof. Cut it.
- "Burns for 60 hours": result. No proof. Burn one and time it, or cut it.
- "Loved by thousands": a number. No proof. Cut it.

True today: "A soy wax candle, 8 oz."
```

## If you get stuck

Not sure if something is a claim? Ask: would a buyer want money back if it weren't true?

## More, when you need it

### Can AI write a few reviews to get me started?

No. The FTC's rule bans fake reviews, including reviews made by AI, by people who don't exist or who never used the product. Knowing violations can bring fines. A new product with no reviews is normal. A new product with 40 glowing ones isn't.

### Can I clean up a real review?

Leave the words alone. You can shorten one if the meaning stays the same, but don't let AI "polish" it. Then they're your words with a customer's name on them.

### What about my supplier's price list?

Check your agreement first. Many call prices confidential. You can still ask for help with made-up numbers of about the same size.

## Sources

- FTC: the rule banning fake reviews: https://www.ftc.gov/news-events/news/press-releases/2024/08/federal-trade-commission-announces-final-rule-banning-fake-reviews-testimonials
- FTC: review rule questions and answers: https://www.ftc.gov/business-guidance/resources/consumer-reviews-testimonials-rule-questions-answers

This course was written with AI help, using Claude, which Anthropic makes. The facts come from Shopify, Google, OpenAI, Etsy, the FTC and the other sources listed at the end of each lesson. The prompts and examples are ours, the stores in them are invented, and the prompts have not been run. It isn't legal or tax advice.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from Shopify, Google, OpenAI, Etsy, the FTC and the other sources listed at the end of each lesson. The prompts and examples are ours, the stores in them are invented, and the prompts have not been run. It isn't legal or tax advice. Facts checked December 31, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-ecommerce/keep-out-of-ai/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

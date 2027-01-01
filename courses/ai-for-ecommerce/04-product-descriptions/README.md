# Product pages from facts

**Lesson page:** [automationsquad.ai/learn/ai-for-ecommerce/product-descriptions/](https://automationsquad.ai/learn/ai-for-ecommerce/product-descriptions/)  
**Course:** [AI for ecommerce](../README.md), lesson 4

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to write a product page that answers the questions buyers ask.

**Have ready:** the product itself, a tape measure and ten minutes.

## The facts first. Then the words.

Type "write a description for a canvas tote" and you'll get "elevate your everyday". It had nothing else to go on. Give it the size, the strap length and what fits inside, and the same AI writes something useful.

- Size, with a label for each number
- What it's made of, and how to clean it
- What's in the box, and what isn't
- What it fits or works with, by exact name
- Who shouldn't buy it

## Steps

1. **Fill in the fact sheet.** Use the [product fact sheet](https://automationsquad.ai/learn-files/ai-for-ecommerce/product-fact-sheet.csv). Measure it, don't remember it.
2. **Add three real questions.** From your inbox or reviews, with names removed.
3. **Send the request below.** One product at a time until you trust it.
4. **Read it with the product in your hand.** Point at each fact. Can't point at it? Cut it.

## Prompt: Write my product page from these facts

Paste one row from the fact sheet.

```text
Write a product page for my store. Use ONLY these facts:
[paste your fact sheet row]

Questions buyers have asked: [three questions]
How we talk: [plain, funny, warm, or paste two lines we've written]

Give me:
1. A title: what it is, then the detail that matters most. No "premium" or "must-have"
2. Two sentences on what it's for and who it suits
3. Five short bullets. Start each with the fact, then why it helps
4. A size line that compares it with something at home
5. A "Not for you if" line
6. Answers to the three questions

If a fact is missing, write [MISSING: what you need]. Don't fill it in. After the page, list every fact you used so I can check it.
```

## How to tell it worked

- Every number matches your tape measure.
- No [MISSING] is left on the live page.
- Somebody who has never seen it could guess its size.

An example written by Automation Squad, not a real result:

```text
Canvas tote bag with zip, fits a 15-inch laptop

A plain cotton bag for work or the market. It stands up by itself when you put it down.

- 16 oz cotton canvas: thick enough to hold its shape
- 11-inch strap drop: goes over a winter coat
- Zip top: closes over a laptop
- One inside pocket: fits a phone and keys
- Spot clean only: the canvas shrinks in a washer

Size: 17 inches wide, 14 tall, 5 deep. About as wide as a couch cushion.

Not for you if you want padding. There's none.

[MISSING: how much weight the straps hold]
```

## If you get stuck

Still sounds like an ad? Say: "Write it the way you'd describe it to a friend on the phone who can't see it."

## More, when you need it

### I have 300 products

Do ten by hand first. Then send rows in small batches with the same request. Keep the facts in your own columns and put AI's words in a new one, so nothing overwrites a real measurement. Read every tenth page in full, and all of them for anything that plugs in, goes on skin or is for a child.

### Do I have to say that AI wrote it?

It depends where it's going. Google Merchant Center asks for AI-written titles and descriptions in their own fields: `structured_title` and `structured_description`, marked `trained_algorithmic_media`. Etsy says sellers must disclose in the listing when AI was used to create the item itself.

### Can I paste the supplier's description?

You can use its facts once you've checked them. Copying the words leaves you with the same page as every other store that buys from them, mistakes included.

### Turn buyer questions into a better page

```text
Here are questions people asked before buying [product], with names removed: [paste]
Here is my page: [paste]
Which questions does the page already answer, and where? Which doesn't it answer? For each gap, tell me the fact I need to find and where on the page it should go. Order them by how many people asked. Don't write the missing facts yourself.
```

## Sources

- Baymard: what product descriptions leave out: https://baymard.com/research-articles/product-descriptions
- Google Merchant Center: AI-made content: https://support.google.com/merchants/answer/14743464
- Etsy: creativity standards: https://www.etsy.com/legal/creativity

This course was written with AI help, using Claude, which Anthropic makes. The facts come from Shopify, Google, OpenAI, Etsy, the FTC and the other sources listed at the end of each lesson. The prompts and examples are ours, the stores in them are invented, and the prompts have not been run. It isn't legal or tax advice.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from Shopify, Google, OpenAI, Etsy, the FTC and the other sources listed at the end of each lesson. The prompts and examples are ours, the stores in them are invented, and the prompts have not been run. It isn't legal or tax advice. Facts checked December 31, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-ecommerce/product-descriptions/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

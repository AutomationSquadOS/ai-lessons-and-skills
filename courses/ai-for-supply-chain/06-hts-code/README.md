# Find the tariff code

**Lesson page:** [automationsquad.ai/learn/ai-for-supply-chain/hts-code/](https://automationsquad.ai/learn/ai-for-supply-chain/hts-code/)  
**Course:** [AI for supply chain](../README.md), lesson 6

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to get to a short list of codes, then check them where it counts.

**Have ready:** one product, and what it's made of.

## Right 1 time in 4

Every import needs a 10-digit code, and the code sets the duty. In a 2025 test on 200 real customs rulings, the best chatbot tried, GPT-5, got the whole code right 25% of the time. Newer ones may do better. You sign for it either way. So use AI to find the right words, and let customs rulings give you the answer.

## Steps

1. **Describe it like a stranger would.** What it's made of, by weight. What it does. How it comes packed.
2. **Send the request below.** You get search words and what to find out. Not a final code.
3. **Search real rulings.** Customs keeps them free at [rulings.cbp.gov](https://rulings.cbp.gov/home). Look for a product like yours.
4. **Read the code's own words.** In the official [tariff schedule](https://hts.usitc.gov).
5. **Ask a broker, or ask customs.** A ruling from customs is free, and most come within 30 days.

## Prompt: Help me look up this tariff code

For the search, not for the form.

```text
I need to find the US tariff code for a product. You are not giving me the final code. You're helping me search and ask good questions.

Product: [what it is, in plain words]
Made of: [each material and about how much of the weight]
What it's for, and who uses it: [ ]
How it's sold: [alone, in a set, with what]
Powered or not: [ ]

1. Ask me for any fact that could change the code, one question at a time, up to six
2. List the words customs would use for this product. I'll search rulings.cbp.gov with them
3. Name up to four headings, 4 digits only, that I should read. For each one, say what would make it right and what would rule it out
4. Say which ONE fact matters most for choosing between them
5. Write a short description for my customs broker, with facts only

Don't give a 10-digit code. Don't give a duty rate. Don't make up a ruling number. If you're unsure, say so.
```

## How to tell it worked

- You found a ruling about a product like yours.
- You can say why the other codes are wrong.
- A broker or customs agreed.

An example written by Automation Squad, not a real result:

```text
One question first: does the bottle have a vacuum wall, or a single wall?

(You said vacuum.)

Search words: vacuum flask, insulated vessel, stainless steel, household article

Read these:
- 9617: vacuum flasks. Right if there's a vacuum between the walls
- 7323: steel household goods. Right if it's a single wall

What decides it: the vacuum.

For your broker: "Stainless steel drinking bottle, 600 ml, double wall with vacuum, plastic lid, sold alone in a paper box."
```

## If you get stuck

Nothing in the rulings? Use fewer words. Search for what it is, not for your brand name.

## More, when you need it

### My supplier gave me a code

Use it as a hint. The first 6 digits are shared around the world. The rest are each country's own, so a code from China or Germany won't match the US one all the way. And it's you who answers for it here.

### My broker picked it. Is it their problem?

Mostly yours. The importer is the one who has to take reasonable care, and hiring a broker doesn't hand that over. Keep what you told them and what they answered. Customs records have to be kept for five years as a rule.

### How do I get a ruling?

Send customs a full description with photos and materials, for goods you really plan to import. One request can cover up to five items of the same kind. There's no fee. Hard ones go to headquarters and take up to about 90 days.

### What if it was wrong before?

Don't ask a chatbot. Talk to your broker or a customs lawyer soon. Fixing it yourself usually goes better than being found.

## Sources

- Chatbots and tariff codes, 2025 study: https://arxiv.org/html/2509.18400v1
- US customs: the rulings program (PDF): https://www.cbp.gov/sites/default/files/assets/documents/2023-Sep/ICP-CBP-Rulings-Program-20%20Sept%202023-PBRB%20approved%20aak%20FINAL.pdf
- USITC: tariff code questions: https://www.usitc.gov/harmonized_tariff_information/frequently_asked_questions
- Foley: what importers answer for, December 2026: https://www.foley.com/insights/publications/2026/12/customs-101-part-2-what-every-importer-should-know-about-exercising-reasonable-care-in-import-operations/

This course was written with AI help, using Claude, which Anthropic makes. The facts come from US customs law and guidance, the FBI, a university operations text, published studies and the other sources listed at the end of each lesson. The prompts and examples are ours, the companies and numbers in them are invented, and the prompts have not been run. It isn't customs, legal, tax or financial advice. A licensed customs broker can give you that.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from US customs law and guidance, the FBI, a university operations text, published studies and the other sources listed at the end of each lesson. The prompts and examples are ours, the companies and numbers in them are invented, and the prompts have not been run. It isn't customs, legal, tax or financial advice. A licensed customs broker can give you that. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-supply-chain/hts-code/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

# The paper that proves it

**Lesson page:** [automationsquad.ai/learn/ai-for-logistics/bill-of-lading/](https://automationsquad.ai/learn/ai-for-logistics/bill-of-lading/)  
**Course:** [AI for logistics](../README.md), lesson 7

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to fill in a bill of lading and catch what's wrong before you leave the dock.

**Have ready:** a load's paperwork, or the blank form.

## Count the boxes. Then sign.

A bill of lading says what was picked up, from whom and for whom. If it says 24 pallets and you got 23, your name is under the 24. AI can compare it with the rate confirmation in seconds. It can't count what's in the trailer.

- **US rules ask for five things:** who it's from and to, where it starts and ends, how many packages, what it is, and the weight or size if that's how it's priced.

## Steps

1. **Fill in the [blank form](https://automationsquad.ai/learn-files/ai-for-logistics/bill-of-lading.md).** Or use your customer's.
2. **Count and look.** Write damage or a short count on the paper before anybody signs.
3. **Take a flat, bright photo.** All the pages, all four corners.
4. **Send the request below.** It checks the paper against the rate confirmation.
5. **Check long ones in pieces.** A few pages at a time, and count the lines yourself.

## Prompt: Compare the bill of lading and the rate con

Attach both. Parked, please.

```text
Attached: 1) a bill of lading, 2) the rate confirmation for the same load.

First, say how many pages you can see in each one and if any part is hard to read.

Then make a table: shipper, receiver, pickup place, delivery place, date, number of pieces or pallets, what it is, weight, reference numbers, seal number, special instructions. Show what each paper says, word for word. Mark each row SAME, DIFFERENT or MISSING.

Rules:
- If you can't read something, write CAN'T READ. Don't guess a number
- If there's a list of items, tell me how many lines you found on each page, so I can count them too
- Don't fix spelling or round weights

End with what to sort out before the truck moves, in order. If anything mentions hazardous material, put it first and tell me to check the real rule.
```

## How to tell it worked

- Somebody counted by hand.
- Each DIFFERENT was settled at the dock.
- You have a photo of the signed copy.

An example written by Automation Squad, not a real result:

```text
Bill of lading: 2 pages. The bottom of page 2 is dark.
Rate con: 3 pages.

| Pieces | 23 pallets | 24 pallets | DIFFERENT |
| Weight | 38,400 lb | 38,400 lb | SAME |
| Delivery | Gate 4 | no gate listed | MISSING |
| Seal | CAN'T READ | not listed | |

Before you move:
1. 23 or 24? Count again and have them write the right number
2. Get the seal number and photograph it
3. Ask which gate

I found 6 lines on page 1 and 4 on page 2.
```

## If you get stuck

Did it make up a number? Crop the photo to that one box and ask again. If it still isn't clear, read it yourself.

## More, when you need it

### How good is AI at reading these?

Good on short, clean ones. In October 2026 Parseur, which sells software for this, tried seven made-up bills of lading. On six short ones, ChatGPT and Claude got every field and Gemini missed two. On a 20-page one, Claude found all 47 containers and the other two found none. It was one small run, so check yours.

### Is the template right for hazmat?

No. Hazardous materials have their own paper rules. Ask the shipper and someone trained in it.

### What if something's damaged or short?

Write it on the bill of lading, take photos, and call before you leave. If a claim comes later, that note is what people look at.

### Can I keep only photos?

US rules say a carrier has to keep a record of this information, for set times. Ask your accountant or insurer how long to keep yours, and in what form.

## Sources

- US rule on bills of lading: 49 CFR 373.101: https://www.law.cornell.edu/cfr/text/49/373.101
- Parseur: chatbots on a bill of lading, 2026: https://parseur.com/blog/llm-document-extraction-benchmark

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the FMCSA, the American Transportation Research Institute, state tax offices and the other sources listed at the end of each lesson. The prompts and examples are ours, the companies and numbers in them are invented, and the prompts have not been run. It isn't legal, tax, safety or financial advice.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the FMCSA, the American Transportation Research Institute, state tax offices and the other sources listed at the end of each lesson. The prompts and examples are ours, the companies and numbers in them are invented, and the prompts have not been run. It isn't legal, tax, safety or financial advice. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-logistics/bill-of-lading/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

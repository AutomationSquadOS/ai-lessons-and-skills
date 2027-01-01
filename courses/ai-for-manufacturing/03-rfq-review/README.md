# Read the RFQ twice

**Lesson page:** [automationsquad.ai/learn/ai-for-manufacturing/rfq-review/](https://automationsquad.ai/learn/ai-for-manufacturing/rfq-review/)  
**Course:** [AI for manufacturing](../README.md), lesson 3

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to find what's missing in a request for quote before you put a price on it.

**Have ready:** one RFQ you're allowed to paste, or your own notes on it.

## The price is hiding in note 7

The drawing says aluminum. Note 7 says black anodize, masked threads, and a report for every part. Miss that and you've bought the job. AI is good at reading the long boring part. It isn't good enough at reading the drawing.

- Paste the words: terms, notes, quantities, dates.
- Read the drawing with your own eyes.
- Ask your questions before you quote, not after.

## Steps

1. **Check you may paste it.** Not sure? Start with [what to keep out](https://automationsquad.ai/learn/ai-for-manufacturing/keep-out-of-ai/).
2. **Paste the text, not the drawing.** Take out the customer's name and part numbers.
3. **Send the request below.** It lists the gaps and the traps.
4. **Check each one against the paper.** It should quote the line. No quote, no trust.
5. **Send your questions in one email.** Then put your numbers in the [quote calculator](https://automationsquad.ai/learn/ai-for-manufacturing/job-quote/#tool).

## Prompt: What's missing, and what will cost me?

Use the words from the RFQ. Type in the notes you can read on the print.

```text
Here is the text of a request for quote, with names taken out: [paste]
Notes I typed from the drawing: [paste]
What our shop does in-house: [list]. What we send out: [list].

Be a careful estimator. Don't give a price or a lead time.

1. List what's missing or unclear that we'd need to price it: material grade, quantity per order, finish, tolerances, inspection reports, packaging, delivery date, who supplies material
2. List every line that adds cost or risk, such as outside processes, certificates, a first article, special packing, late fees or long payment terms. Quote the line and say why
3. Note where two parts of the request disagree
4. Write one polite email to the buyer with our questions, numbered, most important first
5. Say what we should write down as an assumption if they don't answer

Use only what I pasted. If you can't find it, say "not stated". Never fill in a dimension or a material.
```

## How to tell it worked

- You found at least one note you'd have missed.
- The buyer got one email, not four.
- Your assumptions are written on the quote.

An example written by Automation Squad, not a real result:

```text
Not stated: the alloy. It says "aluminum" only.
Not stated: how many per release. It says 500 a year.

Adds cost: "100% inspection with data". That's a report for every part.
Adds cost: "net 90". You wait three months to get paid.

They disagree: the email says clear anodize, note 7 says black.

Questions:
1. Which alloy and temper?
2. Is the finish black or clear?
3. Is it 500 at once, or smaller releases?

If no answer, write on the quote: "Priced as 6061-T6, black anodize, one release of 500." Your estimator picks the alloy, not me.
```

## If you get stuck

Did it make up a material? Say: "Show me the exact line." If it can't, cross it out, and check the rest twice.

## More, when you need it

### Can AI read the drawing itself?

It can try, and it makes mistakes that look right. A 2026 test used 3,281 mechanical drawings. On questions about dimensions and notes, Gemini 3 Pro got about 88% right, GPT-5 85% and Claude Sonnet 4.5 79%. Newer versions may do better. One wrong tolerance still makes a box of scrap, so a person reads the print.

### Should we quote it at all?

Say no faster. Ask: do we have the machine, the time and the paperwork they want, and have they ever bought from us? If it's two no's, send a kind reply the same day. Buyers remember that.

### The buyer went quiet after our quote

Send one short follow-up that asks a real question, such as "Is the quantity still 500?" Our sales course has [follow-ups and proposals](https://automationsquad.ai/learn/ai-for-sales/follow-ups-and-proposals/).

### We're the ones asking for quotes

Turn it around. Paste your own request and ask: "What would a supplier have to call me about?" Fix those lines before you send it, and the prices you get back will be easier to compare.

## Sources

- MechVQA: AI models on mechanical drawings, 2026: https://arxiv.org/abs/2605.30794

This course was written with AI help, using Claude, which Anthropic makes. The facts come from OSHA, the Bureau of Labor Statistics, ASQ, NIST, the federal rules and the other sources listed at the end of each lesson. The prompts and examples are ours, the shops and parts in them are invented, and the prompts have not been run. It isn't legal, export or safety advice.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from OSHA, the Bureau of Labor Statistics, ASQ, NIST, the federal rules and the other sources listed at the end of each lesson. The prompts and examples are ours, the shops and parts in them are invented, and the prompts have not been run. It isn't legal, export or safety advice. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-manufacturing/rfq-review/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

# Specs and submittals

**Lesson page:** [automationsquad.ai/learn/ai-for-architects/specs-and-submittals/](https://automationsquad.ai/learn/ai-for-architects/specs-and-submittals/)  
**Course:** [AI for architects](../README.md), lesson 4

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to compare a product sheet to your spec without missing a line.

**Have ready:** one spec section and one public product data sheet.

## It lines them up. You decide.

AI is patient with a 14-page data sheet at 5 p.m. You're the one who knows that "meets or exceeds" means nothing. Let it build the table, then check each row against the two pages it came from.

## Steps

1. **Use an approved tool.** The spec is a project document. See [lesson 2](https://automationsquad.ai/learn/ai-for-architects/what-to-keep-out/).
2. **Attach both PDFs.** One section and one product at a time.
3. **Send the request below.** Ask for page numbers, then open them.
4. **Write the review yourself.** Use your firm's stamp and words.

## Prompt: Line up a submittal with the spec

Attach the spec section and the product data.

```text
Compare the attached product data with the attached specification section. Don't tell me if it's approved. That's my decision.

Table, one row for each requirement in the spec:
- The requirement, quoted, with paragraph number
- What the product data says, quoted, with page
- Match, different, or not stated

Rules:
- "Meets or exceeds" isn't proof. Mark it "not stated" unless a number or test is given
- Watch the units and the test standard, including its year
- Don't use anything you know about this product from elsewhere

Then list what the spec asks for that isn't in the package, such as samples, warranty, test reports or color charts.
```

## How to tell it worked

- Every row points to a page you opened.
- You found one "not stated" worth asking about.
- The review is in your words.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened. Both documents were invented, and pasted in instead of attached.

```text
2.1 A, "24 by 24 inches"
Page 1: "Nominal size 600 by 600 mm"
DIFFERENT. 24 inches is 609.6 mm.

2.1 B, "0.75 minimum, tested to Standard X-100, 2022 edition"
Page 2: "NRC 0.75, tested to Standard X-100, 2017 edition"
DIFFERENT. The number matches, the test year doesn't.

2.1 C, "0.85 minimum"
Page 2: "meets or exceeds industry needs"
NOT STATED. No number or test.

2.1 E, "40 percent minimum"
Page 3: "up to 45 percent"
NOT STATED. That's a maximum, not a minimum.

Missing: two samples, and a warranty that says 10 years.
```

## If you get stuck

Table's too long? Ask for only the rows that are different or not stated.

## More, when you need it

### Answer an RFI

Decide first. Then let it tidy.

```text
Tidy my answer to an RFI. Their question: [paste with no names]. My answer: [your decision]. Drawing or spec it points to: [sheet or section]
Make it short and exact. Point to the sheet. Don't add direction, products, dimensions, or anything about cost or time.
Then tell me if my answer changes the design, because that may need a different document.
```

### Can it write a spec section?

Risky. It can name a product that was discontinued or a standard that doesn't exist. Start from your master spec. Use AI to find clashes between the section and your drawings' notes, then check each one.

## Sources

- AIA: check code research, specs and pictures from AI: https://aifirmtoolkit.aia.org/

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the AIA, NCARB and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't legal, code or engineering advice. The adopted code, your contract and your licensing board win.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the AIA, NCARB and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't legal, code or engineering advice. The adopted code, your contract and your licensing board win. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-architects/specs-and-submittals/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

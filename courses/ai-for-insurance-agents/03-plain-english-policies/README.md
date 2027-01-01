# Policies in plain English

**Lesson page:** [automationsquad.ai/learn/ai-for-insurance-agents/plain-english-policies/](https://automationsquad.ai/learn/ai-for-insurance-agents/plain-english-policies/)  
**Course:** [AI for insurance agents](../README.md), lesson 3

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to turn a page of policy wording into something a client will read.

**Have ready:** a specimen form with no client in it, and the page you want explained.

## Page number or it didn't happen

AI writes a lovely summary and quietly leaves out the exception. Make it quote the form and give the page for every point. Then open that page. Two minutes there is cheaper than a claim that goes wrong.

## Steps

1. **Use a specimen form.** Your carrier may limit even this, so ask. Take out the declarations page.
2. **Send the request below.** One section at a time beats the whole form.
3. **Open each page it names.** Look for "except", "unless" and "subject to".
4. **Check the endorsements.** They change the form, and a summary of the form won't know.

## Prompt: Explain this section, with quotes

Specimen wording only, in a tool you may use.

```text
Explain this section of an insurance form to a client who isn't an expert. It's a specimen, with no client.

Section and page: [name, page]
[paste]

Make a table:
- What it says in plain words
- The exact words from the form
- Where: page or paragraph
- Exceptions and conditions, each on its own line

Then list:
1. Words the form defines somewhere else, so I can look them up
2. Anything that an endorsement often changes
3. Three questions a client should ask me

Rules: use only this text. Don't say anything is or isn't covered in a real case. If the text is unclear, say it's unclear.
```

## How to tell it worked

- Every line has a quote and a page.
- You found the exceptions before the client did.
- You checked the endorsements yourself.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened. The form is invented, so don't use it for a real policy.

```text
In plain words: water that leaks for 14 days or longer is left out, unless the leak was hidden.
Exact words: "constant or repeated seepage over a period of 14 days or more, unless such seepage was hidden within the walls and unknown to any insured."
Where: page 7, sentence 2
Conditions:
- It was hidden inside the walls
- No insured person knew about it

In plain words: this part doesn't apply if the home was empty too long.
Where: page 7, sentence 4
Conditions:
- More than 60 days in a row
- Right before the loss

Look up what the form means by "vacant", "residence premises" and "insured".

It wouldn't say what endorsements often change. This text doesn't show that.
```

## If you get stuck

It skipped an exception? Ask: "List every sentence with except, unless, only, or not."

## More, when you need it

### Compare two forms

Specimens only. Then check each difference yourself.

```text
Compare these two specimen insurance forms, A and B, on these points: [list, such as water damage, tools in a vehicle, hired drivers].
For each: what A says with an exact quote and page, what B says with an exact quote and page, and the difference in one plain line.
Write "not found" if a form doesn't mention it. That doesn't mean it's covered. Don't pick a winner.

[paste A]
[paste B]
```

### Get a business owner to picture the risk

Use an everyday story, never a scare.

```text
Give me five everyday things that could go wrong at a [type of business]. Real life, nothing dramatic.
For each: what happens, who's hurt or what's broken, and one question I could ask the owner about how they'd pay for it.
No statistics, no claim amounts, and don't name a policy.
```

## Sources

- Independent Agent, September 2026: check terms, limits and exclusions: https://www.iamagazine.com/?p=34406

This course was written with AI help, using Claude, which Anthropic makes. The facts come from insurance trade groups, an errors and omissions insurer, regulators and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't legal, compliance or insurance advice. The policy wording, your carrier and your state's rules win.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from insurance trade groups, an errors and omissions insurer, regulators and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't legal, compliance or insurance advice. The policy wording, your carrier and your state's rules win. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-insurance-agents/plain-english-policies/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

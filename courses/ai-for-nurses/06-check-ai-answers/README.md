# Check what AI tells you

**Lesson page:** [automationsquad.ai/learn/ai-for-nurses/check-ai-answers/](https://automationsquad.ai/learn/ai-for-nurses/check-ai-answers/)  
**Course:** [AI for nurses](../README.md), lesson 6

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to check an AI answer in two minutes and know which questions not to ask it.

**Have ready:** one AI answer you are thinking of using, and your unit's own references.

## You own the decision

The American Nurses Association says nurses in all roles are accountable for decisions made and actions taken. "The AI said so" won't cover you.

NCSBN runs the NCLEX. Its newsletter took a middle view in 2024: it "isn't wrong for a nurse to use an LLM to improve their care plan", but leaning on it too much is a problem. An LLM is the kind of AI behind these apps.

| You need | Go to | Not |
| --- | --- | --- |
| A dose, rate or calculation | The order, your pharmacist, your approved drug reference | A chat app |
| Drug interactions | The checker in your record system or drug reference | A chat app |
| A drug's official label | [DailyMed](https://dailymed.nlm.nih.gov/dailymed/), free from the National Library of Medicine | An AI summary of it |
| What your unit does | Your policy, charge nurse or educator | A general answer |
| A plain explanation of an idea | AI is fine. Then check it |  |

## Steps

1. **Sort it first.** Could a wrong answer reach a patient? If yes, close the app and use the table above.
2. **Pull out the claims.** Paste the answer back with the request below. It becomes a short list.
3. **Check the risky ones.** Numbers, drug names, dates, and the words "always" and "never". Look them up yourself.
4. **Open the source.** A link proves nothing until you have read the page. Is the fact really there?
5. **Look for what is missing.** A warning left out does as much harm as a wrong number, and it is harder to spot.

## Prompt: Turn an answer into a checklist

It can't check itself. It can show you what to check.

```text
Below is an answer an AI gave me on a general topic. There is no patient in it.
Do not defend it. Help me check it.

Make a table with one row per factual claim:
- The claim, in as few words as possible
- What could happen if it is wrong: low, medium or high
- The kind of source I should check it in
- What a reader might wrongly assume

Put the high rows first. Mark every number, drug name and date.
Then list what the answer left out that a careful nurse would expect.

Answer to check:
[paste it here]
```

## How to tell it worked

- You looked up every "high" row somewhere other than an AI.
- You found the fact on the source page, not just a link to it.
- You could explain the point to a colleague without the app.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened. We wrote the answer it checked and planted two dangerous mistakes. It found both. Open the sources yourself.

```text
Check these first (high risk)
- "Hand gel works against every germ." False. Check: CDC and WHO infection prevention guidelines
- "Gloves replace handwashing." False. Check: CDC standard precautions

Then these
- "Handwashing takes at least 20 seconds." Broadly correct, but incomplete
- "Most hospitals switched to foam dispensers in 2015." Unverified

Numbers: 20. Dates: 2015. Drug names: none.

A careful nurse would also expect
- When soap and water are necessary
- Hand hygiene before and after glove use
- When to change gloves
```

## If you get stuck

Short on time? Check the numbers and the drug names. If you can't check those, don't use it.

## More, when you need it

### Asking a second AI: does that count?

No. Two apps can share the same mistake. It is a fair way to find a disagreement worth looking up, and nothing more.

### How current is DailyMed?

It shows the label drug companies most recently submitted to the FDA. The site warns that this can differ from the newest FDA-approved label. At work, your approved reference comes first.

### Can I use AI on a care plan?

For ideas on a made-up or general case, yes. For a real patient, only in an approved tool, with your own assessment first. The same NCSBN newsletter warns that these apps may lack consistent, timely and accurate information.

### What if I spot a problem in an approved tool?

Report it the way you would report faulty equipment. Note what it said, what was right and when it happened. The American Nurses Association has asked for nurses to help set the guardrails, and reports like yours are how that starts.

## Sources

- OJIN: the ethical use of AI in nursing practice, with the ANA position: https://ojin.nursingworld.org/table-of-contents/volume-30-2025/number-2-may-2025/the-ethical-use-of-artificial-intelligence-in-nursing-practice/
- ANA: call for nurse-led guardrails on AI, May 2026: https://www.nursingworld.org/news/news-releases/2026-news-releases/american-nurses-association-calls-for-nurse-led-guardrails-on-artificial-intelligence-in-healthcare/
- NCSBN Leader to Leader, Spring 2024 (PDF): https://www.ncsbn.org/public-files/LTL_Spring2024.pdf
- About DailyMed: https://dailymed.nlm.nih.gov/dailymed/about-dailymed.cfm

This course was written with AI help, using Claude, which Anthropic makes. The facts come from official pages, named studies and the makers' help pages, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI, not patient care. Your training, your employer's policy and your state's rules come first.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from official pages, named studies and the makers' help pages, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI, not patient care. Your training, your employer's policy and your state's rules come first. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-nurses/check-ai-answers/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

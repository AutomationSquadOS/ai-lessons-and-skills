# What to keep out

**Lesson page:** [automationsquad.ai/learn/ai-for-manufacturing/keep-out-of-ai/](https://automationsquad.ai/learn/ai-for-manufacturing/keep-out-of-ai/)  
**Course:** [AI for manufacturing](../README.md), lesson 2

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to tell which drawings and details can go in AI, and which never can.

**Have ready:** nothing. This takes five minutes.

## It's not your drawing

A photo counts. So does a screenshot with the title block cropped off.

- **Customer drawings and models.** Most come with an agreement. Ask before you upload one anywhere.
- **Defense and export-controlled work.** Never in an ordinary chatbot, paid or not.
- **Your own recipe.** The settings and tricks a competitor would pay for.

## Steps

1. **Try the picker.** It's [on this page](https://automationsquad.ai/learn/ai-for-manufacturing/keep-out-of-ai/#tool).
2. **Look for a marking.** ITAR, EAR, CUI, "export controlled" or "proprietary" means stop.
3. **Describe it instead.** "A thin aluminum bracket that warps after milling" gets you useful ideas.
4. **Send the request below.** It writes the email that asks your customer.

## Prompt: Ask the customer first

No customer name needed. Add it in your own email.

```text
Write a short email to a customer's buyer. We make parts for them from their drawings.

I want to know if we may use an AI tool for: [for example, making a checklist from the notes on a drawing]
The tool and plan: [name]
What its maker says about training on our files: [paste the line from their page, or say I haven't checked]
Who here would use it: [job titles]

Rules:
- Under 120 words, plain and friendly
- Say exactly what would be uploaded and what wouldn't
- Ask for a yes or no in writing, and who else should approve it
- Say we'll keep doing it the old way until we hear back
- Don't claim the tool is secure, compliant or approved

Then list what I should find in our agreement with them before I send it.
```

## How to tell it worked

- Everyone in the office knows the three things that never go in.
- You have a customer's yes in writing, or you described the part instead.
- Defense work has its own rule, and someone owns it.

An example written by Automation Squad, not a real result:

```text
Subject: OK to use an AI tool on your print notes?

Hi [NAME],

We'd like to use [TOOL] to turn the notes on your prints into an inspection checklist. We'd upload the notes as text. We wouldn't upload the drawing, the model or your part numbers.

Is that all right with you? If someone else has to approve it, please point me to them.

Until we hear back, we'll keep typing them up by hand.

Check first: the confidentiality section, anything about "third parties", and who has to sign a change.
```

## If you get stuck

Not sure if a part is controlled? Don't guess and don't ask a chatbot. Ask the customer in writing.

## More, when you need it

### We make defense parts. Which AI can we use?

For Defense Department data covered by your contract, a cloud tool has to meet security rules equal to FedRAMP Moderate (DFARS 252.204-7012). Secureframe's guide says the ordinary ChatGPT and Claude don't meet that bar, and special government versions are a separate product. Ask your security person or your prime contractor before anything goes in.

### Isn't CMMC on hold?

Part of it. The Pentagon paused the outside audits on July 13, 2026, and they were still paused in December. Skadden says the self-assessments, the data protection rules and the duty to report a breach all still apply. Plenty of older guides give a November 2026 audit date, so check the date on what you read.

### What about ITAR drawings?

Keep them out. The rules do let you store some controlled data in the cloud, but only when it's encrypted the whole way and nobody in between can open it (22 CFR 120.54). As we read it, that doesn't fit a chatbot, which has to open the file to answer you. Your export person has the last word.

### Does a paid plan fix it?

It can stop your files being used for training. It doesn't give you your customer's permission, and it doesn't make the tool right for controlled data.

## Sources

- DFARS 252.204-7012: https://www.law.cornell.edu/cfr/text/48/252.204-7012
- Secureframe: AI tools and controlled information: https://secureframe.com/blog/cmmc-level-2-ai-governance
- Skadden: CMMC Phase II suspended, July 2026: https://www.skadden.com/insights/publications/2026/07/dow-suspends-cmmc-phase-ii
- Security Boulevard: still paused, December 2026: https://securityboulevard.com/2026/12/cmmc-is-still-paused-here-is-what-defense-contractors-still-owe/
- 22 CFR 120.54: what isn't an export: https://www.law.cornell.edu/cfr/text/22/120.54

This course was written with AI help, using Claude, which Anthropic makes. The facts come from OSHA, the Bureau of Labor Statistics, ASQ, NIST, the federal rules and the other sources listed at the end of each lesson. The prompts and examples are ours, the shops and parts in them are invented, and the prompts have not been run. It isn't legal, export or safety advice.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from OSHA, the Bureau of Labor Statistics, ASQ, NIST, the federal rules and the other sources listed at the end of each lesson. The prompts and examples are ours, the shops and parts in them are invented, and the prompts have not been run. It isn't legal, export or safety advice. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-manufacturing/keep-out-of-ai/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

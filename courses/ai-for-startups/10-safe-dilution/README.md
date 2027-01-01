# What you'd still own

**Lesson page:** [automationsquad.ai/learn/ai-for-startups/safe-dilution/](https://automationsquad.ai/learn/ai-for-startups/safe-dilution/)  
**Course:** [AI for startups](../README.md), lesson 10

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to see what a SAFE and the next round do to your share before you sign.

**Have ready:** the amount and the cap on any offer you have.

## Money ÷ cap = what you just sold

A SAFE gives you money now for shares later. With Y Combinator's standard post-money one, the math is short: $500,000 at an $8 million cap sells 6.25%. Do that three times and it adds up fast. Then the next round takes its slice from what's left. It's easy to miss until the papers are signed.

- **SAFEs take from you,** not from each other. Two of them add up.
- **The next round** then shrinks everybody, you and the SAFE holders.
- **New shares for staff,** the option pool, usually come out of the old owners' part too.

## Steps

1. **Write down every promise so far.** SAFEs, advisors, that cousin you said "2%" to.
2. **Fill in the calculator.** It's [on this page](https://automationsquad.ai/learn/ai-for-startups/safe-dilution/#tool).
3. **Try the cap $2 million lower.** Now you know what the cap is worth to you.
4. **Send the request below.** So the lawyer's hour goes to the hard part.
5. **Keep a [cap table](https://automationsquad.ai/learn-files/ai-for-startups/cap-table.csv).** Who owns what. From day one.

## Prompt: Get me ready for the startup lawyer

Leave out the investor's name. Do the sums in the calculator.

```text
Help me get ready for a one-hour call with a startup lawyer. I'm a first-time founder. Don't give legal advice and don't do any math.

The offer: $[ ] on a [post-money SAFE, other, not sure], cap $[ ], discount [ ]%, other terms: [list]
What we've promised already: [SAFEs, options, advisors, family]
Founders and split: [ ]
From the calculator: I'd own [ ]% after these, and [ ]% after a round like [ ]

1. Explain each term in the offer in one plain sentence, and who it's good for
2. List anything that isn't in Y Combinator's standard SAFE, so I can ask why it's there
3. Write the ten questions to ask the lawyer, most expensive mistake first
4. Write three polite questions to ask the investor
5. List the papers to bring

If you're not sure what a term means, say NOT SURE and put it on the lawyer's list. Don't tell me if it's a good deal.
```

## How to tell it worked

- You know your share after the next round, not only today.
- Every promise is written down.
- A lawyer read it before you signed.

An example written by Automation Squad, not a real result:

```text
Cap, $8 million: the value used to work out their shares. Higher is better for you.

Not in the standard SAFE: "investor may sell the shares back after 24 months." Ask why it's there.

First question for the lawyer: "We told an advisor 2% by email. Does that count?"

Ask the investor: "Is this the standard post-money SAFE, with no changes?"

Bring: the SAFE, the emails to the advisor, your company papers.
```

## If you get stuck

The offer isn't a SAFE? A loan that turns into shares has interest and a due date. Take it to the lawyer before you plan around it.

## More, when you need it

### What's a normal cap?

It depends on how much you raise and where. DocSend puts typical very early rounds in 2026 at $500,000 to $3 million, with caps of $8 to $15 million, selling 10% to 20%. Carta's figures run higher for the biggest ones.

### What's the 30-day tax form?

If your own shares vest over time in the US, ask about the 83(b) election right away. You file it within 30 days of getting the shares, on paper or online with Form 15620. There's no easy fix if you miss it.

### Do founders need to vest too?

Investors usually want it. It also protects you if a co-founder leaves in month four with half the company. Talk about it while you still like each other.

### Does the cap mean we're worth $8 million?

No. It's the most the SAFE holder's shares will be priced at later. If the next round is priced lower than that, they get more shares, and you own less than the calculator says.

## Sources

- Y Combinator: the SAFE: https://ycombinator.com/documents
- Carta: State of Pre-Seed, Q3 2026: https://carta.com/data/state-of-pre-seed-q3-2026/
- DocSend: typical first rounds, 2026: https://www.docsend.com/blog/what-to-include-when-building-your-pre-seed-pitch-deck
- IRS: Form 15620, the 83(b) election (PDF): https://irs.gov/pub/irs-pdf/f15620.pdf
- Sidley: filing the 83(b) online: https://www.sidley.com/en/insights/newsupdates/2025/08/83b-goes-digital-two-quirks-founders-should-know-before-you-click-submit

This course was written with AI help, using Claude, which Anthropic makes. The facts come from Y Combinator, Carta, CB Insights, DocSend, the IRS, the companies' own credit pages and the other sources listed at the end of each lesson. The prompts and examples are ours, the startup in them is invented, and the prompts have not been run. It isn't legal, tax or investment advice. Have a startup lawyer read anything about shares before you sign.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from Y Combinator, Carta, CB Insights, DocSend, the IRS, the companies' own credit pages and the other sources listed at the end of each lesson. The prompts and examples are ours, the startup in them is invented, and the prompts have not been run. It isn't legal, tax or investment advice. Have a startup lawyer read anything about shares before you sign. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-startups/safe-dilution/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

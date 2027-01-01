# Read it before you roll

**Lesson page:** [automationsquad.ai/learn/ai-for-logistics/rate-confirmation/](https://automationsquad.ai/learn/ai-for-logistics/rate-confirmation/)  
**Course:** [AI for logistics](../README.md), lesson 6

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to find the lines in a rate confirmation that cost you money.

**Have ready:** a rate confirmation as a PDF or a photo.

## Page one is the pay. Page three is the fines.

The rate is big and the rest is small. Late fees, tracking app fines, detention that only counts if you email within the hour. AI is good at this one. It doesn't get bored on page three. It can still miss a line, so make it quote the words and go look at them.

## Steps

1. **Take out names and account numbers.** Or paste in only the terms.
2. **Send the request below.** With the PDF or the text.
3. **Look at each quote on the page.** No quote, no trust.
4. **Ask for the change by email.** Before you sign. A yes on the phone is hard to prove.
5. **Start the [detention log](https://automationsquad.ai/learn-files/ai-for-logistics/detention-log.csv) when you get there.** Time in, time out, who you talked to.

## Prompt: Find what this rate confirmation costs me

Each answer has to quote the page.

```text
Attached is a rate confirmation. I'm the carrier. Read all of it, including the small print.

Make a table with these rows: pay, pickup and delivery times, detention (when it starts, how much, what I must do to get it), layover, truck ordered not used, lumper, tracking, late fees and other fines, who pays for damage, when and how I'm paid, papers I must send and by when, and anything about my right to see the broker's records.

For each row: what it says in plain words, the exact words in quotes, and the page. If it isn't there, write NOT IN HERE. Don't fill in what's normal.

Then:
1. The three lines most likely to cost me money on this trip
2. Anything that disagrees with this: agreed pay [ ], pickup [ ], delivery [ ]
3. A short, friendly email asking for up to three changes before I sign
4. A list of times and photos I need to get on this trip

This isn't legal advice, so say which line I should show a lawyer, if any.
```

## How to tell it worked

- Every line has a quote.
- The pay matches what you agreed.
- You know what to do when the wait starts.

An example written by Automation Squad, not a real result:

```text
| Detention | After 2 hours, $40 an hour. Only if you email before hour 2 ends | "Carrier must notify in writing prior to expiration of free time" | p. 3 |
| Tracking | $150 off if the app is off | "failure to maintain tracking" | p. 2 |
| Layover | NOT IN HERE | | |

Most likely to cost you:
1. The detention email. Set an alarm for 90 minutes
2. The tracking fine. There's no signal at that mill, you said
3. Papers within 24 hours

Email: "Happy to take this one. Could we change two things before I sign?..."
```

## If you get stuck

Is the photo blurry? Ask for the PDF. Small print is where AI guesses, and it's the part you need.

## More, when you need it

### How do I get paid for waiting?

Know the rule on the paper, tell them in writing when the clock starts, and send the bill with proof the same day. In a 2024 study, customers paid only 55% of the bills for it. A clean log won't fix that, and a missing one will lose it for you.

### Can I see what the broker was paid?

US rules give each side of a brokered load the right to look at the record of it. Many contracts ask you to give that up, so see if yours does. In its December 2026 proposal the FMCSA didn't ban that, but it's asking for comments.

### Can I change it and send it back?

You can ask. Put your change in an email and wait for a yes in writing. Don't just cross a line out and roll.

## Sources

- US rule on broker records: 49 CFR 371.3: https://www.law.cornell.edu/cfr/text/49/371.3
- ATRI: truck driver detention study, September 2024: https://truckingresearch.org/wp-content/uploads/2024/09/ATRI-Costs-and-Consequences-of-Truck-Driver-Detention-09-2024.pdf
- Holland & Knight: the broker proposal, December 2026: https://www.hklaw.com/en/insights/publications/2026/12/from-broker-transparency-to-freight-fraud

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the FMCSA, the American Transportation Research Institute, state tax offices and the other sources listed at the end of each lesson. The prompts and examples are ours, the companies and numbers in them are invented, and the prompts have not been run. It isn't legal, tax, safety or financial advice.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the FMCSA, the American Transportation Research Institute, state tax offices and the other sources listed at the end of each lesson. The prompts and examples are ours, the companies and numbers in them are invented, and the prompts have not been run. It isn't legal, tax, safety or financial advice. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-logistics/rate-confirmation/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

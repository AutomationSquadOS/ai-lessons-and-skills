# What stays at the counter

**Lesson page:** [automationsquad.ai/learn/ai-for-auto-repair-and-dealers/keep-out-of-ai/](https://automationsquad.ai/learn/ai-for-auto-repair-and-dealers/keep-out-of-ai/)  
**Course:** [AI for auto repair shops and car dealers](../README.md), lesson 2

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to keep loan papers, plates and keys out of a chat.

**Have ready:** a look at what's lying on your counter.

## You know where they live, and when they're out

A shop has names, addresses, plates and keys. A dealer has loan papers on top. If you finance cars, or help arrange it, the FTC's Safeguards Rule counts you as a financial institution. Then you have to check every company that handles that data, and that includes an AI tool.

- **Never:** credit applications, Social Security numbers, license photos, bank details, alarm and key codes.
- **Take out first:** names, phone numbers, plates, the VIN, the address.
- **Fine:** year, make, model, engine, mileage, codes, what you saw.

## Steps

1. **Try the picker.** It's [on this page](https://automationsquad.ai/learn/ai-for-auto-repair-and-dealers/keep-out-of-ai/#tool).
2. **Write "2016 Honda CR-V, 2.4, 118,000 miles".** AI needs the car, not the owner.
3. **Print the [AI rules page](https://automationsquad.ai/learn-files/ai-for-auto-repair-and-dealers/ai-rules.md).** One page for the counter and the break room.
4. **Somebody asks for a customer's address on the phone?.** No. Also when they say they're the husband.

## Prompt: Write our shop's AI rules with me

For one page on the wall.

```text
Help me write one page of AI rules for my [repair shop / dealership]. My people are busy and hate policies.

Who uses it: [counter, techs, sales, office]
Tools we use: [names, free or paid]
We arrange loans: [yes / no]
What already went wrong, or nearly: [fill in]

1. Ask me three questions first
2. Write two lists in shop words: "fine" and "never". Six lines each at most, with an example from a real day
3. One line on what to do when somebody already pasted something
4. One line each: no torque, fluid or safety numbers from AI, and nobody tells a customer a car is safe because AI said so
5. List what to ask an AI company before it sees customer data

You aren't my lawyer. If we arrange loans, tell me which questions to take to one. No sentence longer than 15 words.
```

## How to tell it worked

- It fits on one page.
- A new tech gets it in a minute.
- Loan papers never go near a chat.

An example written by Automation Squad, not a real result:

```text
FINE
"2016 CR-V, 118,000 miles, P0420. What should I test first?"

NEVER
A photo of a license. Also not "just to read the address".

ALREADY DID IT?
Tell Sam today. Nobody gets yelled at.

NUMBERS
Torque comes from the service manual. Always.
```

## If you get stuck

Already pasted a loan application? Delete the chat, tell the person who looks after this, and write down what was in it.

## More, when you need it

### Is a VIN private?

You can read it through the windshield. But with it somebody can look up a car's past, and a VIN with a name is a person. AI can't look it up reliably anyway, so leave it out.

### Are repair records covered by the Safeguards Rule?

The FTC says service records by themselves aren't. They are once you mix them with loan data. A shop that never arranges loans isn't a financial institution in this rule, but your state may have its own.

### What if loan data gets out?

If it's 500 people or more and it wasn't encrypted, a covered dealer has to tell the FTC within 30 days after finding out. States have their own rules for the customers.

## Sources

- FTC: Safeguards Rule questions for auto dealers, 2025 (PDF): https://www.ftc.gov/system/files/ftc_gov/pdf/2025-GLB-Safeguards-FAQs-for-Auto-dealers.pdf

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the FTC, NHTSA, California's Bureau of Automotive Repair and DMV, Cox Automotive, AutoZone, ALLDATA and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, the shop and the cars in the examples are invented, and the prompts have not been run. It isn't legal advice, and nothing here tells you that a car is safe to drive.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the FTC, NHTSA, California's Bureau of Automotive Repair and DMV, Cox Automotive, AutoZone, ALLDATA and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, the shop and the cars in the examples are invented, and the prompts have not been run. It isn't legal advice, and nothing here tells you that a car is safe to drive. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-auto-repair-and-dealers/keep-out-of-ai/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

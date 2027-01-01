# Is this broker real?

**Lesson page:** [automationsquad.ai/learn/ai-for-logistics/check-the-broker/](https://automationsquad.ai/learn/ai-for-logistics/check-the-broker/)  
**Course:** [AI for logistics](../README.md), lesson 5

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to check a broker or carrier before you hand over a load or a truck.

**Have ready:** the email or paper they sent you.

## Call the number you found, not the one they gave you

Thieves copy a real company's name and number and put in their own phone. Paper won't catch that, and neither will AI. A call will. Look the company up on the government's free [SAFER site](https://safer.fmcsa.dot.gov), and call the number posted there. About $725 million in cargo theft was reported in the US in 2025, up 60% in a year.

- **Walk away if** they ask you to use another company's name.
- **Walk away if** they say yes to more money right away.
- **Walk away if** it pays far more than others, or you ask about the drop and hear "it's a blind load."

## Steps

1. **Look up their number yourself.** On SAFER, with the USDOT or MC number on their paper.
2. **Call the posted phone number.** Ask: "Did you post this load?" No phone listed? The FMCSA says to think about passing.
3. **Send the request below.** It compares their papers and lists what doesn't match.
4. **Ask the shipper who they hired.** At pickup, before you load.
5. **Take photos.** The seal, the paper, the plates.

## Prompt: What doesn't match here?

Black out bank and license numbers first.

```text
Compare these and tell me what doesn't match. Don't tell me if the company is real. You can't know that.

1. Their email: [paste it, with the full address it came from]
2. Their rate confirmation or carrier packet: [paste the text]
3. What I copied from the SAFER site myself: [name, address, phone, USDOT number, status]

Make a table: company name, email address after the @, phone, street address, USDOT or MC number, who pays me. Put what each source says side by side, word for word. Mark each row SAME, DIFFERENT or MISSING. Look hard for one swapped letter or an extra dash.

Then:
- List anything that pushes me to hurry, pay first, change a name or switch phones
- Write a 20-second script for calling the number on SAFER
- Write two questions for the shipper's dock

Don't look anything up for me. Don't say "looks safe."
```

## How to tell it worked

- You found the phone number yourself.
- A person there knew about the load.
- You'd walk away over one DIFFERENT.

An example written by Automation Squad, not a real result:

```text
| | Email | Rate con | SAFER |
| Name | Blue Fork Freight | Blue Fork Freight LLC | Blue Fork Freight LLC | SAME
| After the @ | bluefork-freight.example | bluefork.example | not listed | DIFFERENT
| Phone | ends 0142 | ends 0142 | ends 0177 | DIFFERENT

Pushing you: "Need your truck there in 40 min or it goes to someone else."

Call the number ending 0177: "Hi, I've got a rate confirmation with your name on it for a load out of Tulsa today. Can you check that it's yours?"

At the dock: "Which company did you hire for this pickup?"
```

## If you get stuck

Nobody answers the posted number? Then the answer is no for today. A real load will still be real in an hour.

## More, when you need it

### What is double brokering?

A company takes a load, then hands it to you without telling the shipper. It gets paid and vanishes, and you're left asking a shipper who has never heard of you. Or the freight does the vanishing.

### I already hauled one. Now what?

Find out who is really paying the freight, and ask for the people who run it. Don't hold the load. The FMCSA says keeping it until you're paid is illegal. Report it at the FMCSA's [complaint site](https://nccdb.fmcsa.dot.gov), to the police, and at [ic3.gov](https://www.ic3.gov).

### Are the rules changing?

Maybe. In December 2026 the FMCSA proposed that brokers keep electronic records and tell the shipper which truck is coming before pickup. It's only a proposal, and comments are open until February 8, 2027.

### I'm the broker or the shipper. How do I check a carrier?

The same way. Call the number on SAFER, and when the truck comes, check that the name and plates are the ones you hired. The FMCSA warns that insurance papers can be faked, so call the insurer too.

## Sources

- FMCSA: broker and carrier fraud: https://www.fmcsa.dot.gov/mission/help/broker-and-carrier-fraud-and-identity-theft
- Holland & Knight: the broker proposal, December 2026: https://www.hklaw.com/en/insights/publications/2026/12/from-broker-transparency-to-freight-fraud

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the FMCSA, the American Transportation Research Institute, state tax offices and the other sources listed at the end of each lesson. The prompts and examples are ours, the companies and numbers in them are invented, and the prompts have not been run. It isn't legal, tax, safety or financial advice.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the FMCSA, the American Transportation Research Institute, state tax offices and the other sources listed at the end of each lesson. The prompts and examples are ours, the companies and numbers in them are invented, and the prompts have not been run. It isn't legal, tax, safety or financial advice. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-logistics/check-the-broker/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

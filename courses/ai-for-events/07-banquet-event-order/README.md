# The banquet event order (BEO)

**Lesson page:** [automationsquad.ai/learn/ai-for-events/banquet-event-order/](https://automationsquad.ai/learn/ai-for-events/banquet-event-order/)  
**Course:** [AI for events and venues](../README.md), lesson 7

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to give the kitchen and the room the same one page.

**Have ready:** the contract and your last emails with the client.

## If it isn't on the BEO, it won't happen

A banquet event order is the page the kitchen, the servers and the setup crew all work from. They weren't on the phone when you promised the client a champagne toast. Each event gets its own, even if the same group has a breakfast and a dinner.

| Part | The line people forget |
| --- | --- |
| Who and when | A cell phone that works that night |
| Guests | Three numbers: expected, guaranteed, set |
| Room | Where the stage and the plugs are |
| Food | When to clear, not just when to serve |
| Special meals | Which seat, not just how many |
| Drinks | Who pays, and when the bar closes |
| Sound and screens | Who brings the laptop |
| Money | Service charge, tax, overtime |
| Sign-off | Both names, and the version number |

## Steps

1. **Fill in the [event order](https://automationsquad.ai/learn-files/ai-for-events/banquet-event-order.md).** From the contract, not from memory.
2. **Send the request below.** It compares your order with the emails.
3. **Ask the client to sign it.** A few days before. Changes after that get a new version number.
4. **Read it out at the staff meeting.** Kitchen, room and bar together.
5. **Throw away the old ones.** Two versions in one kitchen is how dinners go wrong.

## Prompt: Find what my event order is missing

Take out names, phone numbers and card details.

```text
Check my banquet event order against what the client and I agreed. You're looking for things that will go wrong in the room.

The order:
[paste]
The contract lines and emails, no names:
[paste]

1. List everything promised in the emails that isn't on the order. Quote the email line
2. List everything where the two disagree: times, counts, menu, price. Show both
3. Read it as the chef: what would you have to call and ask?
4. Read it as the setup crew: what would you have to call and ask?
5. Read it as the bartender: same
6. Check the times. Is there a moment where two things need the same people or the same door?

Rules: don't fix anything yourself and don't fill in blanks. Give me a list of questions, each with who has to answer it. Put allergies first. For those, tell me to get the chef's answer in writing. Don't say any dish is safe.
```

## How to tell it worked

- The chef had no questions left.
- All three guest numbers are filled in.
- There's only one version in the building.

An example written by Automation Squad, not a real result:

```text
ALLERGIES FIRST
The order says "2 nut". An email says 3. Ask the client. Then get the chef's answer in writing.

PROMISED, NOT ON THE ORDER
"A toast right after the speech." No time, no glasses, no count.

DISAGREE
Dinner: 7:00 on the order, 7:15 in the email of May 3.

THE CHEF WOULD ASK
When do I clear? The band starts at 8:30 in the same corner.
```

## If you get stuck

The client won't give a number? Say the date: "On Tuesday I have to tell the kitchen something. Shall I say 110?"

## More, when you need it

### What does "guaranteed" mean?

The number you pay for, even if fewer come. Two university caterers we read, Harvard and Illinois, want it five business days ahead. At Harvard it can go up after that if there's room, but not down. Yours will have its own rule.

### Why set more places than the count?

Because somebody brings a cousin. Illinois sets up to 5% more. Ask what your kitchen does, and if you pay for it.

### BEO or run of show?

Both. The BEO says what. The [run of show](https://automationsquad.ai/learn/ai-for-events/run-of-show/) says when, minute by minute, and who.

## Sources

- Amadeus: what goes in a BEO: https://amadeus.com/en/resources/articles/banquet-event-order-beo
- Harvard catering: final counts: https://www.dining.harvard.edu/crimson-catering-events/terms-conditions
- University of Illinois catering: counts and extra places: https://catering.illinois.edu/Policies

This course was written with AI help, using Claude, which Anthropic makes. The facts come from The Knot, Cvent, Amadeus, PCMA, the ADA National Network, the NIAAA, Ohio's attorney general and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, Copperline Events is invented, and the prompts have not been run. It isn't legal, insurance or medical advice.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from The Knot, Cvent, Amadeus, PCMA, the ADA National Network, the NIAAA, Ohio's attorney general and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, Copperline Events is invented, and the prompts have not been run. It isn't legal, insurance or medical advice. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-events/banquet-event-order/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

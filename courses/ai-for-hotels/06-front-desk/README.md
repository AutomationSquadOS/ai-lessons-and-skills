# A front desk that knows the answer

**Lesson page:** [automationsquad.ai/learn/ai-for-hotels/front-desk/](https://automationsquad.ai/learn/ai-for-hotels/front-desk/)  
**Course:** [AI for hotels](../README.md), lesson 6

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to give every shift the same right answers.

**Have ready:** ten minutes with whoever works nights.

## The best clerk's head, on one page

Every hotel has one person who knows everything. Then they take a day off. Write down what they know. AI can interview them and tidy it up. After that, a good handover takes three minutes.

- **The answer sheet:** what guests ask, the right answer, and who decides.
- **The shift log:** what's open, what broke, what you promised.
- **The line:** what a clerk may fix alone, and up to how much.

## Steps

1. **Ask your best clerk to talk for ten minutes.** Turn on voice typing. Leave guest names out.
2. **Send the request below.** It writes the sheet, then practices with you.
3. **Fill in the [answer sheet](https://automationsquad.ai/learn-files/ai-for-hotels/front-desk-answers.md).** Add how much a clerk may give back without asking.
4. **Start the [shift log](https://automationsquad.ai/learn-files/ai-for-hotels/shift-log.md) tonight.** Three parts. Read it aloud when you swap.

## Prompt: Build our answer sheet, then quiz me

Paste rough notes. Spelling doesn't matter.

```text
Help me train the front desk of a small hotel.

Rough notes from our best clerk, no guest names:
[paste]
A clerk may fix without asking: [for example: move a room, take $30 off]
They must call somebody for: [list, and which job to call]

PART 1. Make an answer sheet. Three columns: what the guest says, what we say (one or two sentences, out loud), what we do. Group it: arriving, in the room, money, trouble. Use only my notes. Where they don't answer something guests surely ask, write [ASK] and the question.

PART 2. When I say READY, play five guests, one at a time. Make them real: tired, late, a noisy room, a charge they don't understand, a dog in the lobby. Stay in the part. After each one, tell me one thing I did well and one line I could say better.

Rules: for fire, injury, violence or a sick guest, the only right answer is our emergency plan and 911. Don't make up policy. For a service dog, use only what ADA.gov says.
```

## How to tell it worked

- A new clerk could work a quiet night with it.
- It says what they may fix alone.
- The [ASK] lines got answered by a person.

An example written by Automation Squad, not a real result:

```text
THE ROOM IS TOO LOUD
Say: "I'm sorry. Let me move you now, or I can call the other room. Which would you like?"
Do: move them. Write it in the log.

WHAT'S THIS $40 CHARGE?
Say: "Let's look at it together."
Do: open the bill. If it's wrong, take it off. Over $30, call the manager.

[ASK] What do we do when two people claim the same booking?
```

## If you get stuck

Nobody fills in the log? Make it three lines. What's open, what broke, what we promised.

## More, when you need it

### A guest has a dog and says it's a service animal

If it isn't clear what the dog does, you may ask two things. Is the dog a service animal required because of a disability? What work or task has it been trained to do? You can't ask about the disability, ask for papers, or ask for a show. And you can't charge a pet fee. If the dog breaks something, you can charge what you'd charge anybody.

### What about an AI phone agent at night?

It can handle directions and breakfast times. Callers in trouble need a person fast. Work out the cost first with [the AI phone lesson](https://automationsquad.ai/learn/ai-for-call-centers/ai-phone-agent/).

### How do I train new people with this?

Sheet first, then part 2 of the prompt, then a shift next to somebody. There's more on training plans in [the restaurants course](https://automationsquad.ai/learn/ai-for-restaurants/schedules-and-training/).

## Sources

- ADA.gov: service animals: https://www.ada.gov/resources/service-animals-2010-requirements/

This course was written with AI help, using Claude, which Anthropic makes. The facts come from CoStar, Google, Airbnb, the FTC, ADA.gov, the EPA, Mews, Alchemer and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, Larkstone Inn is invented, and the prompts have not been run. It isn't legal advice. Rules for hotels and short stays change from town to town, so check yours.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from CoStar, Google, Airbnb, the FTC, ADA.gov, the EPA, Mews, Alchemer and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, Larkstone Inn is invented, and the prompts have not been run. It isn't legal advice. Rules for hotels and short stays change from town to town, so check yours. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-hotels/front-desk/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

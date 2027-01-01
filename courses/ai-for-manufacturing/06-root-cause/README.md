# Find out why it was bad

**Lesson page:** [automationsquad.ai/learn/ai-for-manufacturing/root-cause/](https://automationsquad.ai/learn/ai-for-manufacturing/root-cause/)  
**Course:** [AI for manufacturing](../README.md), lesson 6

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to get from a bad part to the real cause, and write a report the customer believes.

**Have ready:** one bad part in your hand, and the person who made it.

## "Operator error" is never the end

He loaded it backwards. Why could it go in backwards? That's the real question, and the answer is a two-dollar pin. AI is good at asking the next "why". It can't know the answer, so don't let it guess.

- Stop the bad parts first.
- Ask why until you reach something you can change.
- Prove it before you say it's fixed.

## Steps

1. **Put the bad parts aside.** Check the ones from just before and just after too.
2. **Send the request below at the machine.** Out loud on a phone works well.
3. **Answer with what you saw.** "I don't know" is a good answer. Go and look.
4. **Fill in the [5 whys and corrective action form](https://automationsquad.ai/learn-files/ai-for-manufacturing/five-whys-corrective-action.md).** Every cause needs proof next to it.
5. **Turn the problem on and off.** Put the cause back, and the bad part should come back.

## Prompt: Keep asking me why

Don't use a customer's name or part number.

```text
We made a bad part. What's wrong with it: [what it measures or looks like, and what it should be]. How many: [number out of number]. When it started: [time, shift, after what change]. Which machine and step: [plain words].

Act as someone who leads 5 whys. Don't tell me the cause. You can't see the part.

Ask me one question at a time and wait. Start with what changed: person, machine, method, material, measuring, or the room. Then ask "why" on my answer, and keep going until we reach something we can change.

Rules:
- After each answer, ask how I know: did I see it, measure it, or am I guessing? Mark it SEEN, MEASURED or GUESS
- If I say "operator error" or "be more careful", ask what made the mistake easy
- If there could be two causes, follow both
- Ask separately why we didn't catch it

At the end, give me the chain with its marks, one test that would prove the cause, and what to check so it can't come back. Don't write any result I haven't given you.
```

## How to tell it worked

- The cause is a thing you can change, not a person.
- You made the problem come back, then go away.
- Every number in the report was measured.

An example written by Automation Squad, not a real result:

```text
1. Why is the slot off center? The blank was loaded backwards. SEEN
2. Why could it go in backwards? Both ends look the same. SEEN
3. Why does nothing stop it? The fixture has no pin. SEEN
4. Why no pin? It came off last spring. GUESS. Ask Dana.

Why didn't we catch it? We measure width, not where the slot sits. MEASURED on 3 parts.

Prove it: load five the right way and five backwards. Mark them, measure them, then scrap the backward five.

So it can't come back: put a pin in the fixture.
```

## If you get stuck

Stuck at three whys? Ask the other question: "Why didn't we see it before it left?" It's often the easier one to fix.

## More, when you need it

### Write the reply to the customer

Do this after the test, when you know the cause.

```text
Write a short reply to a customer about bad parts we shipped. Use only these facts:

What was wrong: [ ]
How many they have, and how many we checked here: [ ]
What we did the same day: [ ]
The cause, and how we proved it: [ ]
What we changed so it can't happen again: [ ]
When they get good parts: [ ]

Under 150 words. Say sorry once, plainly. Facts first. No "isolated incident", no "human error", no promise it will never happen again. If a fact is blank, leave [BLANK] and tell me to fill it in.
```

### What's an 8D report?

A common format customers ask for. ASQ lists the steps as: plan, set up a team, describe the problem, contain it, find the root cause, choose a fix, put it in and check it, stop it coming back, and thank the team. Our form covers the middle ones. If your customer has their own form, use theirs.

### When do I use a fishbone diagram?

When you have no idea where to start. Draw six bones: people, machine, method, material, measuring and the room. Write one guess on each, then go and check the cheapest first. 5 whys works better once you have one thread to pull.

### Can AI fill in the inspection results?

Never. It will happily write neat numbers that nobody measured. On a report that goes to a customer, that's a false record with your name on it.

## Sources

- ASQ: the eight disciplines (8D): https://asq.org/quality-resources/eight-disciplines-8d

This course was written with AI help, using Claude, which Anthropic makes. The facts come from OSHA, the Bureau of Labor Statistics, ASQ, NIST, the federal rules and the other sources listed at the end of each lesson. The prompts and examples are ours, the shops and parts in them are invented, and the prompts have not been run. It isn't legal, export or safety advice.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from OSHA, the Bureau of Labor Statistics, ASQ, NIST, the federal rules and the other sources listed at the end of each lesson. The prompts and examples are ours, the shops and parts in them are invented, and the prompts have not been run. It isn't legal, export or safety advice. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-manufacturing/root-cause/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

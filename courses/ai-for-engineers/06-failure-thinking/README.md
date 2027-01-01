# Think about what could fail

**Lesson page:** [automationsquad.ai/learn/ai-for-engineers/failure-thinking/](https://automationsquad.ai/learn/ai-for-engineers/failure-thinking/)  
**Course:** [AI for engineers](../README.md), lesson 6

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to walk into a design review with better questions than you walked out with last time.

**Have ready:** a system you can describe in general terms.

## It never gets bored of "what if"

By row 40 of a failure analysis, the room is asleep. AI isn't. Ask it for a long, dumb list before the meeting. Most rows won't apply. The two that make someone go quiet are worth it.

## Steps

1. **Describe what it does, not what it is.** "Holds pressure while a person opens the lid."
2. **Send the request below.** Before the meeting, not in it.
3. **Cross out what doesn't apply.** With a reason. That's part of the record.
4. **Let people score it.** Never let AI fill in how likely or how bad. It has no data on your part.

## Prompt: Fifty ways this could go wrong

General description only.

```text
Help me prepare a failure review. In general terms, the system: [what it does, who's near it, where it lives]

List ways it could fail. Go through each of these in turn: making it, moving it, installing it, normal use, wrong use, cleaning, repair, age, weather, loss of power, loss of signal, and someone in a hurry.

For each: what fails, what the person nearby would see or feel first, and what we'd need to know to rule it out.

Rules:
- Specific to this kind of system. No filler
- Don't give scores, odds or rankings
- Mark the ones where two small failures together make a big one
- Finish with five questions for the person who maintains it, because they know things we don't
```

## How to tell it worked

- Someone said "huh, we never checked that".
- Each row was kept or crossed out with a reason.
- People did the scoring.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened to six lines from a very long list. The parking gate is invented. It's a list to think with, not a safety review.

```text
What fails, the first sign, and what would rule it out

- Moving it: arm damaged in transport. Dents or twisting. Delivery inspection records
- Installing it: foundation or anchorage. Cabinet rocks or leans. Installation records
- Wrong use: pedestrians use a vehicle-only passage. People in the movement area. Confirmation of safe pedestrian access
- Repair: replacement part doesn't match. Changed noise, speed or movement. Approved parts list and repair records
- Age: bearings and pivots wear. Squeaking or rattling. Wear measurements
- Weather: ice interferes with movement. Slow or uneven movement. Cold-weather qualification
```

## If you get stuck

All generic? Add one hard fact: "It gets hosed down every night."

## More, when you need it

### Write lessons learned that someone will read

While it still stings.

```text
Turn these notes into a one-page lesson learned. [paste, no names or client]
What we expected, what happened, how we found out, the cause we can prove, the cause we only suspect, what we changed.
Then one line that starts "Next time you see...", so someone can find it by searching.
No blame. Don't add causes. Mark gaps as [unknown].
```

### Get ready for a design review

Practice on it first.

```text
Play three people in a design review: someone from manufacturing, someone from safety, and a customer who's had a bad week.
The design in general terms: [paste]
Each asks me one hard question at a time. If my answer is vague, push once. After nine questions, list the three I handled worst and what I'd need to bring. Don't answer for me.
```

## Sources

- NSPE ethics case 24-2: what a quick review missed: https://www.nspe.org/career-growth/ethics/board-ethical-review-cases/use-artificial-intelligence-engineering-practice

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the NSPE, ASCE and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI, not engineering. Your code, your standards, your client's contract and your licensing board win.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the NSPE, ASCE and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI, not engineering. Your code, your standards, your client's contract and your licensing board win. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-engineers/failure-thinking/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

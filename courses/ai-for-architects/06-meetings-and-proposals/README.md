# Minutes and proposals

**Lesson page:** [automationsquad.ai/learn/ai-for-architects/meetings-and-proposals/](https://automationsquad.ai/learn/ai-for-architects/meetings-and-proposals/)  
**Course:** [AI for architects](../README.md), lesson 6

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to send minutes the same day and a proposal that's about the client.

**Have ready:** your notes from one meeting.

## Same-day minutes win arguments

Six months later nobody remembers who chose the brick. Minutes sent that evening settle it. So send the rough ones fast, and let people correct you.

## Steps

1. **Take notes your way.** If you record, ask everyone first. Some states need every person to agree.
2. **Send the request below.** In a tool the firm approved.
3. **Check three things.** Decisions, names, dates.
4. **Send it by tonight.** "Tell me by Friday if I got anything wrong."

## Prompt: Notes into minutes

Rough notes are fine.

```text
Turn my notes into project meeting minutes. [paste notes]

Order:
1. Decisions made, and who made each one
2. Things to do: what, who, by when. Write [who?] or [when?] if I didn't say
3. Still open
4. Anything that could change cost, time or scope, quoted from my notes

Rules:
- Only what's in my notes. No filling in
- "We talked about" isn't a decision. Put it under open
- No opinions about people
- One page

End with one line that asks people to send corrections by [date].
```

## How to tell it worked

- Every task has a name and a date.
- Nothing is called a decision that wasn't.
- It went out the same day.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened. The project and notes are invented.

```text
1. Decisions made
- Approved the larger window on the street side. Client
- Selected brick instead of siding. Client

2. Action items
- Check the beam. Structural engineer, Feb 3
- Order the soil test. [who?] [when?]

3. Still open
- Green roof: discussed, no decision made.
- Second bathroom: feasibility and price impact remain unanswered.
- Project start date: potential two-week delay.

4. Could change cost, time or scope
- "could we add a second bathroom, does that change the price?"
- "contractor says the start may slip two weeks."

Please send any corrections to these meeting minutes by [date].
```

## If you get stuck

Notes too thin? Talk for two minutes in the parking lot, then paste the transcript.

## More, when you need it

### Write about a project without the fluff

"A dialogue between light and space" won't win the job.

```text
Write 120 words about a finished project for a proposal. Facts: [the client's problem, what we did, size, budget result if I can share it, what changed for the people who use it]
Start with the client's problem. One detail a visitor would notice.
Don't use "timeless", "seamless", "dialogue", "celebrates" or "state-of-the-art". Don't add facts. Ask me for the one number that's missing.
```

### Check a fee letter for gaps

Take out the names and the fee.

```text
Read this scope of services as a client who's hoping for extra work at no cost. [paste with names and fees removed]
List every place the scope is vague: how many meetings, how many options, how many rounds of changes, who does permits, who hires engineers, what happens if the job stops.
Quote the line and ask the question I should answer. Don't write contract terms. Our lawyer or insurer reviews those.
```

## Sources

- AIA: AI toolkit for firms: https://aifirmtoolkit.aia.org/

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the AIA, NCARB and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't legal, code or engineering advice. The adopted code, your contract and your licensing board win.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the AIA, NCARB and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't legal, code or engineering advice. The adopted code, your contract and your licensing board win. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-architects/meetings-and-proposals/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

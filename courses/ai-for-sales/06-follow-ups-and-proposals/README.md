# Recaps, follow-ups and proposals

**Lesson page:** [automationsquad.ai/learn/ai-for-sales/follow-ups-and-proposals/](https://automationsquad.ai/learn/ai-for-sales/follow-ups-and-proposals/)  
**Course:** [AI for sales](../README.md), lesson 6

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to send a recap the same day and a proposal people can read in two minutes.

**Have ready:** your notes from a real call, with names taken out.

## Use their words, not yours

The best line in a proposal is something the buyer said. Write down two or three of their sentences during the call. Then the recap and the proposal nearly write themselves.

## Steps

1. **Write rough notes right after.** Five minutes, while you can still hear it. Star the lines they said.
2. **Send the request below.** It makes the recap first.
3. **Check who promised what.** AI likes to turn "we'll look at it" into "we'll do it".
4. **Send it the same day.** Ask them to correct anything that's wrong.
5. **Build the proposal from the recap.** Not from last month's proposal.

## Prompt: Recap from rough notes

Take out names, companies and prices first, or use an approved tool.

```text
Turn my rough call notes into a recap email to the buyer.

Format:
1. What you told me: three bullets, in their words where I starred them
2. What we agreed: who does what by when
3. What's still open
4. The next step, with a date

Rules:
- Under 150 words
- Only what's in my notes. If a date or owner is missing, write [ASK]
- Keep "maybe" as maybe. Don't turn an idea into a promise
- End by asking what I got wrong

Notes:
[paste]
```

## How to tell it worked

- The buyer replies "yes, that's right".
- Every promise has an owner and a date.
- No price or term that you didn't type yourself.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Our notes were messy on purpose and had no date for the IT check. It wrote [ASK] instead of guessing.

```text
Thanks for your time today. Here's my recap of our conversation.

1. What you told me
- "we lose half a day every monday" fixing double bookings.
- You have 3 locations.
- "my team hates new logins".

2. What we agreed
- Me: Send a sample setup by Thursday, Jan 14.
- You: Check with IT by [ASK].

3. What's still open
- Maybe start with one location. Not yet decided.
- Timing for the IT check.

4. The next step
Our next call is Jan 19 at 10am.

What did I get wrong?
```

## If you get stuck

Notes too messy? Record yourself talking for two minutes after the call and paste that text.

## More, when you need it

### Write a one-page proposal

Add prices and terms yourself, from your approved list.

```text
Write a one-page proposal from this recap. Plain English, under 350 words.
1. The problem, in their words
2. What changes for them, and by when
3. What we'll do and what we need from them
4. What it costs: [LEAVE BLANK, I'll fill this in]
5. What could go wrong, and how we'd handle it
6. The next step
Use only the recap. No results we can't prove. No legal terms.

[paste the recap]
```

### They went quiet

Make it easy to say no. A no is better than a maybe that eats your month.

```text
Write a note to a buyer who's been quiet for [number] weeks after a proposal.
The last thing we agreed: [one line]. What may have changed: [if I know]
Under 60 words. Offer three one-word answers: still on, later, or no.
No guilt and no fake deadline.
```

### Fill in the CRM

Paste cleaned notes and ask for your own field names.

```text
Turn these notes into CRM fields: [list your fields].
Use only the notes. Leave a field blank if the notes don't say. Don't rate how likely the deal is.

[paste notes without names]
```

## Sources

- Salesforce: State of Sales 2026: https://salesforce.com/news/stories/state-of-sales-report-announcement-2026

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the FTC, the FCC, a state law survey and a Salesforce report, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't legal advice, and we don't promise results.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the FTC, the FCC, a state law survey and a Salesforce report, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't legal advice, and we don't promise results. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-sales/follow-ups-and-proposals/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

# Bids and scopes without gaps

**Lesson page:** [automationsquad.ai/learn/ai-for-construction/bids-and-scopes/](https://automationsquad.ai/learn/ai-for-construction/bids-and-scopes/)  
**Course:** [AI for construction](../README.md), lesson 3

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to catch the thing everybody assumed somebody else had.

**Have ready:** a scope of work you may share, with names and prices removed.

## The gap is where the money goes

Who patches after the plumber? Who hauls the debris? Who pays for the lift? AI is good at asking dull questions like these. It's no good at pricing, because it doesn't know your crew, your town or this week's lumber.

## Steps

1. **Take out names and prices.** Yours and your subs'.
2. **Send the request below.** It looks for gaps and overlaps between trades.
3. **Check each one against the drawings.** Some will already be covered.
4. **Write your exclusions.** Clear ones, in plain words, before you send a price.
5. **Price it yourself.** Then have a second person check the math.

## Prompt: Find the gaps in this scope

No client, no address, no prices.

```text
Review this scope of work for a [type of project]. I'm bidding as the [general contractor / trade].

Scope:
[paste]
Trades involved: [list]

1. List work that this kind of job usually needs and that nobody clearly has. Think of demolition, protection, patching, permits, power, water, lifts, dumpsters, testing, cleaning, closeout.
2. List work that two trades might both think is theirs, or neither.
3. List words that could be read two ways, such as "as needed" or "match existing".
4. Write ten questions for the pre-bid meeting, most expensive first.
5. Draft inclusions and exclusions in plain English for me to edit.

No prices, no quantities. Tell me which drawing or spec section I should check for each item.
```

## How to tell it worked

- You found one item nobody had.
- Your exclusions are words a homeowner would understand.
- Every price is yours.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened a lot. The full answer was very long, so ask for the top ten if you try it. It never saw drawings, so its spec sections are places to look.

```text
Nobody clearly has:
- Permits and fees
- After-hours work
- Dust barriers
- Floor and elevator protection
- Dumpsters and hauling

Trades missing from your list: HVAC, sprinklers, fire alarm and dental equipment.

Two trades might both claim it: floor glue removal (demolition or flooring), and blocking for the cabinets (framing or millwork).

Could be read two ways:
- "As needed": only what's drawn, or anything to make the office work
- "To dental chairs": pipes to a point, or hooked up and tested

Ask first at the pre-bid meeting: how do the dental pipes get through the floor, and has the landlord approved work in the space below?
```

## If you get stuck

Too many "gaps"? Ask it to keep only items that could cost more than a day.

## More, when you need it

### Compare sub quotes

Call them A, B and C, and use a tool your company approved for prices.

```text
Compare these three quotes for [trade]. Vendors are A, B and C.
Table: included, excluded, allowances, who supplies materials, lead time, payment terms.
Show where they're not pricing the same work. Give me the question that would make them match.
Don't pick a winner and don't guess at missing items.

[paste with names removed]
```

### Explain the bid to a homeowner

They've never seen one.

```text
Rewrite this scope for a homeowner. Under 250 words, no trade jargon.
Say what we'll do, in order, what we won't do, what could change the price, what we need from them, and what the house will be like while we work.
Don't change any item and don't add promises.

[paste, without names or prices]
```

## Sources

- AGC and Sage, January 2026: estimating is a common use of AI: https://www.agc.org/news/2026/01/08/contractors-have-dampened-expectations-2026-apart-data-centers-and-power-projects-amid-worries-about

This course was written with AI help, using Claude, which Anthropic makes. The facts come from OSHA, the Associated General Contractors of America and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't safety, engineering or legal advice. The drawings, the code and your engineer win.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from OSHA, the Associated General Contractors of America and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't safety, engineering or legal advice. The drawings, the code and your engineer win. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-construction/bids-and-scopes/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

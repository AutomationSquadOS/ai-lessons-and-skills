# Write a listing people finish

**Lesson page:** [automationsquad.ai/learn/ai-for-real-estate-agents/listing-descriptions/](https://automationsquad.ai/learn/ai-for-real-estate-agents/listing-descriptions/)  
**Course:** [AI for real estate agents](../README.md), lesson 3

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to write a description from true facts, in the length your MLS allows.

**Have ready:** the fact sheet from lesson 1 and your MLS character limit.

## Lead with the thing only this home has

Beds and baths are already in the search results. Use the first line for the detail a buyer would tell a friend about. Then walk them through, front to back.

## Steps

1. **Choose the first line yourself.** You've been there. AI hasn't.
2. **Send the request below.** It has to mark anything it can't find in your facts.
3. **Check every noun.** Is it granite or quartz? Is that a bedroom or a den?
4. **Run the fair housing checker.** It's in [lesson 2](https://automationsquad.ai/learn/ai-for-real-estate-agents/fair-housing/#tool).
5. **Have the seller confirm the facts.** In writing. It takes them two minutes.

## Prompt: A listing from facts only

Paste the property facts. Leave out the seller.

```text
Write a listing description for the MLS. Limit: [number] characters.

Open with this detail: [the one thing]
Facts, the only ones you may use:
[paste]

Rules:
- Walk through it in order: outside, main rooms, kitchen, bedrooms, yard, then practical facts
- Specific beats grand. "Seats eight" beats "spacious"
- No "nestled", "boasts", "stunning", "dream home", "must see" or "won't last"
- Describe the property only. Never the kind of person who'd live there
- If a fact is missing, write [ASK SELLER]. Do not guess
- Name an update only with its year

Then give me: a 90-character headline, three photo captions, and a list of every claim I should be able to prove.
```

## How to tell it worked

- Every sentence has a fact in it.
- It fits the limit, counted in your MLS, not by AI.
- The seller confirmed it.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened. We said the counters were new "recently". It left them out and asked for the year.

```text
The kitchen table nook looks over a creek. A covered front porch leads to a living room with a wood stove and a dining room that seats eight. The kitchen features a gas range and a creek-facing nook. Three bedrooms and two baths complete the interior. The fenced yard has a creek along the back property line. Built in 1978, the home offers 1,720 square feet, a one-car garage, a 2021 roof and a 2019 furnace.

Headline: Creek Views from the Kitchen Nook, Covered Front Porch and Wood Stove

Prove it:
- Creek on the back line: property survey
- Roof, 2021: invoice or permit
- Square feet: measurements or property records

Counter year: [ASK SELLER]
```

## If you get stuck

Over the limit? AI counts characters badly. Ask it to cut one sentence at a time and paste into your MLS to check.

## More, when you need it

### Rewrite one listing for each place

Same facts, different job.

```text
Here is an approved listing description. Using only its facts, write:
1. A 40-word version for a yard sign page
2. An email to past clients, under 90 words, with a subject line
3. A 30-second script for a walk-through video, with what to show on screen
Describe the property only, never the buyer.

[paste]
```

### The listing has been up for weeks

Fresh eyes on the words. The price is still your talk to have.

```text
This listing has had [number] days and [number] showings. Feedback, in short: [list, no names].
1. What would make a buyer scroll past the first two lines?
2. What question does the feedback raise that the text doesn't answer?
3. Suggest three new first lines using only these facts.
Don't suggest a price.

Listing:
[paste]
```

## Sources

- NAR, September 2026: listing descriptions are the top use of AI: https://www.nar.realtor/newsroom/realtors-adopt-technology-to-save-time-and-improve-the-client-experience-nar-report-finds

This course was written with AI help, using Claude, which Anthropic makes. The facts come from federal rules, a California law, the National Association of Realtors and trade press, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't legal advice. Your broker, MLS and state rules win.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from federal rules, a California law, the National Association of Realtors and trade press, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't legal advice. Your broker, MLS and state rules win. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-real-estate-agents/listing-descriptions/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

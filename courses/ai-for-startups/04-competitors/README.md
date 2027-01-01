# Who else does this?

**Lesson page:** [automationsquad.ai/learn/ai-for-startups/competitors/](https://automationsquad.ai/learn/ai-for-startups/competitors/)  
**Course:** [AI for startups](../README.md), lesson 4

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to fill in a competitor table where every cell has a link.

**Have ready:** the two or three rivals you know already.

## Your biggest rival is a spreadsheet

"We have no competitors" tells an investor you didn't look. People deal with the problem somehow today. It may be a rival, a sticky note, or nothing at all. AI can search for all of it fast. It can also invent a company, so every cell needs a link you've opened.

| Kind | Example | Why it matters |
| --- | --- | --- |
| Does the same thing | Another waiting-list app | You need a reason to switch |
| Part of something bigger | The booking software they have | It may add yours for free |
| By hand | A clipboard at the front desk | It's free and it works |
| Nothing | The slot stays empty | Maybe it doesn't hurt enough |

## Steps

1. **Turn on web search.** Or use a [deep research](https://automationsquad.ai/learn/chatgpt/deep-research/) mode.
2. **Send the request below.** Ask for links, not opinions.
3. **Open every link.** Can't find the claim on the page? Delete the cell.
4. **Fill in the [table](https://automationsquad.ai/learn-files/ai-for-startups/competitor-table.csv).** With the date you looked. Prices move.
5. **Read their one-star reviews.** That's where your opening is.

## Prompt: Build a competitor table I can trust

Needs an AI that can search the web.

```text
Search the web and help me fill in a competitor table.

The problem: [problem]
Who has it: [who, where]
Rivals I know: [names]

Find up to eight ways these people deal with it today. Include at least: two products that do the same thing, one bigger product that could add it, and one way to do it by hand.

For each, a row: name, what it does in under 12 words, who it's for, price, how they get customers, one thing users complain about, the link for each fact, the date on the page.

Rules:
- If you can't find a fact, write NOT FOUND. Don't guess a price
- Copy the complaint in the user's own words, with the link
- If you're not sure a company still exists, say so
- Don't say we're better

Then tell me:
1. What they all do the same way
2. What nobody does, and the boring reason that might be true
3. Which one would hurt us most if it copied us on Monday
```

## How to tell it worked

- Every price has a link and a date.
- "By hand" or "nothing" is in the table.
- You know the boring reason nobody does it.

An example written by Automation Squad, not a real result:

```text
| Way | Price | Complaint | Link |
| Booking software | NOT FOUND, "contact us" | "The waitlist is buried in a menu." | [link] |
| Clipboard at the desk | Free | "We call ten people to fill one slot." | your interview 2 |

All the same: they make the clinic do the calling.

Nobody does: text the list for them. Boring reason: clinics may worry about texting rules.

Hurts most: the booking software.
```

## If you get stuck

It found 30 rivals? Keep the ones your interviews named. The rest are noise for now.

## More, when you need it

### Is a crowded market bad?

Not by itself. It means people pay for this. An empty one can mean nobody cares. Either way, you need one sentence on why someone would switch.

### Do I need the chart with two axes?

The one where you're always in the top right corner? Investors have seen it. A plain table with one honest row where a rival beats you is more believable.

## Sources

- Dropbox DocSend: what winning decks have: https://www.dropbox.com/resources/docsend-pitch-deck-research
- DocSend: building a pre-seed deck, 2026: https://www.docsend.com/blog/what-to-include-when-building-your-pre-seed-pitch-deck

This course was written with AI help, using Claude, which Anthropic makes. The facts come from Y Combinator, Carta, CB Insights, DocSend, the IRS, the companies' own credit pages and the other sources listed at the end of each lesson. The prompts and examples are ours, the startup in them is invented, and the prompts have not been run. It isn't legal, tax or investment advice. Have a startup lawyer read anything about shares before you sign.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from Y Combinator, Carta, CB Insights, DocSend, the IRS, the companies' own credit pages and the other sources listed at the end of each lesson. The prompts and examples are ours, the startup in them is invented, and the prompts have not been run. It isn't legal, tax or investment advice. Have a startup lawyer read anything about shares before you sign. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-startups/competitors/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

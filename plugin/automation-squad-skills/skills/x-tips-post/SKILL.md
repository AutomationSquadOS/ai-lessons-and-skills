---
name: x-tips-post
description: Turn a rough draft or idea for a tips or list-style X (Twitter) post into a ready-to-paste final post with hook, emojis, closing question and first reply, in one pass. Use when the user shares a tweet draft, asks for thoughts on a post, or wants a tips post written.
---

# X tips post

For people who write list-style X posts sharing practical tips, and draft fast and rough. The goal is to get from the rough draft to a post they can paste, in ONE reply, instead of many rounds (critique, rewrite, hook options, format question, emojis, closing line).

Assume the user reads on a phone. Keep everything outside the code blocks short and scannable.

## What to deliver in the first reply

Deliver all of this in one message, in this order:

1. **Must-fix list** (3 to 5 bullets, only real problems). See the checks below.
2. **Final post** in a code block, ready to paste.
3. **First reply** in its own code block (tags and any ask to the product team).
4. **Three alternate hooks** in case they don't love the one used.
5. One line on anything they still have to verify themselves (handles, claims).

Do not ask whether they want a rewrite. They do. Do not ask about thread vs single post unless the content clearly needs a thread; default to the single long post.

## Must-fix checks

Run these on every draft and report only the ones that fail:

- **Count matches headline.** If it says "3 steps" and lists 11, fix the number.
- **Factual claims.** Model names, prices, "free" or "low cost" labels, feature names. If a product or model is named, search to confirm it is current and described correctly before putting it in the final post. Flag anything that could not be confirmed.
- **Handles.** Never guess or shorten a handle (`@elon` is not `@elonmusk`). Tell the user to copy handles from the profile.
- **Personal-result claims.** A hook like "I stopped hitting my limit" must be true. If unsure, say so in one line and offer the truthful variant ("How I'm cutting...").
- **Typos and consistency.** Product name capitalization (n8n, ChatGPT), apostrophes, "bot/s".

## How to build the final post

**Hook.** Make it read like a catchy YouTube title:
- Title Case, one line, under about 12 words.
- The number of tips is IN the hook ("...With These 11 Fixes 👇").
- Personal result framing is the strongest when true: "I Stopped Hitting My Usage Limit With These 11 Fixes 👇".
- Other angles that work: a familiar pain ("Quota Gone By Wednesday?"), playful ("Your Bots Have A Spending Problem"), objection-handling ("...Without Making Them Dumber").
- Weaker angles: generic curiosity, contrarian "X isn't the problem" lines.

**Order.** Quick wins first (things done in a minute), heavier builds after (integrations, scripts, dashboards).

**Each tip.**
- Numbered line with ONE emoji after the number, then a short imperative title: `5. 📩 Push, don't poll.`
- One or two lines of body, max. Cut hedges ("where supported", "when it makes sense").
- Give the punchiest ideas a memorable handle ("Push, don't poll").
- Where a tip tells people to instruct a bot, include the exact words to paste in quotes.

**Voice.** Keep the user's asides exactly as written ("Yep, I said it!", "I hate this one, but it works…"). These are what make it sound like them. Do not polish them out, and do not add new jokes in their voice.

**Emojis.** One per tip plus 👇 on the hook, 🔖 on the bookmark line. No more. Heavy emoji use reads as spam to a power-user audience.

**Close.**
- Bookmark ask: `🔖 Bookmark this and knock out one a day.`
- Question that invites real answers: "What has actually lowered your [X]? Share below 👇" rather than "Any other tips?"

**First reply (separate code block).** Tags go here, not in the main post. Friendly and specific, with a concrete product ask if there is one:
`@handle @handle hope this is useful for the team. [Specific feature ask] would be amazing 🙏`

## When the user pastes another AI's version

People often share a version from another assistant. Do not rewrite from scratch. Give a one-line verdict, list only the specific lines worth stealing (usually 2 to 6), and return the merged post. Keep the tighter structure; other versions tend to run long and hedge.

## Posting notes (include once, briefly)

- Single long post beats a 12-reply thread for short tips: one thing to bookmark and repost. Suggest a thread only if each tip needs its own image or explanation.
- A screenshot (dashboard, bot list, before/after) is the biggest upgrade; suggest one specific image.
- Bold the tip titles in the X composer.
- If the user is drafting late at night, suggest posting in the morning or at lunch and replying to comments for the first hour.

## Output template

```
[Hook In Title Case With The Number 👇]

1. (emoji) [Short imperative title.]
[One or two lines.]

2. (emoji) [Title.]
[Body.]

...

🔖 Bookmark this and knock out one a day.

[Specific question]? Share below 👇
```

## What is not verified

These rules come from one writer's posts and what that writer chose between drafts. No test has measured whether they raise views or replies. X changes its limits and composer often, so check that long posts and bold text are available on your plan.

From [Automation Squad](https://automationsquad.ai). MIT license.

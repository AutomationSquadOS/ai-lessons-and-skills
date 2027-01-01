# Briefings and meeting notes

**Lesson page:** [automationsquad.ai/learn/ai-for-executive-assistants/briefings-and-minutes/](https://automationsquad.ai/learn/ai-for-executive-assistants/briefings-and-minutes/)  
**Course:** [AI for executive assistants](../README.md), lesson 6

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to make a one-page briefing they'll read, and send minutes the same day.

**Have ready:** one meeting next week with a company you can look up in public.

## One page: who, why, what to say

They'll read it in the elevator. Put the reason for the meeting on top, then what the other side wants, then three things to raise. Links go at the bottom for anyone who wants more.

## Steps

1. **Ask what they need to decide.** The briefing is built around that.
2. **Send the request below with web search on.** Public facts about the company only.
3. **Open each link.** Right company? Right year?
4. **Add the private part yourself.** History, tension, what they said last time. That stays out of AI.
5. **Print it or send it the night before.** Whichever they'll read.

## Prompt: A one-page briefing from public facts

Don't say who's meeting or why. Keep the reason general.

```text
Search the web and write a one-page briefing on [company], website [address], for someone about to meet them.

1. What they do, in two sentences
2. Three things that happened in the last six months, each with a link and a date
3. What a company in this position probably cares about. Mark as a guess
4. Three good questions to ask them
5. Anything sensitive to avoid, such as layoffs or a lawsuit, with a link

Rules: under 300 words. A link for every fact. If you can't find it, say "not found". Work facts only about people, nothing about family, health or home.
```

## How to tell it worked

- It fits on one page at a normal font size.
- Every link opens and matches.
- You added something no search would find.

## If you get stuck

Old news? Ask for the date of each item, then drop anything over six months.

## More, when you need it

### Turn notes into minutes

Use an approved tool for anything confidential. For board minutes, ask the company secretary or counsel how they want them.

```text
Turn these notes into meeting minutes. I've replaced names with roles.
Sections: decisions, actions (what, who, by when), open items, next meeting.
Use only the notes. Write [WHO?] or [WHEN?] if something is missing. Don't record opinions, jokes or who disagreed.
Under 200 words.

[paste]
```

### Prepare for an interview or a raise

Your work is easy to overlook. Write it down.

```text
Help me describe what I do as an assistant in terms of results. Leave out company names and private details.
What I did this year: [list]
Turn each into one line: what I did, what changed, a number if I have one. If I don't have a number, ask me a question that might find one. Don't invent any.
Then give me a 60-second answer to "what do you do all day?"
```

## Sources

- ASAP, May 2026: AI and administrative professionals: https://www.asaporg.com/articles/the-ai-conversation-is-missing-something-about-administrative-professionals/

This course was written with AI help, using Claude, which Anthropic makes. The facts come from a professional association, a state law survey and news reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. Your company's policies win.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from a professional association, a state law survey and news reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. Your company's policies win. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-executive-assistants/briefings-and-minutes/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

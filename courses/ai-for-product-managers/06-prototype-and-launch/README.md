# Prototype it, then launch it

**Lesson page:** [automationsquad.ai/learn/ai-for-product-managers/prototype-and-launch/](https://automationsquad.ai/learn/ai-for-product-managers/prototype-and-launch/)  
**Course:** [AI for product managers](../README.md), lesson 6

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to put something clickable in front of a person this week.

**Have ready:** one screen you can sketch on paper.

## Ugly today beats polished in March

You can ask an AI app for a working mock-up now, with no designer and no ticket. It's for learning, not for shipping. Show it to someone, say nothing, and watch where they get stuck.

## Steps

1. **Send the request below.** [Claude](https://claude.ai), [ChatGPT](https://chatgpt.com) and [Gemini](https://gemini.google.com) can all show a page you can click.
2. **Use made-up data in it.** Never a real customer's.
3. **Give five people one task.** "Cancel next week's order." Don't help.
4. **Throw it away.** Keep what you learned. Prototype code isn't product code.

## Prompt: Make a rough prototype

Rough on purpose.

```text
Build a clickable prototype as one web page I can open here.

Who it's for: [person and situation]
The one task they should finish: [task]
Screens: [two or three, in order]

Rules:
- Gray boxes and plain text. It should look unfinished, so people tell me the truth
- Made-up data that looks real, including one very long name and one empty list
- Every button does something, even if it only says "not built"
- Works on a phone
- Nothing is saved or sent

Add a small "start over" link. Then give me a five-minute test script: one task, what to watch for, and two questions to ask at the end. No leading questions.
```

## How to tell it worked

- A real person clicked it.
- You kept quiet while they were stuck.
- You changed your mind about something.

## If you get stuck

People only say "looks nice"? Give them a task, not a tour.

## More, when you need it

### Write release notes for humans

What changed for them, not for you.

```text
Turn this change list into release notes for customers. [paste]
For each: what you can do now, in one line, starting with a verb. Then where to find it. Then who it affects.
Put anything that takes something away, or changes what a button does, first and in plain words. Leave out internal work.
No "we're excited", no "seamless", no "various improvements". Flag anything I should tell support about before it goes out.
```

### Did it work?

Decide what you'll look at before you launch.

```text
We launched [change] on [date]. The number we wanted to move: [metric]. Before and after: [numbers]. Other things that changed around then: [list]
Help me be honest. What else could explain this? What would I expect to see if it did nothing? Which group of users should I split out?
Show the math. End with one of: keep, fix, turn off or can't tell yet, and what would settle it.
```

## Sources

- Nielsen Norman Group: why you still test with real people: https://www.nngroup.com/articles/synthetic-users/

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the Nielsen Norman Group, Mixpanel's survey and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the Nielsen Norman Group, Mixpanel's survey and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-product-managers/prototype-and-launch/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

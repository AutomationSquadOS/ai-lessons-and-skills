# Talk to five people

**Lesson page:** [automationsquad.ai/learn/ai-for-startups/customer-interviews/](https://automationsquad.ai/learn/ai-for-startups/customer-interviews/)  
**Course:** [AI for startups](../README.md), lesson 3

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to ask questions that get the truth, not a polite yes.

**Have ready:** the names of five people who have the problem.

## "Would you use this?" is a trap

People are nice, so they say yes. Y Combinator's advice is to skip your idea and ask about the last time the problem happened. These are the five questions they teach:

- What's the hardest part about [doing this]?
- Tell me about the last time that happened.
- Why was that hard?
- What have you done to try to fix it?
- What don't you love about what you tried?

## Steps

1. **Write your own questions first.** Six is plenty.
2. **Send the request below.** It marks the ones that lead people.
3. **Have five short calls.** 20 minutes. Don't pitch. If you're talking, you're losing.
4. **Fill in the [notes sheet](https://automationsquad.ai/learn-files/ai-for-startups/interview-notes.csv).** Their words, not yours. No names.
5. **Count.** How many already spend time or money on this? That's the number that matters.

## Prompt: Fix my interview questions

Use it before the calls. It can't replace them.

```text
I'm about to interview people who may have this problem: [problem]. They are: [who].

My questions:
[paste]

Check each one and make a table: the question, OK or PROBLEM, why, a better version.

It's a PROBLEM if it:
- mentions my idea
- asks about the future ("would you", "how much would you pay")
- can be answered with yes or no
- has the answer inside it
- is really two questions

Rewrite them to ask about the last time it happened. Keep the total to six or fewer.

Then give me:
1. A short message that asks for 20 minutes and doesn't pitch
2. Three ways to say "tell me more" without leading
3. Four answers that sound like good news but aren't, and what to ask next

Don't pretend to be a customer. Don't guess what they'll say.
```

## How to tell it worked

- No question mentions your product.
- You heard a story with a day in it, like "last Tuesday".
- You wrote down one thing that surprised you.

An example written by Automation Squad, not a real result:

```text
Your question: "Would a tool that fills cancelled slots help you?"
PROBLEM: it pitches, and a polite person says yes.
Better: "Tell me about the last cancellation. What did you do next?"

Your question: "How much would you pay?"
PROBLEM: it's about the future.
Better: "What do you pay for now to deal with this?"

Sounds good, but isn't: "Cool, keep me posted!"
Ask next: "Who else here deals with this? Could I talk to them today?"
```

## If you get stuck

Can't find five people? That's an answer too. If you can't reach five to talk, how will you reach five hundred to sell?

## More, when you need it

### Can't AI play the customer?

It can help you practice. It can't tell you if the problem is real. It only knows what people wrote down, and your customer's odd little workaround isn't in there.

### How many is enough?

Start with five. If you hear the same story three times, go deeper on it. If you hear five different ones, you may be talking to five kinds of people.

### Can AI read my notes after?

Yes, without names. Ask for the exact words behind every pattern and a count, not a summary. [Learn how customers talk](https://automationsquad.ai/learn/ai-for-marketing/customer-research/) has a prompt for that.

### Can I record the call?

Ask first, every time. Some US states need everyone on the call to agree.

## Sources

- Y Combinator: how to talk to users: https://www.ycombinator.com/blog/startup-school-week-1-recap-kevin-hale-and-eric-migicovsky
- NYU Entrepreneurial Institute: AI in customer discovery: https://entrepreneur.nyu.edu/blog/2026/02/16/how-to-use-ai-to-improve-and-accelerate-customer-discovery/

This course was written with AI help, using Claude, which Anthropic makes. The facts come from Y Combinator, Carta, CB Insights, DocSend, the IRS, the companies' own credit pages and the other sources listed at the end of each lesson. The prompts and examples are ours, the startup in them is invented, and the prompts have not been run. It isn't legal, tax or investment advice. Have a startup lawyer read anything about shares before you sign.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from Y Combinator, Carta, CB Insights, DocSend, the IRS, the companies' own credit pages and the other sources listed at the end of each lesson. The prompts and examples are ours, the startup in them is invented, and the prompts have not been run. It isn't legal, tax or investment advice. Have a startup lawyer read anything about shares before you sign. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-startups/customer-interviews/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

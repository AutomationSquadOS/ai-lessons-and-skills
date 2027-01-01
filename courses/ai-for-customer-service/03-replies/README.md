# Write a reply that ends the thread

**Lesson page:** [automationsquad.ai/learn/ai-for-customer-service/replies/](https://automationsquad.ai/learn/ai-for-customer-service/replies/)  
**Course:** [AI for customer service](../README.md), lesson 3

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to answer the whole question the first time, so nobody has to write back.

**Have ready:** the facts of one case, looked up in your own system.

## Answer, action, date

Most second emails happen because the first one skipped something: what you did, what they do, or when. Put those three in every reply and the thread usually stops.

## Steps

1. **Look it up first.** Write three plain facts: what happened, what you did, what's next.
2. **Send the request below.** Facts only, no names or order numbers.
3. **Run the checker.** It's [on this page](https://automationsquad.ai/learn/ai-for-customer-service/replies/#tool). It looks for blame, fog and a missing date.
4. **Put the details back.** Paste into your support system, then add the name and order number there.

## Prompt: A reply that answers everything

Describe the case. Don't paste the customer's message.

```text
Write a customer support reply.

What they asked, in my words: [such as: where is my order, it's a week late]
What happened: [such as: the carrier lost it]
What I've done: [such as: sent a new one today]
What they need to do: [nothing / one step]
When: [date or time]
Their mood: [calm / worried / angry]

Rules:
- First sentence: the answer
- Under 100 words
- Take responsibility in one line. Don't blame the carrier, the system or them
- Use only my facts. If something is missing, ask me before you write
- No "unfortunately", "per our policy" or "any inconvenience"

Then list the two questions they'd most likely write back with, so I can answer those too.
```

## How to tell it worked

- Someone who reads only the first line knows the answer.
- There's a date or a time in it.
- The two likely questions are already answered.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened. The delivery date was ours, and it told us to check it.

```text
Your original order was lost, and I've sent a replacement today with two-day shipping, arriving Thursday, January 14.

We take full responsibility for getting your order to you, and we've let you down.

I'm sorry your birthday gift didn't arrive on time. I understand your frustration.

You don't need to do anything. Your replacement is already on its way.

They'll likely ask next:
- Can you send me the tracking number?
- Can I get a refund or something back, since it missed the birthday?

Check before you send: does Thursday fit two-day shipping?
```

## If you get stuck

Sounds like a robot? Tell it one true detail you noticed, such as "it was a birthday gift".

## More, when you need it

### Say no without losing them

Say what you can do right after what you can't.

```text
Write a reply that says no to a customer.
They want: [request, no personal details]
Why we can't, in one honest line: [reason]
What I can do instead: [one or two options I'm allowed to offer]

Say no in the first two sentences. Don't hide it. No "unfortunately" and no "policy".
Then give the options as a choice they can answer in one word. Under 90 words.
```

### Reply in another language

Handy, but have someone who speaks it check anything about money, safety or deadlines.

```text
Translate this support reply into [language] for a customer in [country].
Polite and plain, the way a local shop would write it.
Keep amounts, dates and product names exactly the same.
Then translate it back into English, word for word, so I can check the meaning.

[paste the reply without personal details]
```

### Answer a public review

Short, kind, and take it private. Never confirm that someone is a customer if that's sensitive in your line of work.

```text
Write a public reply to a [number]-star review. In my words, it says: [summary, no name].
What's true: [facts]. What we've done: [action].
Under 60 words. Thank them for one specific thing, own what's ours, and invite them to contact [address].
Don't argue, don't offer money in public, and don't ask them to change the review.
```

## Sources

- FTC: questions and answers on the reviews rule: https://www.ftc.gov/business-guidance/resources/consumer-reviews-testimonials-rule-questions-answers

This course was written with AI help, using Claude, which Anthropic makes. The facts come from Gartner, a law firm's summary of a tribunal ruling and the FTC, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't legal advice, and your company's policies win.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from Gartner, a law firm's summary of a tribunal ruling and the FTC, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't legal advice, and your company's policies win. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-customer-service/replies/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

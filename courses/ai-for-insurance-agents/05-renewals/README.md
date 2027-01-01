# Renewals that start early

**Lesson page:** [automationsquad.ai/learn/ai-for-insurance-agents/renewals/](https://automationsquad.ai/learn/ai-for-insurance-agents/renewals/)  
**Course:** [AI for insurance agents](../README.md), lesson 5

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to find out what changed before the renewal, and explain a price rise calmly.

**Have ready:** next month's renewals, and what you asked last year.

## Ask what changed

A new teenager driving. A finished basement. A side business in the garage. Clients don't think to tell you, and that's how a gap starts. Six short questions, 60 days ahead, do more than any clever email.

## Steps

1. **Sort next month's list.** Do it in your agency system, not in a chat.
2. **Write your six questions.** The request below drafts them by type of client.
3. **Send them early.** One screen, yes or no answers.
4. **Fill in the review sheet.** Use the [renewal review sheet](https://automationsquad.ai/learn-files/ai-for-insurance-agents/renewal-review.csv). Write down what you offered and what they said no to.

## Prompt: Six questions before a renewal

By type of client, never by name.

```text
Write six short questions to send a [homeowner / auto / small business: type] client 60 days before renewal.

Each one:
- Asks about something in their life or business that may have changed
- Can be answered yes or no
- Is one line, in everyday words
- Has a note for me only: why it matters and what to check

Then write a two-line opening and a one-line close with how to reach me: [phone].

Don't say what's covered. Don't mention price. Don't ask for health, account or license numbers by email.
```

## How to tell it worked

- A client can answer from their phone in a minute.
- Every yes gets a call from a person.
- You have it in writing when they turn something down.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened.

```text
Your home insurance renewal is about 60 days away, and I'd like to see if anything has changed. Please reply yes or no to these six quick questions.

1. Have you made any repairs, upgrades or additions to your home?
2. Has anyone moved into or out of your home?
3. Has anyone started running a business from your home?
4. Have you started renting out any part of your home?
5. Have you added any pets, a pool or a trampoline?
6. Have you bought any expensive jewelry, artwork or other valuables?

If you answered yes to anything or would like to talk, please call me at [phone].

For you only, question 1: rebuilding needs may have changed. Check roof age, square footage and the replacement cost estimate.
```

## If you get stuck

Nobody replies? Send only the two questions most likely to matter, by text, if they've agreed to texts.

## More, when you need it

### Explain a price increase

Tell them before the bill does. Use the reason your carrier gave.

```text
Write an email telling a client their renewal went up. No name.
Old price: [amount]. New price: [amount]. Reason the carrier gave: [reason]. What I've already checked: [list]. Choices I can offer: [list, with what each one gives up]
Under 130 words. First line has the new number. Say what they'd lose with each cheaper choice.
No "unfortunately", no blame, no promise to find a lower price. End with a time to talk.
```

### A client says no to something important

Confirm it in writing the same day. Your E&O carrier will thank you.

```text
Write a short, kind note confirming that a client turned down [coverage]. No name.
Say: what I offered, in one plain line with no claim about what it would pay. What they chose. The date. That they can change their mind by calling me, and that a change isn't in place until I confirm it.
Ask them to reply "yes, that's right". Under 90 words. No pressure.
```

## Sources

- Big "I": top tips to prevent common errors and omissions claims: https://www.independentagent.com/vu_resource/five-top-tips-to-prevent-the-most-frequent-errors-omissions-claims-against-insurance-agencies/

This course was written with AI help, using Claude, which Anthropic makes. The facts come from insurance trade groups, an errors and omissions insurer, regulators and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't legal, compliance or insurance advice. The policy wording, your carrier and your state's rules win.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from insurance trade groups, an errors and omissions insurer, regulators and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't legal, compliance or insurance advice. The policy wording, your carrier and your state's rules win. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-insurance-agents/renewals/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

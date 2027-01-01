# Client emails that get an answer

**Lesson page:** [automationsquad.ai/learn/ai-for-accountants/client-emails/](https://automationsquad.ai/learn/ai-for-accountants/client-emails/)  
**Course:** [AI for accountants](../README.md), lesson 6

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to chase documents, explain a bill and give bad news without sounding like a form letter.

**Have ready:** one email you've been putting off.

## One email, one ask, one date

Clients skip long emails. Put the ask and the date in the first two lines. Write "[client]" in the chat and fill in names and amounts in your own mail app.

## Steps

1. **Say what you need them to do.** One thing. If it's five documents, that's one list.
2. **Send the request below.** Keep names, balances and account numbers out.
3. **Cut the first sentence.** It's usually "I hope this finds you well".
4. **Fill in the private parts yourself.** Use your secure portal for documents, not email.

## Prompt: Chase missing documents

It gives you three, from friendly to firm.

```text
Write three short emails asking a client for missing documents. Use [client] and [due date] as blanks. I'll fill them in.

What's missing: [such as bank statements for two months, a loan statement]
Why it matters to them: [such as we can't file on time without it]
How to send it: through our secure portal

Email 1: friendly, first ask.
Email 2: a week later, shorter, says what happens if it doesn't arrive.
Email 3: final, calm, says what we will do and when.

Under 90 words each. The ask and the date go in the first two lines. Use a checklist for the documents.
No "I hope this finds you well". No jargon.
Give me a subject line for each.
```

## How to tell it worked

- A client could answer from a phone in a minute.
- The date is near the top.
- No private detail was typed into the chat.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened to the first and last of three emails.

```text
1. Friendly first request
Hi [client],
Please upload the following documents to our secure portal by [due date].
- Bank statements for two months
- Loan statement
Receiving these on time will help us meet your filing deadline and avoid delays.

3. Final reminder
Hi [client],
Please upload the remaining documents to our secure portal by [due date].
If we do not receive these documents by the stated date, we will put your filing on hold and resume work once they are received. This will result in a missed filing deadline.
```

## If you get stuck

Sounds like a bank? Paste two emails you've written, with the private parts removed, and ask it to match them.

## More, when you need it

### Explain a tax idea to a client

Check it against the source before you send it.

```text
Explain [idea, such as estimated taxes] to a client with no accounting background.
Under 120 words. One everyday comparison. No code sections.
End with the one thing they should do and when.
Then list the claims in your answer that I should check on irs.gov.
```

### Tell a client the fee is going up

Decide the number and the reason first. AI only helps with the wording.

```text
Write an email telling a client our monthly fee goes from [old] to [new] on [date].
The real reason: [reason]. What they get: [list].
Say it in the first two sentences. No apology, no sales talk.
Give them an easy way to ask questions.
Under 110 words.
```

### Can it answer client emails for me?

Pasting a client's email into your own account shares their information. Sum up the question in general terms, or use the tool your firm approved for it.

## Sources

- IRS Office of Professional Responsibility: AI guidelines, June 24, 2026 (PDF): https://www.irs.gov/pub/opr-taxpros/issue-number-2026-19-introductory-guidelines-for-responsible-ai-use-in-federal-tax-practice.pdf

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the IRS, accounting journals, named surveys and the rules themselves, listed at the end of each lesson. The prompts and examples are ours, and the numbers are made up. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't tax, legal or accounting advice.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the IRS, accounting journals, named surveys and the rules themselves, listed at the end of each lesson. The prompts and examples are ours, and the numbers are made up. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't tax, legal or accounting advice. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-accountants/client-emails/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

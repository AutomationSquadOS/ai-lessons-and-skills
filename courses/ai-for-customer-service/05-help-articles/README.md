# Turn answers into help articles

**Lesson page:** [automationsquad.ai/learn/ai-for-customer-service/help-articles/](https://automationsquad.ai/learn/ai-for-customer-service/help-articles/)  
**Course:** [AI for customer service](../README.md), lesson 5

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to write the article once, so you stop typing the same answer.

**Have ready:** the question you've answered most this week.

## Title it the way they'd ask it

Nobody searches for "Return Merchandise Procedure". They search for "send something back". Use the customer's words in the title, answer in the first line, then give the steps.

## Steps

1. **Do the steps yourself.** Write down every click, in order. Old notes are often wrong.
2. **Send the request below.** It can only use the steps you give it.
3. **Watch someone follow it.** Pick a person who's never done it. Don't help. Note where they stop.
4. **Fix those spots and publish.** Add the date you checked it.

## Prompt: One question, one article

Use steps you've just tested.

```text
Write a help center article.

The question, the way customers ask it: [such as: how do I change my delivery address]
The short answer: [one line]
The steps I just tested: [paste them in order]
What can go wrong: [list]
When they should contact us instead: [list]

Format:
- Title: the question in their words
- First line: the answer
- Numbered steps, one action each, with button names in bold
- "If that didn't work": what can go wrong, and the fix
- How to reach a person

Rules: only my steps. Don't invent a menu or button. Under 300 words.

Then give me eight other ways a customer might type this question.
```

## How to tell it worked

- Someone new finished it without asking you.
- Every button name matches the screen.
- There's a way to reach a person at the end.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened to four of the eight ways customers might ask.

```text
How do I change my delivery address?
You can change your delivery address until your order ships.

1. Open Orders.
2. Select the order you want to update.
3. Press Edit address.
4. Enter your new delivery address.
5. Press Save.

If that didn't work
- The Edit address button is gray: your order has already shipped. Contact us for help.
- Your new address is outside our delivery area: enter an address within our delivery area.

Customers might also ask
- How can I update my shipping address?
- I put the wrong delivery address. How do I fix it?
- Can I send my order to a different address?
- Is it too late to change my delivery address?
```

## If you get stuck

Too long? One article, one question. Split it.

## More, when you need it

### Find out what to write next

Take names and order numbers out before you paste.

```text
Here are [number] customer questions with personal details removed.
Group them by what the person was trying to do. For each group: a plain name, how many, two example questions, and whether a help article could have answered it.
Count carefully and list the question numbers in each group so I can check.
Put the group with the most avoidable questions first.

[paste a numbered list]
```

### Check old articles

Do ten at a time.

```text
Here is a help article and what changed in our product.
List every sentence that is now wrong, or that you can't confirm from the changes. Suggest new wording only where the changes tell you the answer.

Article:
[paste]

What changed:
[list]
```

### Can AI count complaints correctly?

Not reliably on a long list. Ask for the numbers of the items in each group, then spot-check one group by hand. For exact counts, use the tags in your support system.

## Sources

- Digital.gov: federal plain language guide: https://digital.gov/guides/plain-language

This course was written with AI help, using Claude, which Anthropic makes. The facts come from Gartner, a law firm's summary of a tribunal ruling and the FTC, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't legal advice, and your company's policies win.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from Gartner, a law firm's summary of a tribunal ruling and the FTC, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't legal advice, and your company's policies win. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-customer-service/help-articles/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

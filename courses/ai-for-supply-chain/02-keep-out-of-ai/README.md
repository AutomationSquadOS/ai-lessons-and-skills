# What to keep out

**Lesson page:** [automationsquad.ai/learn/ai-for-supply-chain/keep-out-of-ai/](https://automationsquad.ai/learn/ai-for-supply-chain/keep-out-of-ai/)  
**Course:** [AI for supply chain](../README.md), lesson 2

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to tell what's safe to paste and what AI should never decide.

**Have ready:** nothing. This takes five minutes.

## Your supplier's price is a secret you both keep

You know what your customers pay. You know what your supplier charges. Plenty of people would like to know both. So the names come off before anything goes in, and some things don't go in at all.

- **Keep out:** bank details, logins, customer lists, anything under a secrecy agreement.
- **Don't trust it for:** tariff codes, duty rates, or whether an email is real.
- **Fine:** a quote with the names off, your own costs, an email you're about to send.

## Steps

1. **Try the picker.** It's [on this page](https://automationsquad.ai/learn/ai-for-supply-chain/keep-out-of-ai/#tool).
2. **Make a name list on paper.** Supplier A, Supplier B, Customer 1. Use those in the chat.
3. **Send the request below.** It writes a one-page rule for the office and the warehouse.
4. **Hang it up by the computer.** The bank line matters most.

## Prompt: Write our one-page AI rule

For the office and the warehouse.

```text
Write a one-page rule about using AI for a small business that buys and resells goods. Plain words. No legal language.

About us: [people, what we sell, where we buy]. AI tools people use: [list, or "I don't know"].

It must say:
1. What never goes in: bank details, logins, customer lists, signed contracts, anything a supplier or customer told us to keep secret
2. What goes in with names taken off: quotes, purchase orders, emails
3. AI never picks a tariff code, a duty rate or a country of origin. Say who does: [broker or role]
4. AI never decides if an email or a bank change is real. Somebody calls a number we already had: [role]
5. Who reads anything before it goes to a supplier or customer: [role]
6. What to do if somebody pasted the wrong thing: tell [role] today, no trouble for saying so

Keep it to one page. End with a line for a name and a date. List anything you had to guess.
```

## How to tell it worked

- It fits on one page.
- It names who calls about a bank change.
- The warehouse can read it too.

An example written by Automation Squad, not a real result:

```text
Using AI here

1. Never: bank numbers, passwords, our customer list, signed contracts.

2. Names off first: quotes, orders, emails. Write Supplier A.

3. Tariff codes and duty come from our customs broker. Not from a chat.

4. New bank details in an email? Stop. [NAME] calls the number on our old invoice.

5. [NAME] reads it before it goes out.

6. Pasted the wrong thing? Say so today. Nobody's in trouble for that.
```

## If you get stuck

Did a quote already go in with the names on? Delete that chat, and take names off from now on.

## More, when you need it

### Why not ask AI if an email is fake?

Because a good fake has good spelling. Thieves often get into a real supplier's email and write from there. Nothing in the words gives it away. A phone call does.

### Do chats train the AI?

On many personal accounts they can, unless you turn it off. Here's [the switch in ChatGPT](https://automationsquad.ai/learn/chatgpt/privacy-and-deleting/). Business plans usually have different rules, so read yours.

### Can I paste a supplier's contract?

Look for a part about confidentiality first. If there is one, ask your question in general words, or take it to a lawyer.

## Sources

- FBI: business email compromise: https://www.ic3.gov/PSA/2023/psa230609

This course was written with AI help, using Claude, which Anthropic makes. The facts come from US customs law and guidance, the FBI, a university operations text, published studies and the other sources listed at the end of each lesson. The prompts and examples are ours, the companies and numbers in them are invented, and the prompts have not been run. It isn't customs, legal, tax or financial advice. A licensed customs broker can give you that.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from US customs law and guidance, the FBI, a university operations text, published studies and the other sources listed at the end of each lesson. The prompts and examples are ours, the companies and numbers in them are invented, and the prompts have not been run. It isn't customs, legal, tax or financial advice. A licensed customs broker can give you that. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-supply-chain/keep-out-of-ai/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

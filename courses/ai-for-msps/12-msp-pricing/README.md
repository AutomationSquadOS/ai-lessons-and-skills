# What to charge for each user

**Lesson page:** [automationsquad.ai/learn/ai-for-msps/msp-pricing/](https://automationsquad.ai/learn/ai-for-msps/msp-pricing/)  
**Course:** [AI for MSPs and IT support](../README.md), lesson 12

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to set a price per user that pays your techs and leaves something over.

**Have ready:** your tool bills, and what a tech really costs you.

## Don't copy the shop down the road

They may be losing money. N-able, which sells to MSPs, guesses $110 to $175 a user each month for standard service in 2026, and $200 to $275 with strong security. But a 2023 Kaseya survey found $50 to $100 was the most common band. So the market won't tell you. Your costs will.

- **Tools:** everything you pay for each user, backup too.
- **Techs:** what one costs a year, shared over the users they can look after.
- **The rest:** rent, van, insurance, you.
- **Margin:** the part of the price you keep. 40% margin isn't cost plus 40%.

## Steps

1. **Add up your tool bills for a user.** Look at the invoices, not the price lists.
2. **Put your numbers in the calculator.** It's [on this page](https://automationsquad.ai/learn/ai-for-msps/msp-pricing/#tool).
3. **Check your worst client.** Hours last quarter times what an hour costs you.
4. **Send the request below.** It looks for work you do for free.
5. **Raise the price on renewal, with notice.** And put a yearly increase in the next contract.

## Prompt: Find the work I do for free

No client names. Hours and types are enough.

```text
I price my IT service per user each month. Look for work that isn't in the price. Don't do the sums. I have a calculator.

What the price includes, in my own words: [paste from the contract]
What's extra: [paste]
One client's tickets last quarter, by type with hours: [paste]
Other time we spent on them: [drives, calls with their software maker, projects]

1. Sort the hours: clearly included, clearly extra, and "nobody knows". Show the lines that made it unclear
2. Which types eat the most time, and could be fixed once instead of every week?
3. Write better lines for "included" and "not included". Plain words. Cover new people, moves, home offices, their own gadgets, nights, other companies' software
4. Write the note for this client about the change. Friendly, 120 words, with a date. Say what they'll get, not what it costs us
5. Name one client type I should say no to, if my numbers show it

Don't tell me what others charge. Don't promise they'll accept.
```

## How to tell it worked

- The price covers a sick tech and a price rise from your tool maker.
- "Included" fits on half a page.
- You know which client costs you money.

An example written by Automation Squad, not a real result:

```text
NOBODY KNOWS: 14 hours
"Help with their accounting program." The contract says "support for software". Whose?

FIX IT ONCE
The same printer, 6 hours. Replace it.

BETTER LINE
"We keep your computers, email and network running. For your accounting program, we call its maker for you, up to 1 hour a month."
```

## If you get stuck

Afraid to raise prices? Start with new clients. Then the ones whose contracts are ending.

## More, when you need it

### Per user or per device?

Per user is easier to explain, since one person now has a laptop, a phone and a tablet. Per device fits shops and factories, where five people share a machine. In Kaseya's 2023 survey, the biggest group did both.

### Should I offer three packages?

Two are easier. And keep the safety basics in both. You don't want to explain after a break-in that backup was in the better one.

### What about projects?

Price them on their own, with a list of what's in. [Scope of work](https://automationsquad.ai/learn/ai-for-consultants-and-agencies/scope-of-work/) has the page for it.

## Sources

- N-able: MSP pricing, August 2026: https://www.n-able.com/blog/msp-pricing-guide
- Flamingo: Kaseya's 2023 price survey, summed up: https://www.flamingo.run/blog/msp-pricing-models

This course was written with AI help, using Claude, which Anthropic makes. The facts come from CISA, NIST, Microsoft, Google, Nerdio, Kaseya and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, Fernhill IT is invented, and the prompts have not been run. It isn't legal or insurance advice.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from CISA, NIST, Microsoft, Google, Nerdio, Kaseya and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, Fernhill IT is invented, and the prompts have not been run. It isn't legal or insurance advice. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-msps/msp-pricing/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

# An SLA you can keep

**Lesson page:** [automationsquad.ai/learn/ai-for-msps/sla-template/](https://automationsquad.ai/learn/ai-for-msps/sla-template/)  
**Course:** [AI for MSPs and IT support](../README.md), lesson 6

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to write a service agreement in plain words, and know what 99.9% means.

**Have ready:** your last three months of tickets, with the times.

## 99.9% is 43 minutes a month

A service level agreement says how fast you answer and what happens if you don't. Write it from what you really did last quarter, not from what sounds good. Then take a little off. A promise you keep every month is worth more than a brave one.

| How bad | Example | We answer | We aim to fix |
| --- | --- | --- | --- |
| 1. Everybody stopped | No internet, no server | 30 minutes | 4 hours |
| 2. One team, or one key person | Payroll can't print on payday | 2 hours | 8 work hours |
| 3. One person, can work | Slow laptop | 4 work hours | 2 work days |
| 4. A wish | A second screen | 1 work day | We agree on a date |

## Steps

1. **Look up your real times.** How fast were 9 out of 10 tickets answered?
2. **Play with the uptime calculator.** It's [on this page](https://automationsquad.ai/learn/ai-for-msps/sla-template/#tool).
3. **Fill in the [service agreement](https://automationsquad.ai/learn-files/ai-for-msps/sla.md).** The times above are an example. Use yours.
4. **Send the request below.** It reads your draft like an annoyed client.
5. **Have a lawyer look once.** Above all at the part about money back.

## Prompt: Which of these promises will hurt me?

Take out the client's name and the prices.

```text
Read my service agreement twice. First as a client whose office has been down for three hours. Then as the owner of the small IT company that signed it.

My draft:
[paste]
What we can really do:
- Techs: [number], on duty [hours], on call [yes or no, who]
- Last quarter, 9 out of 10 tickets got an answer within: [time]
- Things we depend on and don't control: [internet provider, Microsoft, a software maker]

As the client: quote every line I could read two ways, and say what I'd think it means.
As the owner: quote every line we can't keep with these people and hours. Nights, holidays and a tech on vacation count.

Check that it says:
- when the clock starts, and when it stops to wait for the client
- "answer" and "fix" as two different things
- who decides how bad it is
- what's not covered, and when somebody else is down
- what happens if we miss, and the most we'd owe
- how we both measure it, and how to end it

Give me a plainer sentence for each problem. Don't invent times. Use [TIME].
```

## How to tell it worked

- You kept every line of it last quarter.
- "Answer" and "fix" aren't mixed up.
- A client understands it without you.

An example written by Automation Squad, not a real result:

```text
TWO WAYS TO READ IT
"Response within 1 hour." The client hears: fixed in an hour. Write: "A person answers within [TIME] and tells you what happens next."

YOU CAN'T KEEP
"24/7 support." You have three techs and nobody on call on Sundays.

MISSING
What if the internet provider is down? The clock should stop, and you should still pick up the phone.
```

## If you get stuck

The client wants "everything in an hour"? Say yes to level 1, and show the price of the rest.

## More, when you need it

### How much is 99.99%?

4.3 minutes in a 30-day month. One restart with updates can eat that. Agree on hours for planned work, and leave them out of the count.

### What does Microsoft promise?

Its training page shows an example: below 99.9% in a month gives a 25% credit, below 99% half, below 95% all of it. The real numbers are in the agreement for each product, and somebody has to ask for the money. So don't promise more than the service under you does.

### SLA or contract?

The contract says who pays what and who's responsible. The SLA says how fast and how well. Keep the SLA as an extra page, so you can change the times without opening the contract.

## Sources

- N-able: answer time and fix time: https://www.n-able.com/blog/sla-resolution-response-times
- Microsoft Learn: how service levels and credits work: https://learn.microsoft.com/training/modules/describe-support-offerings-for-microsoft-365-services/3-explain-service-level-agreements

This course was written with AI help, using Claude, which Anthropic makes. The facts come from CISA, NIST, Microsoft, Google, Nerdio, Kaseya and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, Fernhill IT is invented, and the prompts have not been run. It isn't legal or insurance advice.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from CISA, NIST, Microsoft, Google, Nerdio, Kaseya and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, Fernhill IT is invented, and the prompts have not been run. It isn't legal or insurance advice. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-msps/sla-template/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

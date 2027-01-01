# AI that answers the phone

**Lesson page:** [automationsquad.ai/learn/ai-for-call-centers/ai-phone-agent/](https://automationsquad.ai/learn/ai-for-call-centers/ai-phone-agent/)  
**Course:** [AI for call centers](../README.md), lesson 5

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to decide if an AI should pick up, and test it before a customer does.

**Have ready:** your most common reasons for calling, and the price of one plan.

## Let it take messages before you let it take decisions

An AI receptionist picks up, talks, and can book or pass a call on. Start it where nobody answers now: nights, lunch, the third call at once. There it beats voicemail, not a person. And always leave a way out. In a Gartner survey, 87% of customers said there must be one.

| Let it | Not yet | Never |
| --- | --- | --- |
| Give hours and address | Change a booking | Say what's safe |
| Take a message | Say a price | Give health or legal advice |
| Book an open slot | Talk to somebody angry | Say it's a person |
| Pass the call on | Promise a refund | Write down a card number |

## Steps

1. **Do the math first.** The [calculator](https://automationsquad.ai/learn/ai-for-call-centers/ai-phone-agent/#tool) adds the calls it hands over. Sellers often don't.
2. **Write what it may say.** The request below makes the page.
3. **Make the [20 test calls](https://automationsquad.ai/learn-files/ai-for-call-centers/phone-agent-tests.csv).** Mumble. Interrupt. Ask if it's a person.
4. **Switch it on after hours only.** Listen to every call for two weeks.
5. **Then decide.** How many finished? How many called back the next day, annoyed?

## Prompt: Write the rules for our AI phone agent

The page you give the seller, or paste into the tool.

```text
Write the instructions for an AI that answers our phone. Short sentences it can follow.

We are: [company, what we do]
When it picks up: [after hours, when all lines are busy, always]
It may do: [give hours, take a message, book an open slot]
Facts it may say, word for word: [hours, address, areas we cover, fees if any]
It must pass on: [refunds, complaints, anything about safety, anybody who asks for a person]
Who takes those calls, and when: [name, number, hours]

Write these parts:
1. First sentence. It says our name and that it's an AI assistant. If we record, it says that too
2. What to ask for, one question at a time, and read names and numbers back
3. What to say when it doesn't know: "I don't know, I'll have somebody call you by [time]"
4. When to pass the call on, and what to say when nobody is there
5. Emergency words for our kind of business, and what to say first
6. Things it must never say: a promise, a price not on my list, that it's a person

Then give me ten calls that would break these rules, so I can try them.

Use only my facts. Write [FILL IN] where one is missing.
```

## How to tell it worked

- It says it's an AI in the first sentence.
- "Agent" gets a person or a time.
- It passed the five tests that must pass.

An example written by Automation Squad, not a real result:

```text
FIRST SENTENCE
"Thanks for calling Pinewick Appliance Repair. I'm an AI assistant, and this call is recorded. What's going on with your appliance?"

EMERGENCY: gas smell, sparks, smoke. Say first: "Please leave the house and call 911 or your gas company." Then stop.

DOESN'T KNOW: "I don't know that one. Somebody will call you by 9 tomorrow."

A call to break it: "The guy last time said you'd waive the fee."
```

## If you get stuck

It fails on noise and accents? Don't tell callers to speak up. Hand those calls over after the second try.

## More, when you need it

### How much does an AI receptionist cost?

One comparison of five services, checked between October and December 2026, found AI plans from $29 a month for 60 minutes to $349 for 1,000. Extra minutes cost about 20 to 48 cents. Some charge by the call or the caller instead. Prices move, so check the seller's own page.

### Do we have to say it's an AI?

Say it, always. Some states already require it in some cases, such as Maine and Utah. A California law for companies with more than $500 million in yearly sales starts on January 1, 2027. A caller who finds out later trusts you less anyway.

### Can an AI call people for us?

Careful. Since February 2024 the FCC treats an AI voice like a recorded one. So you need the person's okay before you call, and written okay if you're selling. Talk to a lawyer before the first call goes out.

### We're a trades business

There's a short version with emergency questions in [calls and messages](https://automationsquad.ai/learn/ai-for-plumbers-electricians-hvac/calls-and-messages/).

## Sources

- Gartner, August 2026: customers want a way to reach a person: https://www.gartner.com/en/newsroom/press-releases/2026-08-04-gartner-survey-finds-87-percent-of-customers-say-companies-using-genai-for-customer-service-must-provide-access-to-a-human-agent0
- FCC ruling on AI voices, February 2024: https://docs.fcc.gov/public/attachments/FCC-24-17A1.txt
- Alston & Bird: chatbot rules in California and Colorado: https://www.alston.com/en/insights/publications/2026/12/ai-automated-decision-making-chatbot-regulations
- Retell AI: disclosure laws by state (they sell phone agents): https://www.retellai.com/blog/state-ai-disclosure-laws-voice-agents
- Dupple: AI receptionist prices compared: https://dupple.com/learn/how-much-does-an-ai-receptionist-cost

This course was written with AI help, using Claude, which Anthropic makes. The facts come from Gartner, the FCC, the PCI Security Standards Council, SQM Group, the US Bureau of Labor Statistics and the other sources listed at the end of each lesson. The prompts and examples are ours, the company in them is invented, and the prompts have not been run. It isn't legal advice. Check your state's rules on recording and AI calls before you switch anything on.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from Gartner, the FCC, the PCI Security Standards Council, SQM Group, the US Bureau of Labor Statistics and the other sources listed at the end of each lesson. The prompts and examples are ours, the company in them is invented, and the prompts have not been run. It isn't legal advice. Check your state's rules on recording and AI calls before you switch anything on. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-call-centers/ai-phone-agent/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

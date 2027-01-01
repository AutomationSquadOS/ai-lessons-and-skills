# What to keep out

**Lesson page:** [automationsquad.ai/learn/ai-for-call-centers/keep-out-of-ai/](https://automationsquad.ai/learn/ai-for-call-centers/keep-out-of-ai/)  
**Course:** [AI for call centers](../README.md), lesson 2

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to keep card numbers and callers' secrets out of AI.

**Have ready:** nothing. This takes five minutes.

## A recording is a person

A call has a name, a voice, an address and sometimes a card number in it. So it doesn't go into a chatbot somebody uses at home. And one thing should never be saved anywhere: the three or four digits on a card. The card companies' own rules say a recording can't keep that code once the payment goes through.

- **Keep out:** recordings, full transcripts, names, phone numbers, account numbers, anything about health.
- **Never save:** the security code from a card. Pause the recording, or let people type it on their keypad.
- **Fine:** reasons for calling, counts, your script, made-up calls.

## Steps

1. **Try the picker.** It's [on this page](https://automationsquad.ai/learn/ai-for-call-centers/keep-out-of-ai/#tool).
2. **Ask your phone company two questions.** Does the AI part learn from our calls? How do we delete a call?
3. **Say you're recording, first.** Before the caller says anything that matters.
4. **Send the request below.** One page for the wall by the phones.

## Prompt: One rule for the phones

For everybody who picks up.

```text
Write a one-page rule for people who answer our phones, about AI and recordings. Plain words, big type, no legal language.

What we do: [one sentence]
Do we record calls: [yes, no, some]
Do we take card payments by phone: [yes or no, and how]
AI tools we're allowed to use: [list, or "none yet"]
Who to ask: [name or job]

Five short parts:
1. NEVER paste or upload
2. FINE to use AI for
3. CARDS: what to do when somebody reads out a number
4. RECORDING: the exact sentence we say, and what to do if the caller says no
5. SLIPPED? Tell [who] today. No blame

End with three questions for our lawyer and two for our phone company.

Don't quote laws or tell me what my state allows. If something is missing, write [FILL IN].
```

## How to tell it worked

- It fits on one page.
- It says what to do when somebody reads out a card.
- Someone new could follow it on day one.

An example written by Automation Squad, not a real result:

```text
PHONES AT PINEWICK

NEVER: a recording, a caller's name, an address, a card number.

FINE: "Make this answer shorter." Practice calls. Counting reasons.

CARDS: Stop the caller. Pause the recording. Use the keypad line.

RECORDING: "This call is recorded." They say no? Turn it off and carry on.

SLIPPED? Tell the shift lead today. No blame.

For the phone company: does your AI learn from our calls?
```

## If you get stuck

Somebody already pasted a call? Delete the chat, write down what was in it, and tell whoever looks after privacy the same day.

## More, when you need it

### Do we have to tell people we record?

In some states, everybody on the call has to agree. California, Florida, Pennsylvania and Washington are on that list, and your caller's state can count, not just yours. So most companies tell everybody, every time. Ask a lawyer which rule fits you.

### What if a caller reads out a card anyway?

Stop them kindly. Pause or cut that part of the recording. Don't type it into the notes.

### Is an AI that writes call notes okay?

It can be, when it's part of your phone system and your company has a contract for it. Treat its notes like a recording: same rules, same delete date.

## Sources

- PCI Security Standards Council: card codes in recordings: https://www.pcisecuritystandards.org/faqs/1210/
- Recording laws by state, with sources (Wikipedia): https://en.wikipedia.org/wiki/Telephone_call_recording_laws

This course was written with AI help, using Claude, which Anthropic makes. The facts come from Gartner, the FCC, the PCI Security Standards Council, SQM Group, the US Bureau of Labor Statistics and the other sources listed at the end of each lesson. The prompts and examples are ours, the company in them is invented, and the prompts have not been run. It isn't legal advice. Check your state's rules on recording and AI calls before you switch anything on.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from Gartner, the FCC, the PCI Security Standards Council, SQM Group, the US Bureau of Labor Statistics and the other sources listed at the end of each lesson. The prompts and examples are ours, the company in them is invented, and the prompts have not been run. It isn't legal advice. Check your state's rules on recording and AI calls before you switch anything on. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-call-centers/keep-out-of-ai/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

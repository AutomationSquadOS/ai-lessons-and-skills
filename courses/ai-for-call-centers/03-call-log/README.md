# Find out why people call

**Lesson page:** [automationsquad.ai/learn/ai-for-call-centers/call-log/](https://automationsquad.ai/learn/ai-for-call-centers/call-log/)  
**Course:** [AI for call centers](../README.md), lesson 3

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to know your five most common calls by Friday.

**Have ready:** one week, and everybody who picks up the phone.

## Ten reasons, one tick each

Most places think they know why people call. Then they count. Use ten short reasons, no more, because nobody scrolls a list of forty while somebody is talking. The [call log](https://automationsquad.ai/learn-files/ai-for-call-centers/call-log.csv) does the counting.

| Reason | It often means |
| --- | --- |
| Where is it | You didn't send an update |
| Change or cancel | They can't do it online |
| Price or quote | It isn't on the site |
| Bill or refund | The bill is hard to read |
| It's broken | Look for the same part twice |
| How do I | A [help article](https://automationsquad.ai/learn/ai-for-customer-service/help-articles/) is missing |
| Complaint | Read every one |
| Called before | The worst one. We didn't fix it |

## Steps

1. **Open the [call log](https://automationsquad.ai/learn-files/ai-for-call-centers/call-log.csv).** Change the ten reasons to yours.
2. **Log every call for a week.** Ten seconds each. Reason, minutes, solved or not.
3. **Look at the counts.** They fill in on the right.
4. **Send the request below.** For the "other" pile and the notes.
5. **Kill one reason.** Fix the thing that makes people call. That's cheaper than answering.

## Prompt: Sort our call notes into reasons

Take out names and numbers first.

```text
Here are short notes from our calls, with names and numbers taken out. Sort them so I can see why people call.

Our reasons: [paste your list, up to ten]

Rules:
- Give each note ONE reason from my list. If none fits, use "other"
- Number the notes and keep my order, so I can check you
- If a note could be two reasons, pick one and mark it with *
- Don't add, merge or skip notes

Then:
1. Count each reason. Show the note numbers next to the count
2. Look only at "other". Is there a new reason hiding there? Show the notes
3. Pick the three reasons we could stop from happening, and what we'd change: a page, a text message, a form, a bill
4. Quote one line for each, word for word

End with how many notes you got and how many you sorted. If those don't match, say so.

Notes:
[paste up to 100]
```

## How to tell it worked

- The number sorted matches the number you pasted.
- You checked five notes yourself.
- One fix has a name next to it.

An example written by Automation Squad, not a real result:

```text
Got 62 notes, sorted 62.

Where is it: 21 (1, 4, 5, 9 ...)
How do I: 12
Change or cancel: 11
Called before: 8
Other: 10

Hiding in "other": five people asked if you fix fridges you didn't sell (7, 18, 30, 41, 55).

Stop it from happening: text a two-hour window the night before. Note 9: "just want to know if I can go to work".
```

## If you get stuck

Nobody fills it in? Cut it to reason and minutes. Two boxes beat six empty ones.

## More, when you need it

### Our phone system already has codes

Good. Check how many calls say "other" or the first thing on the list. If it's a lot, the list is too long.

### Can AI listen and pick the reason?

Many phone systems do that now. Keep your own log for one week next to it, and see if they agree.

### Who should see it?

Whoever can fix the cause: the website, billing, the warehouse. Send them the count and three quotes.

## Sources

This course was written with AI help, using Claude, which Anthropic makes. The facts come from Gartner, the FCC, the PCI Security Standards Council, SQM Group, the US Bureau of Labor Statistics and the other sources listed at the end of each lesson. The prompts and examples are ours, the company in them is invented, and the prompts have not been run. It isn't legal advice. Check your state's rules on recording and AI calls before you switch anything on.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from Gartner, the FCC, the PCI Security Standards Council, SQM Group, the US Bureau of Labor Statistics and the other sources listed at the end of each lesson. The prompts and examples are ours, the company in them is invented, and the prompts have not been run. It isn't legal advice. Check your state's rules on recording and AI calls before you switch anything on. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-call-centers/call-log/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

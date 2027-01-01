# Answer a records request

**Lesson page:** [automationsquad.ai/learn/ai-for-government/records-request/](https://automationsquad.ai/learn/ai-for-government/records-request/)  
**Course:** [AI for government](../README.md), lesson 8

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to send a clear answer on time, and black things out so they stay out.

**Have ready:** one request, and your state's deadline for answering it.

## A black box isn't a redaction

In 2019, lawyers in a famous case put black boxes over text in a PDF. Reporters copied it, pasted it, and read all of it. It happened again with a federal release in December 2025. AI can help you write the letters and think of search words. The blacking out is yours, and there's a right way to do it.

- **Use a real redaction tool,** and press Apply, not only Mark.
- **Then try to break it:** copy the black part, paste it somewhere, and search for the name.
- **Say why** each thing was taken out, with the law your attorney gives you.

## Steps

1. **Write it in the [request log](https://automationsquad.ai/learn-files/ai-for-government/records-request-log.csv).** The day it came, the exact words, the day it's due.
2. **Answer today.** "We got it, and here's when you'll hear from us." People calm down when they hear that.
3. **Send the request below.** With the requester's name taken off.
4. **Search, and write down where you looked.** Email, shared drive, paper, phones, and AI chats if they count.
5. **Have a second person check the black parts.** On the file you're about to send, not on your copy.

## Prompt: Help me answer a records request

Don't paste the records. Only the request, with the name off.

```text
I work in a small government office in [state]. We got this public records request. I took the name off.

[paste]

1. Say in plain words what they want. Split it into numbered parts
2. Mark anything I could read two ways, and write one polite question for each
3. List search words for each part: other names for the same thing, short forms, likely misspellings, and the years
4. List places in a small office people forget to look
5. Write two short letters:
   a) Today's: we got it, here's what we understood, [date] is when you'll hear from us, call [role] with questions
   b) The final one, with blanks: what's attached, what we didn't find, what was taken out and [ATTORNEY: law and reason], and [ATTORNEY: how to appeal]

Plain and friendly. Under 150 words each. Don't ask why they want it. Don't name a law, a deadline or a fee. Don't tell me what we can keep back. Put those in a list for our attorney or clerk.
```

## How to tell it worked

- They heard from you right away.
- You wrote down where you looked.
- You tried to copy the black parts, and got nothing.

An example written by Automation Squad, not a real result:

```text
They want:
1. Emails about the Elm Street trees, March to June
2. What you paid the tree company

Could mean two things: "emails about the trees". Only staff, or council members too?

Search: Elm St, Elm Street, maple, tree removal, stump, arborist, the company's name

People forget: texts, the public works phone, the paper file in the truck.

"Hello,

We got your request today. We understand that you want emails about the Elm Street trees from March to June, and what the town paid for the work.

One question: should we include council members' emails?

You'll hear from us by [date]."
```

## If you get stuck

Is the request enormous? Explain how your files are kept and ask what they need first. Send it in batches as it's ready.

## More, when you need it

### Can AI do the redacting?

Some offices buy tools that suggest what to black out, and US federal agencies are trying them. A suggestion isn't a decision. A person looks at every page, both for what it missed and for what it hid that shouldn't be.

### What doesn't work?

White text. A black box drawn on top. Black marker on a page you then scan, if you can still see through it. Simply deleting it in Word may leave the old version in the file. A US court's guide lists all of those.

### What works without special software?

Print it, cut the words out or cover them with something no light gets through, and scan it. Slow, and very hard to undo. Check your state's rules on how it must look.

### I want to ask for records

Name the record, the dates and the office. Say how you'd like to get it and what you're willing to pay before they call you. Short and exact gets faster answers than long and angry.

```text
Help me write a public records request to [office] in [state]. What I want to know: [ ]. Years: [ ].
Ask me up to four questions to make it smaller and clearer. Then write it in under 150 words: the records, the dates, how I'd like to get them, and that I want to hear about fees over $[ ] first. Don't cite a law. Write [CHECK: name of my state's law].
```

## Sources

- Ohio Attorney General: tips for responding to requests: https://www.ohioattorneygeneral.gov/Files/Publications-Files/Publications-for-Legal/Sunshine-Laws-Publications/Tips-for-Responding-to-Requests
- US District Court, Eastern California: how to redact: https://www.caed.uscourts.gov/caednew/index.cfm/cmecf-e-filing/redaction-requirements/how-to-redact
- State of Surveillance: redactions that failed: https://stateofsurveillance.org/articles/technical/document-redaction-methods-failures-2025/

This course was written with AI help, using Claude, which Anthropic makes. The facts come from US federal rules, state agencies, the University of North Carolina's School of Government, Harvard's procurement guides, national surveys and the other sources listed at the end of each lesson. The prompts and examples are ours, the towns and numbers in them are invented, and the prompts have not been run. It isn't legal, tax or procurement advice. Your state's law comes first, and your attorney knows it.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from US federal rules, state agencies, the University of North Carolina's School of Government, Harvard's procurement guides, national surveys and the other sources listed at the end of each lesson. The prompts and examples are ours, the towns and numbers in them are invented, and the prompts have not been run. It isn't legal, tax or procurement advice. Your state's law comes first, and your attorney knows it. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-government/records-request/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

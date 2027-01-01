# Guest secrets stay at the desk

**Lesson page:** [automationsquad.ai/learn/ai-for-hotels/keep-out-of-ai/](https://automationsquad.ai/learn/ai-for-hotels/keep-out-of-ai/)  
**Course:** [AI for hotels](../README.md), lesson 2

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to know which guest details never go into a chatbot.

**Have ready:** one message or list you nearly pasted.

## You know where people sleep

A name and a room number together can put somebody in danger. So can "she checks out on Friday". Treat a guest list like a set of keys. A free chatbot never needs it to help you write.

- **Never:** passports and IDs, card numbers, who is in which room, camera footage, door codes.
- **Take names out first:** complaints, emails, review replies, special requests.
- **Fine:** your own rules, public pages, room counts, made-up guests.
- **A caller asks if somebody is staying with you?** Don't say yes or no. That goes for an AI phone agent too.

## Steps

1. **Try the picker.** It's [on this page](https://automationsquad.ai/learn/ai-for-hotels/keep-out-of-ai/#tool).
2. **Swap names for "the guest".** And "room 12" for "a room upstairs".
3. **Send the request below.** It writes one page of rules for your staff.
4. **Read it out at the next shift change.** Ask what's missing. They'll know.
5. **Put it by the desk screen.** Where the copying and pasting happens.

## Prompt: Write our AI rules for staff

One page. Plain enough for somebody's first day.

```text
Write a one-page rule sheet for hotel staff about using AI. Simple words. Some staff read English as a second language.

Our place: [type, number of rooms]
AI tools we allow, and who pays for them: [list, or "none yet"]
What staff may use them for: [for example: drafting messages, translating, tidying a shift note]
Who to ask when unsure: [job, not name]

These rules must be in it, word for word:
- Never paste a passport, an ID, a card number, a door code or a guest list.
- Never write a guest's name and room together.
- Never tell a caller whether somebody is staying here.
- A person reads every message before it goes to a guest.
- If you pasted something by mistake, tell the manager today. You won't be in trouble for telling.

Add:
1. Three things that are fine, with examples from a front desk
2. One example of a message before and after taking the private parts out. Invent the guest
3. A line at the bottom for a date and a signature

No threats, no legal words. Then list anything a lawyer in my state should check.
```

## How to tell it worked

- It fits on one page.
- A new night clerk could follow it alone.
- It says what to do after a mistake.

An example written by Automation Squad, not a real result:

```text
BEFORE: "Maria Lopez in 214 says her ex might call. She leaves Friday."

AFTER: "A guest asked for extra privacy. Write a kind two-line note that says we don't confirm who is staying with us."

FINE TO USE AI FOR
- "Say this in Spanish: breakfast starts at 7."
- Tidying the shift note, with no names
- A sign for the pool

FOR A LAWYER: how long you must keep guest records in your state.
```

## If you get stuck

Need to work with a real list, like arrivals? Do it in your booking system. It was made for that.

## More, when you need it

### The police want to see our guest list

Be polite, and call your lawyer or the owner. In 2015 the US Supreme Court struck down a Los Angeles rule that made hotels show their guest records to any officer on demand. It said a hotel must first get a chance to have somebody neutral look at it. Real emergencies are different. Write down who to call, so the night clerk isn't alone with it.

### Can we use AI on camera footage?

Not in a chatbot. Cameras that recognize faces have their own laws in some states. Ask a lawyer before you switch that on.

### What about translating for a guest?

Good use. Say it out loud or type it without their name. Don't photograph their passport to "translate" it. More in [the privacy lesson for small firms](https://automationsquad.ai/learn/ai-for-small-business/keep-data-safe/).

## Sources

- SCOTUSblog: City of Los Angeles v. Patel: https://www.scotusblog.com/case-files/cases/city-of-los-angeles-v-patel/

This course was written with AI help, using Claude, which Anthropic makes. The facts come from CoStar, Google, Airbnb, the FTC, ADA.gov, the EPA, Mews, Alchemer and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, Larkstone Inn is invented, and the prompts have not been run. It isn't legal advice. Rules for hotels and short stays change from town to town, so check yours.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from CoStar, Google, Airbnb, the FTC, ADA.gov, the EPA, Mews, Alchemer and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, Larkstone Inn is invented, and the prompts have not been run. It isn't legal advice. Rules for hotels and short stays change from town to town, so check yours. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-hotels/keep-out-of-ai/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

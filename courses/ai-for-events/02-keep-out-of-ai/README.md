# The guest list stays with you

**Lesson page:** [automationsquad.ai/learn/ai-for-events/keep-out-of-ai/](https://automationsquad.ai/learn/ai-for-events/keep-out-of-ai/)  
**Course:** [AI for events and venues](../README.md), lesson 2

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to use AI on an event without handing over your guests.

**Have ready:** the last list somebody emailed you.

## Your list says who, where and when

A guest list tells a stranger which houses are empty on Saturday night. Allergies are health facts. And your client trusted you with both. Chatbots also lose people: ask one to sort 200 names and it can drop three without telling you.

- **Never:** names with addresses or phone numbers, allergies next to a name, where a VIP arrives and when, card numbers.
- **Use counts instead:** "140 guests, 9 vegetarian, 2 wheelchairs."
- **Use letters:** Guest A, Vendor B.
- **Fine:** your own templates, public venue pages, a made-up event.

## Steps

1. **Try the picker.** It's [on this page](https://automationsquad.ai/learn/ai-for-events/keep-out-of-ai/#tool).
2. **Keep one list, in one place.** The [guest list](https://automationsquad.ai/learn-files/ai-for-events/guest-list.csv) sheet counts for you.
3. **Send the request below when you need a helper.** It works from counts.
4. **Delete the list after the event.** Keep what you must for your taxes. Ask the client about the rest.

## Prompt: Work from my counts, not my guests

Numbers only. If you typed a name, take it out.

```text
Help me plan for my guests without seeing who they are. I'll give you counts.

Event: [type], [hours]
Guests: [number]. Children under 12: [number]. Over 70: [number]
Food needs, counts only: [vegetarian 9, gluten-free 4, nut allergy 2]
Other needs, counts only: [wheelchairs 2, interpreter 1, needs a quiet space 1]
Coming from far away: [number]

1. Tell me what these counts change: room, tables, food, timing, staff. One line each
2. List the questions I should ask the kitchen about the allergies. The answers must come from the kitchen in writing, not from you
3. Write a short, kind question for the invitation that asks what people need, without asking why
4. Write the line staff should say when a guest asks "is this safe for me?" It must send them to the chef

If anything I pasted looks like a person's name, an address or a phone number, stop and tell me before you do anything else.
```

## How to tell it worked

- There isn't a single name in the chat.
- The kitchen answered about allergies in writing.
- Guests are asked what they need, not why.

An example written by Automation Squad, not a real result:

```text
WHAT THE COUNTS CHANGE
Tables: take one chair out at two tables, near the door, for the wheelchairs.

Food: 2 nut allergies. Ask about the dessert table too.

FOR THE INVITATION
"Is there anything that would make the evening easier for you? Food, seating, getting around. Tell us by May 1."

STAFF SAY
"Let me get the chef for you." Never "I think so."
```

## If you get stuck

Need to sort real names? Do it in a spreadsheet, or in the [seating chart maker](https://automationsquad.ai/learn/ai-for-events/seating-chart/). It runs in your browser and sends nothing.

## More, when you need it

### What must I do for guests with disabilities?

Plan it from the start. The ADA National Network's guide says to put one person in charge of access, keep paths at least 36 inches wide with no stairs, spread wheelchair spaces around the room, and tell people how to ask for help and by when. Private parties at home have other rules.

### Can I put photos of guests into AI?

Ask first, and never photos of other people's children. Tell guests on the invitation if there's a photographer.

### Who's allowed to see the allergy list?

The kitchen and the person running the room. Use a seat number on the paper, not a name. More in [allergens and private info](https://automationsquad.ai/learn/ai-for-restaurants/allergens-and-private-info/).

## Sources

- ADA National Network: accessible events: https://adata.org/guide/planning-guide-making-temporary-events-accessible-people-disabilities

This course was written with AI help, using Claude, which Anthropic makes. The facts come from The Knot, Cvent, Amadeus, PCMA, the ADA National Network, the NIAAA, Ohio's attorney general and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, Copperline Events is invented, and the prompts have not been run. It isn't legal, insurance or medical advice.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from The Knot, Cvent, Amadeus, PCMA, the ADA National Network, the NIAAA, Ohio's attorney general and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, Copperline Events is invented, and the prompts have not been run. It isn't legal, insurance or medical advice. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-events/keep-out-of-ai/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

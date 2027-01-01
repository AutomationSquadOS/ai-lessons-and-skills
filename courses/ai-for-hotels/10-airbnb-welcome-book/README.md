# A welcome book for your rental

**Lesson page:** [automationsquad.ai/learn/ai-for-hotels/airbnb-welcome-book/](https://automationsquad.ai/learn/ai-for-hotels/airbnb-welcome-book/)  
**Course:** [AI for hotels](../README.md), lesson 10

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to give guests one short book that answers the 9 pm text.

**Have ready:** ten minutes in the house, with your phone.

## Write it for a tired person in the dark

Nobody reads a 30-page house manual. They look for one thing, fast: the Wi-Fi, the heat, the trash. So put the answers in the order people need them. Page one is for the first ten minutes.

| Page | What's on it |
| --- | --- |
| 1. You're here | Wi-Fi, heat, lights, who to call |
| 2. If something's wrong | 911, the address, water shutoff, fire extinguisher, breaker box |
| 3. How things work | Shower, stove, TV, laundry |
| 4. House rules | Five at most, each with a reason |
| 5. Our favorites | Three places you really go |
| 6. Before you go | Three small jobs, no more |

## Steps

1. **Walk through the house and talk.** Record it, or use voice typing. Say what each switch does.
2. **Send the request below.** With your notes.
3. **Move it into the [welcome book](https://automationsquad.ai/learn-files/ai-for-hotels/welcome-book.md).** Add a photo of anything hard to explain.
4. **Have a friend find the Wi-Fi and the fuse box.** Time them. Don't help.
5. **Print page 1 and 2.** The internet may be down when they need it.

## Prompt: Turn my walk-through into a welcome book

Leave out the door code and the exact address.

```text
Write a short welcome book for my rental home from my walk-through notes.

My notes, as I said them:
[paste]
Who comes here: [families, couples, dogs, workers]
What guests text me about: [list]

Pages, in this order:
1. You're here: Wi-Fi, heat, lights, who to call
2. If something's wrong: 911, [ADDRESS], water, fire, power
3. How things work, one line each
4. House rules. Five at most. Give the reason for each
5. Our favorites: only places in my notes
6. Before you go: three small jobs at most

Rules: short lines, big headings, no jokes on page 2. Write [DOOR CODE] and [ADDRESS] where they go, and I'll add them by hand. Only things from my notes. If I skipped something a guest needs, ask me. Don't invent a restaurant, a distance or an opening time.

At the end, list what I should photograph, and what to check before every guest.
```

## How to tell it worked

- A friend found the Wi-Fi in ten seconds.
- Page 2 works without the internet.
- You send fewer texts at night.

An example written by Automation Squad, not a real result:

```text
1. YOU'RE HERE
Wi-Fi: LARK-GUEST. Password on the fridge.
Heat: the white dial by the stairs. 68 is cozy.
Call or text: 555-0142, until 10 pm. After that, only if something is broken.

4. HOUSE RULES
No shoes upstairs. The floor is 90 years old and scratches.

PHOTOGRAPH: the shower handle. Nobody gets it.

YOU DIDN'T SAY: where does the trash go, and on which day?
```

## If you get stuck

Too long? Cut page 3. Put a small label on the thing itself.

## More, when you need it

### What does Airbnb take now?

During 2026 Airbnb moved most hosts to one fee, paid by the host. PriceLabs puts it at 15.5% of the night price plus the cleaning fee. Look at your own payout page, then try your number in the [rate calculator](https://automationsquad.ai/learn/ai-for-hotels/room-rates/).

### How many chores can I ask for?

Keep it to three that take five minutes. Dishes in the washer, trash out, lock the door. They paid a cleaning fee.

### Can AI make the book look nice?

Yes. Claude can build a [design in Canva](https://automationsquad.ai/learn/claude/canva-designs/), or paste the text into a template there. Keep pages 1 and 2 plain and big.

### Am I allowed to rent it out?

Ask your town, your insurance and your HOA or landlord. Many places want a permit number in the listing. Don't take a chatbot's word for it.

## Sources

- Airbnb: ground rules for hosts: https://www.airbnb.com/help/article/2895
- PriceLabs: Airbnb's fee in 2026: https://hello.pricelabs.co/blog/airbnb-service-fee/

This course was written with AI help, using Claude, which Anthropic makes. The facts come from CoStar, Google, Airbnb, the FTC, ADA.gov, the EPA, Mews, Alchemer and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, Larkstone Inn is invented, and the prompts have not been run. It isn't legal advice. Rules for hotels and short stays change from town to town, so check yours.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from CoStar, Google, Airbnb, the FTC, ADA.gov, the EPA, Mews, Alchemer and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, Larkstone Inn is invented, and the prompts have not been run. It isn't legal advice. Rules for hotels and short stays change from town to town, so check yours. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-hotels/airbnb-welcome-book/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

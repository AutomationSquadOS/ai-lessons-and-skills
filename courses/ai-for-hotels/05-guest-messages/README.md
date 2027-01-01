# Welcome letters and guest messages

**Lesson page:** [automationsquad.ai/learn/ai-for-hotels/guest-messages/](https://automationsquad.ai/learn/ai-for-hotels/guest-messages/)  
**Course:** [AI for hotels](../README.md), lesson 5

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to send five messages that stop most questions.

**Have ready:** the three questions guests ask most.

## Five messages. One job each.

Guests don't read long messages in a parking lot. So send the thing they need, just before they need it. AI writes them well if you give it the facts. If you don't, it makes up a pool.

| When | The one job |
| --- | --- |
| Right after booking | Yes, you have a room. Here's how to change it |
| The day before | How to get here, park and get in late |
| In the room | The welcome letter: Wi-Fi, breakfast, who to call |
| First evening | Is everything all right? Fix it now, not in a review |
| After they leave | Thanks, and one honest ask for a review |

## Steps

1. **Fill in the [hotel facts](https://automationsquad.ai/learn-files/ai-for-hotels/hotel-facts.md) page.** Once. Everything else copies from it.
2. **Send the request below.** With the facts pasted in.
3. **Check every time, price and phone number.** Call the number. Really.
4. **Print the [welcome letter](https://automationsquad.ai/learn-files/ai-for-hotels/welcome-letter.md).** Big type. One page.
5. **Set the other four in your booking system.** Put a date on them. Read them again in three months.

## Prompt: Write our five guest messages

No guest names. Your system adds those.

```text
Write five short messages for guests of my hotel. Warm, plain, no fancy words. Use only the facts below.

Our facts:
[paste the hotel facts page]
How we sound: [for example: friendly, a bit dry, never "Dear valued guest"]
What guests ask most: [three questions]

Write:
1. Right after booking. Under 80 words
2. The day before. Parking, late arrival and the front door come first. Under 90 words
3. Welcome letter for the room. Under 150 words, easy to read from a chair
4. First evening text. Under 30 words, and it asks one question
5. After they leave. Under 60 words, with an honest ask for a review. No reward, and don't ask only for good ones

Rules: don't add anything that isn't in my facts. If something is missing, write [MISSING: ...]. No door codes in any message. Use a 12-hour clock.

At the end, make a list of every fact you used that could go out of date, so I can check it every few months.
```

## How to tell it worked

- Each message does one thing.
- Nothing in it is invented.
- Somebody called the phone number.

An example written by Automation Squad, not a real result:

```text
THE DAY BEFORE
See you tomorrow at Larkstone Inn. Park behind the building, it's free. The front door locks at 10 pm. Coming later? Call 555-0142 and we'll let you in. Check-in starts at 3 pm.

FIRST EVENING
Hi, it's the front desk. Is the room warm enough?

[MISSING: is there an elevator?]

CAN GO OUT OF DATE
- Door locks at 10 pm
- Breakfast 7 to 10
- Free parking
```

## If you get stuck

It sounds like a big chain? Paste a message you wrote yourself and say "sound like this".

## More, when you need it

### Can I offer something for a review?

Don't pay for good ones. US rules ban giving a reward that depends on what the review says. Booking sites have their own rules, often stricter. Just ask everybody, the same way.

### Should it be in other languages?

Yes, if many guests need it. AI does a good first draft. Have somebody who speaks the language read the fire and safety lines.

### Can AI answer guests by itself?

For parking and breakfast times, maybe. Not for refunds, safety or an unhappy guest. Read [what AI may promise](https://automationsquad.ai/learn/ai-for-customer-service/what-ai-may-promise/) before you let it.

## Sources

- FTC: rules on fake and paid-for reviews: https://www.ftc.gov/business-guidance/resources/consumer-reviews-testimonials-rule-questions-answers

This course was written with AI help, using Claude, which Anthropic makes. The facts come from CoStar, Google, Airbnb, the FTC, ADA.gov, the EPA, Mews, Alchemer and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, Larkstone Inn is invented, and the prompts have not been run. It isn't legal advice. Rules for hotels and short stays change from town to town, so check yours.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from CoStar, Google, Airbnb, the FTC, ADA.gov, the EPA, Mews, Alchemer and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, Larkstone Inn is invented, and the prompts have not been run. It isn't legal advice. Rules for hotels and short stays change from town to town, so check yours. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-hotels/guest-messages/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

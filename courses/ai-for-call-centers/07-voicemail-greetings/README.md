# Greetings and phone menus

**Lesson page:** [automationsquad.ai/learn/ai-for-call-centers/voicemail-greetings/](https://automationsquad.ai/learn/ai-for-call-centers/voicemail-greetings/)  
**Course:** [AI for call centers](../README.md), lesson 7

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to record a greeting people don't hang up on.

**Have ready:** your hours, and when you really call back.

## Who you are, when you'll call, what to do if it can't wait

That's the whole greeting. Shopify's guide says 10 to 15 seconds, which is about 30 to 40 words. Copy one of these:

| When | Say this |
| --- | --- |
| Your own | "Hi, it's Dana at Pinewick. Leave your name, number and what's wrong, and I'll call you back today before 5." |
| Lines are busy | "Thanks for calling Pinewick. We're with another customer. Leave your number and we'll call you within the hour." |
| After hours | "Pinewick is closed. We're back at 8. Leave your number and we'll call you first thing. If you smell gas, leave the house and call 911." |
| Holiday | "We're closed for Memorial Day and back Tuesday at 8. Leave a message and we'll call you Tuesday morning." |
| Vacation | "Hi, it's Dana. I'm away until the 14th. Call Lee at [number], or leave a message and I'll call you on the 14th." |

## Steps

1. **Call your own number.** From another phone. Most people never have.
2. **Pick one above, or send the request below.** All versions are in [one page](https://automationsquad.ai/learn-files/ai-for-call-centers/phone-greetings.md).
3. **Cut the menu to three choices.** Plus zero for a person, any time.
4. **Record it standing up.** Quiet room. Smile. Really.
5. **Set a reminder to change it.** An old holiday greeting says nobody's home.

## Prompt: Write our phone greetings and a short menu

You get words to read out loud.

```text
Write phone greetings for [company, what we do]. They'll be read out loud, so use short words and short sentences.

Hours: [days and hours]
We really call back within: [time]
If it can't wait: [number, website or what to do]
Top three reasons people call: [1, 2, 3]
How we sound: [friendly, calm, a little funny]

Write:
1. Voicemail for one person, 30 words or fewer
2. All lines busy, 30 words or fewer
3. After hours, 40 words or fewer
4. Holiday, with [DATE] blanks
5. A phone menu with three choices and zero for a person. Say the reason first, then the number. Most common first
6. One line for while they wait

Don't say "your call is important to us", "please listen carefully" or "unusually high call volume". Don't say we'll call back sooner than I told you.

Put the word count after each one.
```

## How to tell it worked

- Under 15 seconds, timed out loud.
- It says when you'll call back, and you do.
- Zero gets a person.

An example written by Automation Squad, not a real result:

```text
AFTER HOURS (35 words)
"You've reached Pinewick Appliance Repair. We're closed, and back at 8 in the morning. Leave your name, number and what's broken, and we'll call you before 9. Smell gas? Leave the house and call 911."

MENU
"For a repair you've booked, press 1. To book one, press 2. For a bill, press 3. To talk to somebody, press 0, any time."
```

## If you get stuck

Hate your voice? Everybody does. Ask the person callers already like.

## More, when you need it

### How many menu choices are okay?

Three is a good limit. In a Clutch survey of 501 callers from 2019, the top complaint was listening to choices that didn't fit, and 70% had pressed zero to get out.

### Can an AI voice read it?

Yes, and it's easy to change later. Listen to names and street names before you use it. Don't copy a real person's voice without asking them.

### Should I add music or a sales message?

Not before the hours and the call-back time. People hang up.

## Sources

- Shopify: business voicemail greetings: https://www.shopify.com/blog/business-voicemail-greeting
- Clutch: how callers feel about phone menus: https://clutch.co/report/how-businesses-should-set-their-ivr-menu

This course was written with AI help, using Claude, which Anthropic makes. The facts come from Gartner, the FCC, the PCI Security Standards Council, SQM Group, the US Bureau of Labor Statistics and the other sources listed at the end of each lesson. The prompts and examples are ours, the company in them is invented, and the prompts have not been run. It isn't legal advice. Check your state's rules on recording and AI calls before you switch anything on.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from Gartner, the FCC, the PCI Security Standards Council, SQM Group, the US Bureau of Labor Statistics and the other sources listed at the end of each lesson. The prompts and examples are ours, the company in them is invented, and the prompts have not been run. It isn't legal advice. Check your state's rules on recording and AI calls before you switch anything on. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-call-centers/voicemail-greetings/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

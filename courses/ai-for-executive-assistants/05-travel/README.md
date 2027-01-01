# Travel plans that hold up

**Lesson page:** [automationsquad.ai/learn/ai-for-executive-assistants/travel/](https://automationsquad.ai/learn/ai-for-executive-assistants/travel/)  
**Course:** [AI for executive assistants](../README.md), lesson 5

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to use AI for ideas and packing lists, and check every fact that could strand someone.

**Have ready:** a trip with dates and cities. No names.

## Ideas from AI. Facts from the source.

In 2025 a traveler was stopped from boarding a flight to Chile after ChatGPT said he didn't need a visa. News reports have also found AI sending people to a canyon and a restaurant that don't exist. So let AI plan the shape of a trip, and check anything that can stop it.

| Check this | Where |
| --- | --- |
| Visa and entry rules | The country's official site, or its embassy |
| Flight times and terminal | The airline's own site, the day before |
| Hotel exists and has a room | The hotel's site, or a call |
| Travel time between meetings | A maps app, set to that hour and day |
| Restaurant is open | A phone call |

## Steps

1. **Send the request below.** Cities and times only.
2. **Check the red items.** It marks what needs an official source.
3. **Book in your own system.** Names and passports go there, never in the chat.
4. **Build the trip sheet.** One page, in time order, with phone numbers.
5. **Plan the bad day.** What if the first flight is canceled? Write down the next two.

## Prompt: Plan the shape of a trip

No names, no hotel they always use, no passport country if it points to one person.

```text
Help me plan a business trip. I'll check every fact myself.

From: [city]. To: [cities]. Dates: [dates]
Fixed meetings: [day, time, area of the city]
Preferences: [aisle seat, no overnight flights, gym]

1. Suggest an order and rough timing for each day, with time to eat and get lost
2. Mark anything I must check on an official source as CHECK, and say which source
3. Point out any connection or transfer that looks tight
4. List what people forget on a trip like this
5. Write a plan B for a canceled first flight

Don't state visa rules, flight numbers, prices or opening hours. If you're not sure a place exists, leave it out.
```

## How to tell it worked

- Every CHECK item has a link or a call behind it.
- There's slack around the meetings that matter.
- Your executive has one page, not nine emails.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened a lot. The trip is invented. These are target times, not real flights. It slipped once: the plan lands in Seattle at 12:30 pm, but its own summary says to land before 11:30 am.

```text
Tuesday, Chicago to Denver
- 7:00 to 8:00 am: target nonstop departure
- 12:00 to 1:00 pm: lunch
- 2:00 to 2:40 pm: walk to the venue, with a buffer
- 3:00 pm: Denver meeting (fixed)

Wednesday, Denver to Seattle
- 7:00 to 8:30 am: travel to Denver airport
- 10:30 am: target nonstop departure
- 12:30 pm: target arrival
- 4:00 pm: Seattle meeting (fixed)

Thursday, Seattle to Chicago
- 9:00 am: Seattle meeting (fixed)
- 3:30 to 4:00 pm: target nonstop departure

CHECK: Denver RTD and Seattle Sound Transit for service on your dates.
```

## If you get stuck

It keeps naming flights? Say "no flight numbers" again and look them up on the airline's site.

## More, when you need it

### Can an AI agent book it for me?

Some can click through a booking site. A wrong date on a ticket costs real money, so stay at the wheel for payment and names. More on [browser agents](https://automationsquad.ai/learn/ai-agents/browser-agents/).

### Compare three hotels

Give it facts you copied from the hotels' own sites.

```text
Compare these three hotels for a business trip using only what I paste.
What matters most: [walk to the meeting, quiet, late check-in]
Table: how each does on those, what's missing from the info, one question to ask each hotel by phone.
Then say which you'd call first and why, in two lines.

[paste facts from each hotel's site]
```

## Sources

- WSB-TV and Stacker, October 2026: bad travel advice from AI: https://www.wsbtv.com/news/bad-travel-advice-ai/CKP6DSVK4Q7OZAGDBEDZMZ5VSM/

This course was written with AI help, using Claude, which Anthropic makes. The facts come from a professional association, a state law survey and news reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. Your company's policies win.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from a professional association, a state law survey and news reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. Your company's policies win. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-executive-assistants/travel/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

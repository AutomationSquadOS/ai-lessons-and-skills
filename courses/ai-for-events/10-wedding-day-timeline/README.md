# A wedding day timeline that isn't too tight

**Lesson page:** [automationsquad.ai/learn/ai-for-events/wedding-day-timeline/](https://automationsquad.ai/learn/ai-for-events/wedding-day-timeline/)  
**Course:** [AI for events and venues](../README.md), lesson 10

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to make a wedding timeline from the ceremony time.

**Have ready:** the ceremony time, and how many people need hair and makeup.

## The morning is where it goes wrong

Nobody runs late at the dancing. They run late at hair. Six people with two stylists at 45 minutes each is over two hours. Then it pushes the photos, and the photos push everything. [The timeline maker](https://automationsquad.ai/learn/ai-for-events/wedding-day-timeline/#tool) counts backward from the ceremony and leaves some air.

- **Hair and makeup:** people ÷ stylists, rounded up, times the minutes.
- **Travel:** the map's time, plus parking, plus a dress.
- **Family photos:** one person with a list, who knows the faces.
- **Food for the couple.** They always forget to eat.

## Steps

1. **Put your times in the maker.** It's [on this page](https://automationsquad.ai/learn/ai-for-events/wedding-day-timeline/#tool).
2. **Ask the photographer, the stylist and the venue.** Their times win over ours.
3. **Move it into the [wedding timeline](https://automationsquad.ai/learn-files/ai-for-events/wedding-timeline.md).** Add who and where.
4. **Send the request below.** To find the tight spots.
5. **Give it to somebody who isn't getting married.** With all the phone numbers. Then put your phone away.

## Prompt: Is my wedding day too tight?

Initials are enough. No addresses.

```text
Check my wedding day timeline like a calm planner who has seen everything go wrong. Don't add romantic words.

Date and rough place: [month, town]
Ceremony: [time]. Guests: [number]
My timeline:
[paste]
Vendors and the times they gave me:
[photographer 1 pm, stylist 9 am ...]
Things that matter to us: [for example: see each other before the ceremony, grandpa's speech]

1. Find the three tightest spots. For each: what happens if it runs 20 minutes late, and one way to loosen it
2. Find places where a vendor's time doesn't match mine
3. Where do we eat? Where do we get five minutes alone?
4. Tell me to look up the sunset for our date, and what it changes for photos. Don't tell me the time yourself unless you can search for it and give the link
5. Make a list for family photos: groups, in an order where older people and small children go first
6. Make a short version for guests, with only what they need

Ask me before you move the ceremony, dinner or the end.
```

## How to tell it worked

- There's air before the ceremony.
- The vendors' times match yours.
- Somebody else has the list on the day.

An example written by Automation Squad, not a real result:

```text
TIGHTEST SPOT
2:00 dress, 2:30 leave. Lots of buttons. 20 minutes late means no photos before the ceremony. Start hair at 11:00, not 11:15.

DOESN'T MATCH
Your list has the photographer at 1:30. Her email says 2:00.

FIVE MINUTES ALONE
Right after the ceremony. Ask somebody to guard the door, with a plate of food.

PHOTOS: grandparents first, then everybody can sit down.
```

## If you get stuck

Too much for one day? Cut something between the ceremony and dinner. Hungry guests remember that gap.

## More, when you need it

### How long does each part take?

Zola's example gives 45 minutes for each person's hair and makeup, at least 20 minutes for guests to sit, up to an hour for the ceremony, about an hour for dinner, and 30 to 45 minutes for speeches. Yours can be shorter. Nobody ever asked for longer speeches.

### Do other couples use AI for this?

Yes. In The Knot's study of couples who married in 2025, 36% of engaged couples used AI, nearly double the year before.

### Should we see each other before the ceremony?

If you do, most photos are done before the guests arrive, and you get to your own party. If you don't, plan a longer gap after.

## Sources

- Zola: wedding day timeline: https://www.zola.com/expert-advice/wedding-day-timeline
- The Knot Worldwide: 2026 Real Weddings Study: https://www.theknotww.com/press-releases/the-knot-worldwide-unveils-2026-real-weddings-study

This course was written with AI help, using Claude, which Anthropic makes. The facts come from The Knot, Cvent, Amadeus, PCMA, the ADA National Network, the NIAAA, Ohio's attorney general and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, Copperline Events is invented, and the prompts have not been run. It isn't legal, insurance or medical advice.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from The Knot, Cvent, Amadeus, PCMA, the ADA National Network, the NIAAA, Ohio's attorney general and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, Copperline Events is invented, and the prompts have not been run. It isn't legal, insurance or medical advice. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-events/wedding-day-timeline/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

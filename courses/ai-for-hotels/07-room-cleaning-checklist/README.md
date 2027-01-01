# A room cleaning checklist that gets used

**Lesson page:** [automationsquad.ai/learn/ai-for-hotels/room-cleaning-checklist/](https://automationsquad.ai/learn/ai-for-hotels/room-cleaning-checklist/)  
**Course:** [AI for hotels](../README.md), lesson 7

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to hand out a one-page list and plan the cleaning day.

**Have ready:** a cleaner's phone photo of a room done right.

## Top to bottom, dry to wet, door last

Clean is what guests care about most. In a 2026 survey of 1,014 US travelers, 63% named it, far ahead of price. It was also the top complaint. A list in the order you walk the room beats a list by topic.

- **Strip** beds, towels and trash. Look for damage and things left behind.
- **Wet** the bathroom with cleaner, so it can work while you make the bed.
- **Dust** from high to low. Lamps, screens, handles, remote.
- **Bathroom** last, then floors, back toward the door.
- **Stop at the door** and look at it like a guest.

## Steps

1. **Print the list you need.** [Hotel room](https://automationsquad.ai/learn-files/ai-for-hotels/room-cleaning-checklist.md) or [Airbnb turnover](https://automationsquad.ai/learn-files/ai-for-hotels/rental-cleaning-checklist.md).
2. **Walk one room with it.** Ask the person who cleans to change the order.
3. **Send the request below.** With their notes.
4. **Plan today in the calculator.** It's [on this page](https://automationsquad.ai/learn/ai-for-hotels/room-cleaning-checklist/#tool). Time two rooms first.
5. **Check one room a day.** Say what was good before what was missed.

## Prompt: Fit the cleaning list to our rooms

Ask the people who clean before you print it.

```text
Turn our notes into a room cleaning checklist that people will really use.

The room: [beds, bathroom, kitchen or not, balcony, pets allowed or not]
Our notes and the cleaners' changes:
[paste]
What guests complained about: [list]
Products we use: [names from the labels]

Make it:
1. In the order you walk the room, top to bottom, bathroom and floors last
2. Under 30 lines, each one a thing to do that you can see afterward
3. With a short "look and report" part: leaks, burnt bulbs, smoke alarm light, bugs, damage, things left behind
4. With one line on top: room, date, who, time in, time out

Then give me a short version for a guest who is staying on.

Rules: don't tell anybody to mix products. Don't guess how long a product has to stay wet. Write [READ THE LABEL] there. If a step could hurt somebody's back or skin, say how to do it safely.

At the end, write the whole list in [language] too. Mark it "needs a check by a native speaker".
```

## How to tell it worked

- It fits on one page.
- The cleaners changed something in it.
- Every line is something you can see.

An example written by Automation Squad, not a real result:

```text
BEFORE YOU MAKE THE BED
[ ] Strip the bed. Check the mattress seams for bugs
[ ] Spray the toilet, sink and shower. Wet for [READ THE LABEL]

LOOK AND REPORT
[ ] Green light on the smoke alarm
[ ] Drip under the sink
[ ] Phone charger left behind: bag it, room and date on it

STAYING ON
[ ] Ask first. Trash, towels, bed, sink. Don't move their things.
```

## If you get stuck

Rooms still miss things? Don't add lines. Watch one room get cleaned. Often the time is too short or the cart is missing something.

## More, when you need it

### How long should a room take?

One career site puts a checkout room at about 30 minutes, a guest staying on at 15 to 20, and a suite at 45 or more. Your rooms are yours, so time a few. Some cities and union contracts limit how many rooms one person may be given.

### Which products kill germs?

Ones with an EPA number on the label. Clean first, then disinfect. The label says how long the surface has to stay wet. Wipe it off too soon and it didn't work. Never mix bleach with another cleaner. The fumes can hurt you.

### We found a bug

Close the room, don't move the furniture next door, and call a pest company. Check the rooms on both sides, above and below.

## Sources

- Alchemer: what 1,014 US travelers care about, 2026: https://www.alchemer.com/resources/e-guide/2026-hospitality-benchmarks-hotels-vs-rentals/
- Climb the Ladder: rooms per housekeeper: https://climbtheladder.com/how-many-hotel-rooms-can-a-housekeeper-clean-per-day/
- EPA and CDC: cleaning and disinfecting (PDF): https://www.epa.gov/sites/default/files/2020-04/documents/316485-c_reopeningamerica_guidance_4.19_6pm.pdf

This course was written with AI help, using Claude, which Anthropic makes. The facts come from CoStar, Google, Airbnb, the FTC, ADA.gov, the EPA, Mews, Alchemer and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, Larkstone Inn is invented, and the prompts have not been run. It isn't legal advice. Rules for hotels and short stays change from town to town, so check yours.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from CoStar, Google, Airbnb, the FTC, ADA.gov, the EPA, Mews, Alchemer and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, Larkstone Inn is invented, and the prompts have not been run. It isn't legal advice. Rules for hotels and short stays change from town to town, so check yours. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-hotels/room-cleaning-checklist/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

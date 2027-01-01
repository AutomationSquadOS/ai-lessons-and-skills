# A seating chart in two minutes

**Lesson page:** [automationsquad.ai/learn/ai-for-events/seating-chart/](https://automationsquad.ai/learn/ai-for-events/seating-chart/)  
**Course:** [AI for events and venues](../README.md), lesson 9

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to seat everybody, keep groups together and two people apart.

**Have ready:** your guest list, with a word for each group.

## Let the maker do the first round

Paste your list in [the seating chart maker](https://automationsquad.ai/learn/ai-for-events/seating-chart/#tool). It keeps groups at one table when they fit, and keeps apart anybody you say. Then you move the last five people by hand, because you know about the thing in 2019. It runs on your own computer. Nothing is sent, and it isn't AI.

| Table | Seats |
| --- | --- |
| Round, 48 inches | 5 or 6 |
| Round, 60 inches | 8 |
| Round, 72 inches | 10 |
| Long, 6 feet | 6 to 8 |
| Long, 8 feet | 8 to 10 |

## Steps

1. **Write one guest on each line.** Name, then a comma, then the group: "Ana, cousins".
2. **Paste them in the maker.** It's [on this page](https://automationsquad.ai/learn/ai-for-events/seating-chart/#tool).
3. **Write who can't sit together.** "Ana / Ben". One pair on each line.
4. **Copy the tables into the [guest list](https://automationsquad.ai/learn-files/ai-for-events/guest-list.csv).** The sheet counts meals and answers.
5. **Send the request below if it's tricky.** With letters, not names.

## Prompt: Who should sit where?

Use letters. The stories stay with you.

```text
Help me think about a seating plan. I'm using letters, not names. A tool already made the first version, so don't rebuild it.

Event: [type]. Tables of [number]. Where things are: [stage, door, kitchen, band, toilets]
Tables now:
1: [A, B, C ...]
2: [D, E, F ...]
What I know, no private details:
- [A and F shouldn't be near each other]
- [G comes alone and is shy]
- [H uses a wheelchair]
- [K and L are over 80]
- [M gives a speech]

1. Point out seats that don't fit what I told you, and suggest one swap for each. Swap two people at a time, and say who moves where
2. Say which tables should be near the door, far from the band, or close to the stage
3. Find the table people will feel bad about. Suggest how to fix it
4. Count everybody before and after. Tell me both numbers

Don't drop or repeat a letter. If you're guessing how people feel, say so.
```

## How to tell it worked

- The number of seats matches the number of guests.
- Nobody who came alone sits with six people who know each other.
- You counted twice.

An example written by Automation Squad, not a real result:

```text
TABLE 4
G is the only one who came alone, with seven cousins. Swap G and R. Table 2 has three others who don't know many people.

H at table 9 is far from the door and behind a post. Swap tables 9 and 3.

FAR FROM THE BAND: table 6, for K and L.

COUNT
Before: 64. After: 64.
```

## If you get stuck

Family war? Don't seat people by who's angry. Put each side near somebody kind.

## More, when you need it

### How much room do tables need?

A restaurant supply company suggests 10 to 11 square feet a person for a banquet, and 18 to 20 inches between chairs that are in use. Leave more for wheelchairs: a path at least 36 inches wide. Ask the venue for the fire limit too.

### Assigned seats, or only tables?

Tables are enough for most parties. Give out seats when there are three menus or a head table.

### Last-minute changes?

Keep two empty seats at different tables. Print the chart as late as you can, by last name, not by table.

## Sources

- WebstaurantStore: seats for each table: https://www.webstaurantstore.com/blog/115/how-many-people-can-different-size-banquet-tables-seat-comfortably.html
- ADA National Network: paths and seating: https://adata.org/guide/planning-guide-making-temporary-events-accessible-people-disabilities

This course was written with AI help, using Claude, which Anthropic makes. The facts come from The Knot, Cvent, Amadeus, PCMA, the ADA National Network, the NIAAA, Ohio's attorney general and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, Copperline Events is invented, and the prompts have not been run. It isn't legal, insurance or medical advice.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from The Knot, Cvent, Amadeus, PCMA, the ADA National Network, the NIAAA, Ohio's attorney general and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, Copperline Events is invented, and the prompts have not been run. It isn't legal, insurance or medical advice. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-events/seating-chart/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

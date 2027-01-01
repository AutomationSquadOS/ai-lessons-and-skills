# Three numbers: occupancy, ADR, RevPAR

**Lesson page:** [automationsquad.ai/learn/ai-for-hotels/revpar/](https://automationsquad.ai/learn/ai-for-hotels/revpar/)  
**Course:** [AI for hotels](../README.md), lesson 3

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to work out your RevPAR and say what moved it.

**Have ready:** last month's rooms sold and room revenue.

## RevPAR is what each room earned, even the empty ones

It stands for revenue per available room. A full hotel can lose money by being cheap. An expensive one can sit empty. RevPAR catches both. Use [the calculator](https://automationsquad.ai/learn/ai-for-hotels/revpar/#tool), not a chatbot.

| Number | How you get it | US average, November 2026 |
| --- | --- | --- |
| Occupancy | Rooms sold ÷ rooms you had | 59.5% |
| ADR, or average daily rate | Room revenue ÷ rooms sold | $161.18 |
| RevPAR | Room revenue ÷ rooms you had | $95.92 |

## Steps

1. **Count the rooms you had.** Rooms times nights. 24 rooms for 30 nights is 720.
2. **Put your month in the calculator.** It's [on this page](https://automationsquad.ai/learn/ai-for-hotels/revpar/#tool). Room money only. No tax, no breakfast.
3. **Do the same month last year.** That's the fairest thing to compare with.
4. **Send the request below.** With both months.
5. **Keep it going.** One line a day in the [daily numbers sheet](https://automationsquad.ai/learn-files/ai-for-hotels/daily-numbers.csv).

## Prompt: What moved my RevPAR?

Use numbers from the calculator.

```text
Explain in plain words what changed in my hotel between two months. I'll give you the numbers. Don't work out new ones.

This month: occupancy [x]%, ADR $[x], RevPAR $[x]
Same month last year: occupancy [x]%, ADR $[x], RevPAR $[x]
What was different: [weather, events in town, rooms closed, a new hotel nearby, rate changes]

Tell me:
1. Did we earn more or less per room, and was it mostly the price or mostly the empty rooms? One sentence
2. Three possible reasons, and next to each, what I could look at to check it
3. One reason that fits my numbers but that I didn't mention
4. One small thing to try next month, and the number that would show it worked

Rules: say "maybe" when you're guessing. Don't compare me with other hotels unless I gave you their numbers. Don't tell me to cut rates without saying what it could cost.
```

## How to tell it worked

- You can say which one moved: price or empty rooms.
- Each reason comes with a way to check it.
- You left out tax and breakfast both times.

An example written by Automation Squad, not a real result:

```text
You earned $86.10 per room, down from $91.20.

It was mostly empty rooms. Your rate hardly moved.

Maybe: the bridge work in town. Check: cancellations that mention the road.

Maybe: fewer Sunday nights. Check: your daily sheet, Sundays only.

You didn't mention: were any rooms closed for repair?

Try next month: a two-night offer on Sundays. Watch Sunday rooms sold.
```

## If you get stuck

Your number doesn't match your booking system? It may leave out closed rooms, or count tax. Pick one way and stay with it.

## More, when you need it

### Do rooms under repair count?

Hotels do it both ways. Counting them as empty is harsher, and it shows you what the repair costs. What matters is that you don't switch.

### What does RevPAR miss?

Costs, and money from breakfast, events or parking. A month with a great RevPAR can still lose money. That's why [room rates](https://automationsquad.ai/learn/ai-for-hotels/room-rates/) starts with what a sold room costs you.

### Is the US average a good goal?

No. It mixes airport towers and roadside motels. Beat your own last year.

### Does it work for one rental home?

Yes. One home for 30 nights is 30 rooms. Booked 18 nights at $200 is 60% and a RevPAR of $120.

## Sources

- Hotel Online: US hotels in November 2026, with CoStar numbers: https://www.hotel-online.com/news/us-hotel-revpar-climbs-76-in-november-as-occupancy-and-room-rates-rise
- CoStar: what the terms mean: https://www.costar.com/products/benchmark/resources/glossary
- Cvent: RevPAR and closed rooms: https://www.cvent.com/en/blog/hospitality/hotel-revpar

This course was written with AI help, using Claude, which Anthropic makes. The facts come from CoStar, Google, Airbnb, the FTC, ADA.gov, the EPA, Mews, Alchemer and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, Larkstone Inn is invented, and the prompts have not been run. It isn't legal advice. Rules for hotels and short stays change from town to town, so check yours.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from CoStar, Google, Airbnb, the FTC, ADA.gov, the EPA, Mews, Alchemer and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, Larkstone Inn is invented, and the prompts have not been run. It isn't legal advice. Rules for hotels and short stays change from town to town, so check yours. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-hotels/revpar/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

# Forecasts you can defend

**Lesson page:** [automationsquad.ai/learn/ai-for-finance/forecasts/](https://automationsquad.ai/learn/ai-for-finance/forecasts/)  
**Course:** [AI for finance](../README.md), lesson 5

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to write down what you're assuming, and show what happens if you're wrong.

**Have ready:** your forecast, and the three inputs that matter most.

## AI asks the questions. You own the number.

It can't see your pipeline, and it doesn't know the big customer is unhappy. What it does well is poke. What would have to be true? What happened last time? Which input, if it's wrong, hurts most?

## Steps

1. **List your assumptions.** Use the [assumptions log](https://automationsquad.ai/learn-files/ai-for-finance/assumptions-log.csv). Where did each one come from, and who owns it?
2. **Send the request below.** Ask it to be the skeptical person in the room.
3. **Build three cases in Excel.** Change only the inputs that matter. Name each case by what happens, not "bull" or "bear".
4. **Check last quarter's forecast.** Were you high or low? Always in the same direction?

## Prompt: Poke holes in my forecast

Describe it in general terms, or use an approved tool.

```text
Be a skeptical CFO. I'll describe a forecast. Don't make your own.

What I'm forecasting: [such as next quarter's support costs]
My main assumptions, and where each came from: [list]
What happened the last two times: [forecast against actual]

1. Which three assumptions matter most? Say why
2. For each: what would have to be true, and what early sign would show it's wrong?
3. What have I left out? Ask me, don't guess
4. Which two assumptions would likely go wrong together?
5. Five hard questions I'll get in the meeting, hardest first

No growth rates or market figures of your own. If you think I need outside data, tell me what to look up.
```

## How to tell it worked

- Every assumption has an owner and a source.
- You know which one input matters most.
- You had an answer for the hardest question.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened. The forecast and its numbers are invented.

```text
The last two times
- Forecast $210K, actual $236K: 12.4% over
- Forecast $240K, actual $261K: 8.8% over

What matters most
1. Each agent handles 40 tickets a day. The evidence is a team lead's guess.
2. Tickets grow with customers. Last year's relationship may not hold next quarter.
3. No new hires until April. Watch for backlogs and overtime.

Likely to go wrong together: ticket growth and agent productivity.

The hardest question
"You've underestimated costs twice in a row, by $47K in total. What has materially changed that should make us trust this forecast?"

Verdict: not ready for approval.
```

## If you get stuck

Its questions are too soft? Tell it: "You think this forecast is too optimistic. Prove it to me."

## More, when you need it

### Get outside facts with sources

Use a mode that searches the web, and open every link.

```text
Find public figures for [topic, such as US freight prices this year]. Use official or first-hand sources.
For each: the figure, the date it covers, who published it and the link.
If two sources disagree, show both. If you can't find a source from the last [6] months, say so. Don't estimate.
```

### Name three cases people remember

Tie each one to a real event.

```text
Help me name and describe three forecast cases. The input that matters most: [input]. Values I'll use: [low, middle, high]
For each: a name that says what happens, such as "New site opens in June", two lines on the story, the first sign we'd see, and what we'd do in the first week.
Don't work out results. Excel will.
```

## Sources

- Phys.org, August 2024: why to check a model twice: https://phys.org/news/2024-08-business-spreadsheets-critical-errors.html

This course was written with AI help, using Claude, which Anthropic makes. The facts come from Gartner, a law firm, published research and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't legal, tax or investment advice. Your company's policy and your auditors win.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from Gartner, a law firm, published research and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't legal, tax or investment advice. Your company's policy and your auditors win. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-finance/forecasts/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

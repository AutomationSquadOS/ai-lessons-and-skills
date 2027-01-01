# What's wrong with this plant?

**Lesson page:** [automationsquad.ai/learn/ai-for-agriculture/whats-wrong-with-my-plant/](https://automationsquad.ai/learn/ai-for-agriculture/whats-wrong-with-my-plant/)  
**Course:** [AI for agriculture](../README.md), lesson 3

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to use a photo to ask better questions, without trusting a guess.

**Have ready:** a sick plant, a healthy one next to it, and your phone.

## It can see that it's sick. Naming it is harder.

One 2026 test used thousands of leaf pictures. AI told sick from healthy more than 90% of the time, but got the exact cause right less than 65% of the time. Different diseases can look the same on a leaf and need opposite fixes. So use AI for a list of maybes, and a plant clinic for the name.

## Steps

1. **Take four photos.** The whole field, the whole plant, one leaf front and back, and the roots or stem cut open. Daylight, no filter.
2. **Write what the photo can't show.** When it started, which rows, what the weather did.
3. **Send the request below.** Attach the photos.
4. **Do its checks in the field.** They should rule things out, one by one.
5. **Send a sample before you spray.** Your extension office can tell you where the nearest plant clinic is.

## Prompt: What could this be, and how do I check?

Attach your photos. It isn't a diagnosis.

```text
Attached are photos of a sick plant. Don't tell me what it is. Help me narrow it down.

Crop and variety: [ ]   State: [ ]
When it started: [ ]   How it's spread: [single plants, patches, rows, edges, low spots]
Weather the last two weeks: [ ]
Water, feed and sprays lately: [what and when, no need for rates]

1. Describe only what you can see in the photos. Say if one is too blurry to use
2. List up to four things that could cause this. Include at least one that isn't a disease: water, cold, food or spray drift
3. For each: what I'd see if it's true, what I'd see if it isn't, and a check I can do today with my hands, a knife or a hose
4. Which one would hurt most if I missed it?
5. Write a six-line note I can send to a plant clinic with a sample

Don't suggest a product or a spray. Don't give me a percent for how sure you are.
```

## How to tell it worked

- You got more than one maybe.
- You ruled one out yourself.
- You didn't spray on a guess.

An example written by Automation Squad, not a real result:

```text
What I can see: brown edges on the lower leaves. The new leaves look fine. Photo 3 is too blurry.

Could be:
1. Not enough water. Check: push a finger in to the second knuckle at noon
2. Salt or too much feed. Check: a white crust on the soil
3. A disease that starts low. Check: spots with rings, and if it moved up since Monday
4. Drift. Check: is it worse on the side by the road?

Worst to miss: number 3.

Note for the clinic: Tomato, tunnel 2, about 30 plants, started on the 4th after two cold nights...
```

## If you get stuck

Did two AIs give two different answers? That's your answer: the photo isn't enough. Send a sample.

## More, when you need it

### How good is AI at naming plants and pests?

Mixed. UC Davis researchers tried well-known AI models on 27 sets of farm pictures. The best one, Gemini 3 Pro, got 62% when it could choose from a list of answers, and about 30% when it had to name the thing itself. Tools trained for the one job did much better.

### What about plant ID apps?

Good for a weed you've never seen. Check the name against your university's weed or pest page before you act on it.

### Does this work for animals?

No. Call the vet. Use the [ask an expert request](https://automationsquad.ai/learn/ai-for-agriculture/keep-out-of-ai/) to get ready for the call.

## Sources

- LeafNet: AI and plant diseases, February 2026: https://arxiv.org/html/2602.13662
- UC Davis: AI models on farm pictures, 2026: https://arxiv.org/pdf/2512.15977v2

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the USDA, Purdue, Cornell, UC Davis, the University of Illinois and the other sources listed at the end of each lesson. The prompts and examples are ours, the farms and numbers in them are invented, and the prompts have not been run. It isn't agronomy, veterinary, legal or financial advice.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the USDA, Purdue, Cornell, UC Davis, the University of Illinois and the other sources listed at the end of each lesson. The prompts and examples are ours, the farms and numbers in them are invented, and the prompts have not been run. It isn't agronomy, veterinary, legal or financial advice. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-agriculture/whats-wrong-with-my-plant/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

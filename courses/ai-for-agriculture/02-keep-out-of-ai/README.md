# What never to ask it

**Lesson page:** [automationsquad.ai/learn/ai-for-agriculture/keep-out-of-ai/](https://automationsquad.ai/learn/ai-for-agriculture/keep-out-of-ai/)  
**Course:** [AI for agriculture](../README.md), lesson 2

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to tell which farm questions AI can help with, and which ones need the label or a person.

**Have ready:** nothing. This takes five minutes.

## The jug is right. The chatbot isn't.

Four weed scientists asked AI tools 24 questions. On the ones about herbicide labels, the ordinary chatbots scored between 19% and 33%. One of the testers said old labels online were probably part of it, and that only one label matters: the one on the jug.

- **Never ask AI for:** rates, mixing, what you can spray on a crop, harvest waits, animal doses.
- **Never let it decide:** if a sick animal can wait, or if food is safe to sell.
- **Keep private:** other people's names, workers' papers, bank numbers, lease terms.

## Steps

1. **Try the picker.** It's [on this page](https://automationsquad.ai/learn/ai-for-agriculture/keep-out-of-ai/#tool).
2. **Put the label in the truck.** Take a photo of every label you use, so you don't need to ask anyone.
3. **Send the request below when you're stuck.** It helps you ask the right person.
4. **Save three numbers.** Your extension office, your vet and poison control: 1-800-222-1222 in the US.

## Prompt: Help me ask a real expert

For the call to your extension office, vet or supplier.

```text
I need to ask [my extension office, my vet, my supplier] a question about my farm. Help me ask it well. Don't answer it yourself.

What's going on: [what you see, when it started, how much of the field or herd]
What changed lately: [weather, feed, a new field, a spray, new animals]
What I've already done: [ ]
What I'm thinking of doing: [ ]

1. Ask me up to five questions about what's missing. One at a time
2. Then write what to say in the first 30 seconds of the call
3. List the photos, samples or labels I should have ready
4. List the questions to ask before I hang up, including what would make this urgent
5. Say plainly if anything I told you means I should call right now and not wait

Don't name a product, a rate, a dose or a diagnosis, even as an example.
```

## How to tell it worked

- No rate or dose came from a chat.
- The right person got a clear question.
- The label is where you mix.

An example written by Automation Squad, not a real result:

```text
Say this first: "I've got yellow patches in about two acres of sweet corn, low end of the field. It started after the rain on Tuesday. I sprayed the next field over eight days ago."

Have ready: a photo of one leaf, one plant and the whole patch. The label you used next door. The wind that day, if you wrote it down.

Ask before you hang up: Should I bring a sample? What should I not do until I hear back?

Call now if anybody who was in that field feels sick.
```

## If you get stuck

Did it give you a rate anyway? Ignore it. Don't check it against the label to see if it was close. Read the label fresh.

## More, when you need it

### What if I paste in the label?

It's better, and still not good enough to mix from. It can help you find the page: "which section talks about wind?" Then read that section yourself.

### Can it do the sprayer math?

Use your extension office's calibration sheet or a calculator. A chatbot can slip a decimal and sound just as sure. That's a dead crop, or worse.

### Can I put my field maps in?

They're yours, so it's your call. Look at the tool's privacy page, turn off training if you can, and check your lease or contract if somebody else has a say. [See where the switch is in ChatGPT](https://automationsquad.ai/learn/chatgpt/privacy-and-deleting/).

## Sources

- GROW: AI takes on weed questions, March 2026: https://growiwm.org/battle-of-the-bots-ai-takes-on-weed-management-questions/
- Cornell weed science: use caution with AI: https://cals.cornell.edu/weed-science/herbicides/use-caution-ai

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the USDA, Purdue, Cornell, UC Davis, the University of Illinois and the other sources listed at the end of each lesson. The prompts and examples are ours, the farms and numbers in them are invented, and the prompts have not been run. It isn't agronomy, veterinary, legal or financial advice.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the USDA, Purdue, Cornell, UC Davis, the University of Illinois and the other sources listed at the end of each lesson. The prompts and examples are ours, the farms and numbers in them are invented, and the prompts have not been run. It isn't agronomy, veterinary, legal or financial advice. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-agriculture/keep-out-of-ai/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

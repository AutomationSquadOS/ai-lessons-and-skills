# Code research you can stand behind

**Lesson page:** [automationsquad.ai/learn/ai-for-architects/code-research/](https://automationsquad.ai/learn/ai-for-architects/code-research/)  
**Course:** [AI for architects](../README.md), lesson 3

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to use AI to find the right section, then read it yourself.

**Have ready:** one real code question, and your city's list of adopted codes.

## Ask where, never ask what

"What's the maximum travel distance?" invites a confident wrong number, from the wrong year or the wrong state. "Which sections deal with travel distance?" gives you a reading list. Then you read.

## Steps

1. **Write down the edition.** Year, state and local changes. The building department's site has the list.
2. **Send the request below.** It gives topics and places to look.
3. **Open the real code.** Many cities link to the version they use. The [ICC site](https://codes.iccsafe.org) holds the model codes.
4. **Log it.** Question, section, edition, your reading, your name, date. Use the [code log](https://automationsquad.ai/learn-files/ai-for-architects/code-log.csv).

## Prompt: Where should I look in the code?

It's a reading list, not an answer.

```text
I'm an architect researching a building code question. Don't give me the answer or any number. Give me a reading list.

Question: [such as whether this mezzanine needs a second exit]
Building: [use, stories, rough size, sprinklers or not, new or existing]
Place and editions: [state, city, code and year]

Table:
1. The topic to look up
2. Which code or standard it's likely in, and the chapter if you're fairly sure
3. Words to search for
4. What fact about my building would change the answer

Then list exceptions and other codes people forget here, such as accessibility, fire, energy and local changes. Mark anything you're unsure of. Never invent a section number. Write "look it up" instead.
```

## How to tell it worked

- You read the section and its exceptions.
- The log says which edition.
- Someone else could follow your reasoning.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened from a long table. We didn't check its list against the code. Use it to know where to look.

```text
Topic: how many people the mezzanine counts as holding
Look in: Ohio Building Code, Means of Egress
Search for: occupant load factor, function of space
What would change it: how you use the mezzanine, and its floor area

Topic: is it a mezzanine at all?
Look in: Ohio Building Code, General Building Heights and Areas
Search for: mezzanine area limitation, openness
What would change it: its size next to the room below, and any walls

People forget:
- Rules for existing buildings
- Accessibility, if customers go up there
- Wood dust and spray finishing
- What you store on it, and the weight

No numbers, no section numbers and no answer, as we asked.
```

## If you get stuck

Two sections seem to clash? That's a call to the building official, not to a chatbot.

## More, when you need it

### There are AI tools made only for codes. Are those okay?

They can be better, because they work from the code text and link to it. Test yours on five questions you already know. Then keep the same habit: open the section. The number under your seal is yours.

### Get ready for a call with the building official

You've done the reading. Now be brief.

```text
Help me prepare a five-minute call with a building official.
My question: [one line]. The section I read: [number and edition]. My reading of it: [yours]. What I'm unsure of: [what]
Write how I'd open, my one clear question, two follow-ups, and an email afterward that repeats what was said and asks them to correct me. Don't add code facts of your own.
```

## Sources

- AIA: check code research, specs and pictures from AI: https://aifirmtoolkit.aia.org/
- ICC: the model building codes: https://codes.iccsafe.org

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the AIA, NCARB and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't legal, code or engineering advice. The adopted code, your contract and your licensing board win.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the AIA, NCARB and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't legal, code or engineering advice. The adopted code, your contract and your licensing board win. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-architects/code-research/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

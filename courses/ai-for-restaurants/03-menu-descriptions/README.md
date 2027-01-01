# Menu lines that sell the dish

**Lesson page:** [automationsquad.ai/learn/ai-for-restaurants/menu-descriptions/](https://automationsquad.ai/learn/ai-for-restaurants/menu-descriptions/)  
**Course:** [AI for restaurants](../README.md), lesson 3

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to write a menu line that's true, short and makes people hungry.

**Have ready:** three dishes, and the chef for five minutes.

## Facts are what make people hungry

"Delicious" tells nobody anything. "Braised six hours" does. Ask the chef how it's made, where it comes from and what it feels like to eat. If the menu says local, wild or homemade, it has to be.

## Steps

1. **Ask the chef four questions.** How is it cooked? How long? What's special about one ingredient? What's the crunch, the heat or the tang?
2. **Send the request below.** Three dishes at a time.
3. **Take out what isn't true today.** Farm names and "house-made" get out of date fast.
4. **Read it to a server.** If they'd be embarrassed to say it, cut it.

## Prompt: Three honest menu lines

Give it what the chef told you.

```text
Write menu descriptions. We're a [type] restaurant, and our tone is [such as plain and a little funny].

Dish 1: [name]. How it's made: [facts]. Texture and taste: [words from the chef]
Dish 2: [same]
Dish 3: [same]

For each:
- 12 to 20 words. Start with the main ingredient or the method
- One detail a guest couldn't guess
- No "delicious", "mouthwatering", "artisanal", "elevated", "succulent" or "to perfection"
- Use only my facts. Don't add ingredients, places or "house-made"
- Don't write anything about allergens or health

Then list every word that makes a claim, such as local, fresh, wild or organic, so I can check it's true.
```

## How to tell it worked

- The kitchen agrees with every word.
- You could say it out loud at a table.
- It got shorter.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened. It kept to our facts, but it isn't very funny. Add your own joke.

```text
Fried Green Beans
Flash-fried in rice flour, tossed with garlic and chili flakes. Crackly, snappy, a little heat.

Short Rib Sandwich
Short rib braised six hours in stout, pressed on rye with pickled onions. Soft inside, crisp outside, sharp.

Lemon Tart
Lemon tart baked each morning, very sour, with a burnt sugar top that cracks like glass.

Check these are true: rice flour, six hours, stout, rye, and baked each morning.
```

## If you get stuck

All three sound alike? Give it one odd fact about each dish, such as whose recipe it was.

## More, when you need it

### Can I use AI pictures of the food?

Don't. A guest compares the picture with the plate. Take a real one by a window with your phone. Using AI to fix the light is fine. Using it to add more shrimp isn't.

### Translate the menu

Have someone who speaks it check every line, and keep the allergen words exact.

```text
Translate these menu lines into [language] the way a restaurant there would write them.
Keep dish names people know. Explain a dish in a few words if there's no match.
Then list any food word that could be mistaken for a different ingredient, so a fluent speaker can check it.

[paste]
```

## Sources

- FTC: advertising must be truthful and backed up: https://www.ftc.gov/news-events/topics/truth-advertising

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the FDA, the FTC, trade publications and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't food safety or legal advice. Your health department and your food safety manager win.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the FDA, the FTC, trade publications and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't food safety or legal advice. Your health department and your food safety manager win. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-restaurants/menu-descriptions/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

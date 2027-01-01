# Allergens, food safety and private info

**Lesson page:** [automationsquad.ai/learn/ai-for-restaurants/allergens-and-private-info/](https://automationsquad.ai/learn/ai-for-restaurants/allergens-and-private-info/)  
**Course:** [AI for restaurants](../README.md), lesson 2

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to keep AI out of the answers that can put someone in hospital.

**Have ready:** the labels in your dry store, and your recipe book.

## Allergy answers come from the label

Ask AI what's in a satay sauce and you'll get a typical recipe. Yours isn't typical. The answer has to come from your recipe, your labels and the person cooking today.

| Major allergens | The rest of the nine |
| --- | --- |
| Milk | Eggs |
| Fish | Crustacean shellfish, such as shrimp |
| Tree nuts | Peanuts |
| Wheat | Soybeans |
| Sesame | (sesame joined the list in 2023) |

## Steps

1. **Fill in the allergen chart by hand.** Use the [blank chart](https://automationsquad.ai/learn-files/ai-for-restaurants/allergen-chart.csv). Read every label, sauces and fryer oil included.
2. **Have the chef sign and date it.** Do it again when a supplier or a recipe changes.
3. **Teach one sentence.** "Let me check with the kitchen." Nobody guesses, and nobody asks a phone.
4. **Use the picker for everything else.** It's [on this page](https://automationsquad.ai/learn/ai-for-restaurants/allergens-and-private-info/#tool). It covers staff files, tips and guest details.

## Prompt: Train the team to say "let me check"

AI writes the role play. Your chart has the answers.

```text
Write six short role plays to train servers on allergy questions. We're a [type] restaurant.

Each one: what the guest says, then what a good server does.
Include: a guest who says "just a little is fine", a parent ordering for a child, a phone order, a delivery app note, a guest who asks after the food arrives, and a guest having a reaction.

Rules:
- The server never guesses and never uses AI or memory. They check the chart and ask the kitchen
- For a reaction: call 911 right away and get the manager. No other medical advice
- Never say a dish is "allergy free" or "safe"
- Don't name ingredients in our dishes. You don't know them
```

## How to tell it worked

- Every dish has a row, checked against labels.
- A new server says "let me check" without thinking.
- No AI tool or chatbot answers allergy questions for you.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened from six role plays.

```text
1. "Just a little is fine"
Guest: "I have an allergy, but just a little is fine."
Server: "Thank you for letting me know. Which allergy should I make the kitchen aware of?"
Then: check the chart, ask the kitchen, and mark the order.

5. After the food arrives
Guest: "I forgot to mention that I have a food allergy. Can I eat this?"
Server: "Thank you for telling me. Please hold off on eating while I check with our kitchen."
Never assume that taking something off the plate fixes it.

6. A guest having a reaction
Guest: "I think I'm having an allergic reaction."
Server: call 911 right away. Get the manager. Don't stop to look into the order first.
```

## If you get stuck

Supplier's label is missing? Treat the item as unknown and don't serve it to someone with an allergy.

## More, when you need it

### Our website chatbot takes orders. What about allergies?

Make it stop and hand over. It should say something like "Please call us, so the kitchen can check." Test it with ten allergy questions before you turn it on, and again after every menu change.

### What about cooking temperatures and cooling times?

Use your food safety training, your local code and a thermometer. AI can mix up numbers, or give you another country's.

### What about staff details?

Keep out pay, tips, ID papers, medical notes and why someone's out. For a hard conversation, describe the situation with no name in it.

## Sources

- FDA: the nine major food allergens: https://www.fda.gov/food/buy-store-serve-safe-food/food-allergies-what-you-need-know
- FDA: sesame, the ninth major allergen: https://www.fda.gov/food/food-allergies/faster-act-sesame-ninth-major-food-allergen

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the FDA, the FTC, trade publications and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't food safety or legal advice. Your health department and your food safety manager win.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the FDA, the FTC, trade publications and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't food safety or legal advice. Your health department and your food safety manager win. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-restaurants/allergens-and-private-info/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

# Price a dish from what it costs

**Lesson page:** [automationsquad.ai/learn/ai-for-restaurants/menu-prices/](https://automationsquad.ai/learn/ai-for-restaurants/menu-prices/)  
**Course:** [AI for restaurants](../README.md), lesson 4

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to work out what a plate costs you and what to charge for it.

**Have ready:** one recipe, and the latest invoices.

## Cost, then price, then gut

Food cost percent is the plate's ingredients divided by its price. A burger with $4.50 of food at $15 is 30%. The National Restaurant Association put the 2024 middle at about 32%. Yours depends on your place.

## Steps

1. **Weigh one real plate.** Not the recipe. The plate that goes out on a Friday.
2. **Put it in the calculator.** It's [on this page](https://automationsquad.ai/learn/ai-for-restaurants/menu-prices/#tool). Include oil, garnish, bread and the takeout box.
3. **Look at dollars, not only percent.** A steak at 40% can earn you more than a salad at 20%.
4. **Decide the price yourself.** You know what your neighborhood will pay.

## Prompt: Find the cost I missed

Recipe amounts are fine if they aren't secret.

```text
Here's how I costed a dish. Check my thinking. Don't look up prices.

Dish: [name]. Portions from one batch: [number]
Ingredients with amount and what I paid: [list]
Menu price: [price]

1. Show the math for the cost of one plate. Watch the units, such as pounds and ounces.
2. List things people forget in a dish like this: trim, oil, garnish, sides, sauce cups, packaging, delivery fees.
3. Show the price and what I keep per plate at 28%, 32% and 36% food cost.
4. Suggest three ways to lower the cost that a guest wouldn't mind, and one they would.

If an amount is missing, ask. Don't guess.
```

## How to tell it worked

- The units are right.
- The box, the bread and the oil are in there.
- You know the dollars you keep on your top five dishes.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened. We checked the math.

```text
How much stock did you use, and what did you pay for it? I'll leave it out rather than guess.

One batch, 12 plates
- Chicken: 6 x $2.80 = $16.80
- Vegetables: 4 x $1.50 = $6.00
- Butter: 24 oz is 1.5 lb. 1.5 x $4.80 = $7.20
- Flour: 2 x $0.60 = $1.20
- Cream: 2 x $3.90 = $7.80
- Total so far: $39.00, or $3.25 a plate

Menu price, and what you keep before other costs
- At 28%: $11.61, keep $8.36
- At 32%: $10.16, keep $6.91
- At 36%: $9.03, keep $5.78

Guests would notice: cutting back on the chicken.
```

## If you get stuck

Numbers look too good? Check the yield. A pound of raw onions isn't a pound once it's peeled.

## More, when you need it

### Which dishes should I push?

Sort them by two things: how many you sell and how many dollars each one leaves.

```text
Sort my menu into four groups using this table: dish, sold last month, dollars left per plate.
[paste]
Groups: sells a lot and earns a lot, sells a lot and earns little, sells little and earns a lot, neither. Split at the middle dish for each.
For each group give me one thing to try. Show how you split them. Don't invent numbers.
```

### Raise prices without a fuss

Go dish by dish, not all at once, and make sure every menu matches, the delivery apps included.

## Sources

- Toast: restaurant food cost formula: https://pos.toasttab.com/blog/on-the-line/restaurant-food-cost-formula

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the FDA, the FTC, trade publications and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't food safety or legal advice. Your health department and your food safety manager win.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the FDA, the FTC, trade publications and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't food safety or legal advice. Your health department and your food safety manager win. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-restaurants/menu-prices/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

# Shop smarter with AI

**Lesson page:** [automationsquad.ai/learn/ai-basics/shop-with-ai/](https://automationsquad.ai/learn/ai-basics/shop-with-ai/)  
**Course:** [AI basics](../README.md), lesson 10

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to find the real total price, a cheaper option and a fair car quote.

**Have ready:** a photo or link of the thing you want, and your ZIP code.

## What AI is good for here

It reads many store pages faster than you can and puts them side by side. It gets prices wrong, because stores change them all the time. So let it make the shortlist, then check the total in the store's own cart before you pay.

## Steps

1. **Start with a photo or a link.** Ask for the exact brand and model first. A wrong model makes every price after it wrong.
2. **Ask for the total, not the price.** Shipping, tax and return costs can turn the cheapest store into the dearest.
3. **Ask what you'd give up.** Have it find two cheaper options and say what is worse about each.
4. **Open every link.** Check the price, the seller's name and the return rule on the store's page.
5. **Pay on the store's site yourself.** Never type a card number into a chat.

## Prompt: Find the real best price

Attach a photo, or paste a link. Web search has to be on.

```text
I want to buy the product in this photo or link.
1. Name the exact brand, model and size. If you aren't sure, ask me before you go on.
2. Search the web for stores that have it in stock now and ship to [ZIP code].
3. Make a table: store, price, shipping, tax estimate, total, return rule, link. Lowest total first.
4. Leave out sellers you can't find reviews for, and tell me which ones.
5. Suggest two cheaper products and say what I'd give up with each.
Mark every number you couldn't see on the store's own page as "not checked". Don't guess a discount code.
```

## How to tell it worked

- The model name matches the label on the product.
- The total in the store's cart is the total in the table.
- You know the return rule before you pay.

## If you get stuck

Old prices or dead links? Ask: "Open each store page again now and drop the ones that don't load." If it says it can't search, turn on web search in the **+** menu.

## More, when you need it

### Can it help me buy a car?

Yes, with the part most people hate: asking several dealers for a full price in writing. The US Federal Trade Commission says to get the "out-the-door" price in writing before you leave home, with all charges and fees in it. You send the emails, from your own address.

```text
Write a short, polite email I can send to several car dealers.
Car: [year, make, model, trim]. I'm paying by [cash, loan or lease].
Ask them to confirm the car is on the lot, and to send the out-the-door price in writing, with every fee and add-on on its own line.
Say I'm asking other dealers too and will buy from the best clear offer.
Don't invent an offer or a deadline.
When I paste their answers, put them in a table, point out charges I can ask them to remove, and draft my reply to each.
```

### Are AI car negotiators worth paying for?

Too early to say. The Wall Street Journal reported on December 30, 2026 that a retired executive's AI agent emailed five Kia dealers and saved about $1,000 on a lease. One service, CarEdge, charges $49.99 for three months. That is one good story, and no independent test we found shows that these agents beat a person who asks for the same written price.

### Are the results ads?

OpenAI says ChatGPT's product results aren't ads, and that ads are handled separately. It also says the first price shown is often from the first store listed, which may not be the cheapest. Look for the **Best price** label.

### Do discount codes from AI work?

Often not. Codes expire, and an AI can make one up. Try one or two at checkout and move on. Don't install a browser add-on because a chat told you to.

### How do I spot a fake store?

- The price is far below every other store
- It only takes gift cards, crypto or a bank transfer
- There is no street address or phone number
- The web address is a famous name with extra words in it

## Sources

- OpenAI: Shopping with ChatGPT: https://help.openai.com/en/articles/12911370-using-shopping-research-in-chatgpt
- Anthropic: Web search in Claude: https://support.claude.com/en/articles/10684626-enabling-and-using-web-search
- Federal Trade Commission: Car dealer ads and promotions: https://consumer.ftc.gov/articles/car-dealer-ads-and-promotions-know-you-go
- Baton Rouge Business Report: summary of the Wall Street Journal's report: https://www.businessreport.com/auto-dealerships-face-a-new-kind-of-customer-ai/

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. Facts checked December 26, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-basics/shop-with-ai/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

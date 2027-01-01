# Find out why it came back

**Lesson page:** [automationsquad.ai/learn/ai-for-ecommerce/cut-returns/](https://automationsquad.ai/learn/ai-for-ecommerce/cut-returns/)  
**Course:** [AI for ecommerce](../README.md), lesson 9

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to turn a pile of return reasons into one fix.

**Have ready:** your last 30 or more return reasons, with names and order numbers removed.

## "Changed my mind" often means your page was wrong

People pick the first reason in the list. The truth is in the comment box: "smaller than I thought". Read thirty of those together and a pattern shows up. Then fix the page, not the customer.

## Steps

1. **Export returns for the last 90 days.** Keep product, reason, comment and date. Delete the rest.
2. **Send the request below.** Add that product's page text too.
3. **Count one group yourself.** If AI says nine people mentioned size, find the nine.
4. **Change one thing and write down the date.** Compare returns per 100 orders a month later.

## Prompt: Find the reason behind my returns

No names, no order numbers.

```text
Here are return reasons and comments for one product. Each line has a number. [paste numbered lines]

Here is its product page: [paste]
Orders in the same period: [number]

1. Group the lines by what really went wrong, in the buyer's words, not by the reason they ticked. Give each group a count and the line numbers, so I can check
2. Put anything unclear in "can't tell". Don't force it
3. For the biggest group, show me the exact place on my page that caused it, or what's missing
4. Suggest ONE change to the page, photo, size chart or packing. Say what I should see in the returns if you're right

If there are fewer than 20 lines, say that it's too few to be sure. Don't work out money, and don't guess what other stores see.
```

## How to tell it worked

- The line numbers match when you check them.
- You changed one thing, not five.
- You have a date and a number to compare with.

An example written by Automation Squad, not a real result:

```text
31 lines, 400 orders.

- Smaller than expected: 14 (lines 2, 3, 7, 9, 11, 12, 15, 18, 20, 22, 25, 27, 29, 30)
- Color looked different: 6 (lines 1, 5, 13, 19, 24, 31)
- Arrived damaged: 4 (lines 6, 10, 17, 28)
- Can't tell: 7 (lines 4, 8, 14, 16, 21, 23, 26)

On your page: the size is only in the last line, in centimeters, and no photo shows a hand or a phone.

One change: make the second photo the bag next to a 15-inch laptop, with inches on it.
If that's right: fewer "smaller than expected" next month. Color and damage should stay the same.
```

## If you get stuck

Numbers don't add up? Ask for the line numbers of one group and count them. If it's wrong, send 20 lines at a time.

## More, when you need it

### What usually causes it?

Baymard's shoppers named the same few: it wasn't as described, the size or fit was wrong, or it looked different from the photo. It also found that 58% of clothing sites leave needed measurements out of the size chart.

### Look at the whole store once a week

Ten minutes on Monday. Copy the totals from your store; don't ask AI to add them up.

```text
Here are my store's totals for this week, last week and the same week last year, if I have it: visits, orders, sales, ad spend, refunds, returns, messages. [paste]
Things that changed: [sale, price change, new ad, out of stock, holiday]
In under 120 words: what moved most, two possible reasons for each (label them as guesses), and the one number to look up next to tell them apart. If a change is small or the numbers are tiny, say it may be nothing. End with one job for this week.
```

### Should I make returns harder?

You can set your own terms, within the law where you sell. But a hidden policy costs you the sale before the return ever happens. Say the days, who pays and how to start, on one page.

### Can I get daily sales sent to me?

Yes, with plain automation. See [daily sales](https://automationsquad.ai/tasks/ecommerce/#sales).

## Sources

- Baymard: why shoppers send things back: https://baymard.com/blog/ux-tips-reduce-ecommerce-return-rates

This course was written with AI help, using Claude, which Anthropic makes. The facts come from Shopify, Google, OpenAI, Etsy, the FTC and the other sources listed at the end of each lesson. The prompts and examples are ours, the stores in them are invented, and the prompts have not been run. It isn't legal or tax advice.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from Shopify, Google, OpenAI, Etsy, the FTC and the other sources listed at the end of each lesson. The prompts and examples are ours, the stores in them are invented, and the prompts have not been run. It isn't legal or tax advice. Facts checked December 31, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-ecommerce/cut-returns/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

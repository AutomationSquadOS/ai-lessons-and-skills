# What you earn on one copy

**Lesson page:** [automationsquad.ai/learn/ai-for-publishers/book-royalties/](https://automationsquad.ai/learn/ai-for-publishers/book-royalties/)  
**Course:** [AI for publishers and self-publishers](../README.md), lesson 8

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to pick a price, and know how many copies pay back what you spent.

**Have ready:** your page count, and what the book has cost you so far.

## A penny can cost you a dollar

Amazon takes its part, then the printing comes off yours. On a US paperback you get 60% at $9.99 and up, but only 50% at $9.98 and below. So on the same book, one cent more pays about a dollar more. Check where the steps are before you pick a price.

|  | You get | Then comes off |
| --- | --- | --- |
| Paperback, $9.99 or more | 60% | Printing |
| Paperback, $9.98 or less | 50% | Printing |
| Paperback in other shops | 40% | Printing |
| Ebook, $2.99 to $12.99 | 70% | 15 cents for each MB, before the 70% |
| Ebook, any other price | 35% | Nothing |

## Steps

1. **Put in your price and pages.** The calculator is [on this page](https://automationsquad.ai/learn/ai-for-publishers/book-royalties/#tool).
2. **Look at ten books like yours.** Write down their prices. Yours should sit among them.
3. **Send the request below.** With your ten prices. It doesn't know the market today.
4. **Fill in the [book budget](https://automationsquad.ai/learn-files/ai-for-publishers/book-budget.csv).** Editor, cover, ads. It shows when you're even.

## Prompt: Pick a price with me

Do the sums in the calculator first. Bring the results.

```text
Help me pick a price for my book. I've done the sums, so don't recalculate. Help me think.

Book: [kind, pages, for whom]
Ten books like mine, with format, pages and price, looked up today:
[list]
My results from a calculator: at [price] I earn [amount] a copy. At [price] I earn [amount]
I've spent: [amount]
What I want most: [readers, money, clients who find me through the book]

1. Where do most of my ten sit? Which ones are odd, and why might that be?
2. Give me two prices that fit, one for each format, and who each would scare off
3. What changes if the book is there to bring me clients, not royalties?
4. What would you try first, for how long, and what number would tell me to change it?
5. What did I forget to count? Ask me

Don't guess how many I'll sell. Don't use prices I didn't give you.
```

## How to tell it worked

- You know what one copy pays.
- You know how many copies make you even.
- Your price sits among books like yours.

An example written by Automation Squad, not a real result:

```text
WHERE THEY SIT
Seven of your ten are between $14.99 and $16.99. The $7.99 one has 90 pages.

TRY FIRST
Paperback $15.99, ebook $5.99, for three months. Change it if many people look and few buy.

IF IT BRINGS CLIENTS
Then a cheap ebook may be worth more than the royalty. One client pays for how many copies?

DID YOU COUNT
The copies you'll give away?
```

## If you get stuck

The number of copies is frightening? Most books sell slowly. Spend less before the launch, not after.

## More, when you need it

### What does a page cost to print?

On Amazon.com a black-and-white paperback up to 6 x 9 costs $2.30 up to 110 pages, and above that $1.00 plus 1.2 cents a page. Color costs a lot more: 6.5 cents a page for the good kind.

### Why does my ebook only get 35%?

Its price is outside $2.99 to $12.99, or it's less than 20% cheaper than your print book, or most of it is old text that belongs to everybody. Before July 7, 2026 the top was $9.99. Books that were already out don't switch by themselves, so look at yours.

### And Kindle Unlimited?

It pays for pages read, from a pot that changes every month. You have to give Amazon the ebook alone. Our calculator leaves it out.

### What do publishers pay authors?

It's in the contract, and it's a share of the cover price or of what the publisher gets. Those two are very different. Ask which.

## Sources

- Amazon KDP: paperback royalties: https://kdp.amazon.com/en_US/help/topic/G201834330
- Amazon KDP: printing costs: https://kdp.amazon.com/en_US/help/topic/G201834340
- Amazon KDP: ebook prices, with the change of July 2026: https://kdp.amazon.com/en_US/help/topic/G200634560
- Amazon KDP: ebook royalties and delivery: https://kdp.amazon.com/en_US/help/topic/G200634500

This course was written with AI help, using Claude, which Anthropic makes. The facts come from Amazon, Bowker, the US Copyright Office, the Authors Guild, BookNet Canada, Jane Friedman and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, every book in the examples is invented, and the prompts have not been run. It isn't legal advice.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from Amazon, Bowker, the US Copyright Office, the Authors Guild, BookNet Canada, Jane Friedman and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, every book in the examples is invented, and the prompts have not been run. It isn't legal advice. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-publishers/book-royalties/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

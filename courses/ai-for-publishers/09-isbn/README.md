# What an ISBN costs, and if you need one

**Lesson page:** [automationsquad.ai/learn/ai-for-publishers/isbn/](https://automationsquad.ai/learn/ai-for-publishers/isbn/)  
**Course:** [AI for publishers and self-publishers](../README.md), lesson 9

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to decide between a free ISBN and your own.

**Have ready:** a list of formats and shops you want.

## One costs $125. Ten cost $295

An ISBN is the number shops use to order your book. In the US they come from Bowker. Amazon gives you one for free, but it only works on Amazon, and the book says "Independently published" instead of your press. An ebook on Kindle doesn't need one.

| You want | Get |
| --- | --- |
| Only a Kindle ebook | None. Amazon doesn't ask for one |
| A paperback, only on Amazon | The free one is fine |
| Paperback in bookshops too | Your own |
| Paperback and hardcover | Two. Each format needs its own |
| Your press's name on it | Your own, in that name |
| More than one book | Ten. Three single ones already cost more |

## Steps

1. **Count your formats.** Paperback, hardcover, ebook, audio. Each is one.
2. **Pick your press name first.** The name is tied to the number. Amazon checks it letter by letter.
3. **Not sure? Send the request below.** It asks you five things.
4. **Buy from [Bowker](https://www.myidentifiers.com/), or your own country's agency.** In Canada they're free for publishers there. Skip anybody who resells single numbers.
5. **Write down which number went where.** You can't use one twice.

## Prompt: Do I need my own ISBN?

No private details needed.

```text
Help me decide about ISBNs. Ask me one question at a time and wait.

What I know: I live in [country]. My book is a [kind]. I want it as [paperback, hardcover, ebook, audio].

Ask about: where I want to sell it, whether shops and libraries matter to me, whether I want my own press name, how many more books I plan, and what I can spend.

Then tell me:
1. Free or my own, for each format, with the reason in one line
2. How many I need now, and how many in two years
3. What I can't undo later
4. What to look up on the official page before I pay, because prices change

Rules: don't sell me anything I don't need. If a free one does the job, say so. Don't make up a number that looks like an ISBN.
```

## How to tell it worked

- You know how many you need.
- The press name is spelled the same everywhere.
- You bought from the official agency.

An example written by Automation Squad, not a real result:

```text
PAPERBACK: your own. You want the shop in your town to order it.
EBOOK: none for now. You're only on Kindle.

HOW MANY
One today. But you said there's a second book and maybe a hardcover. That's three. Ten cost less than three single ones.

CAN'T UNDO
The free one. If you leave Amazon later, the book needs a new number, and its old one stays on old copies.
```

## If you get stuck

Only want to see your book in print once? Take the free one. You can do it properly with the next.

## More, when you need it

### Is an ISBN the same as a copyright?

No. It's a stock number. It proves nothing about who owns the words. That's the [copyright page](https://automationsquad.ai/learn/ai-for-publishers/copyright-page/).

### Do I need a new one for a second edition?

Yes, if a lot changed. Fixing typos doesn't count. A new format always does.

### Do I need to buy the barcode too?

Bowker will offer you one. Amazon puts one on for free. Many printers and cover tools make it from the number, so ask before you pay.

## Sources

- Bowker: US ISBN prices: https://www.myidentifiers.com/
- Amazon KDP: ISBNs and imprints: https://kdp.amazon.com/en_US/help/topic/G201834170
- Library and Archives Canada: about ISBNs: https://www.canada.ca/en/library-archives/services/publishers/isbn/about.html
- IngramSpark: ISBNs for self-publishers: https://www.ingramspark.com/blog/isbns-for-self-publishers-what-you-need-to-know

This course was written with AI help, using Claude, which Anthropic makes. The facts come from Amazon, Bowker, the US Copyright Office, the Authors Guild, BookNet Canada, Jane Friedman and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, every book in the examples is invented, and the prompts have not been run. It isn't legal advice.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from Amazon, Bowker, the US Copyright Office, the Authors Guild, BookNet Canada, Jane Friedman and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, every book in the examples is invented, and the prompts have not been run. It isn't legal advice. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-publishers/isbn/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

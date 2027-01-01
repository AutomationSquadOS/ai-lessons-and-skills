# Book cover size, down to the spine

**Lesson page:** [automationsquad.ai/learn/ai-for-publishers/book-cover-size/](https://automationsquad.ai/learn/ai-for-publishers/book-cover-size/)  
**Course:** [AI for publishers and self-publishers](../README.md), lesson 7

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to give your designer the exact size, the first time.

**Have ready:** your page count, after the last edit.

## You can't size the cover before the book is done

A paperback cover is one wide picture: back, spine, front. The spine depends on how many pages you have and how thick the paper is. So finish the inside first. Then it's only math.

| What | Size |
| --- | --- |
| Most common paperback in the US | 6 x 9 inches |
| Kindle cover | 1,600 wide x 2,560 high, in pixels |
| Extra around a printed cover (bleed) | 0.125 inches on each outside edge |
| Words on the spine | Only with more than 79 pages |
| Sharp enough to print | 300 dots an inch |

## Steps

1. **Get the final page count.** From the finished file, blank pages too.
2. **Use the calculator.** It's [on this page](https://automationsquad.ai/learn/ai-for-publishers/book-cover-size/#tool).
3. **Fill in the [cover brief](https://automationsquad.ai/learn-files/ai-for-publishers/cover-brief.md).** Size, mood, three covers you like, and what it must not look like.
4. **Send the request below.** It tests the cover at stamp size.
5. **Order one printed copy before you launch.** Screens lie about color.

## Prompt: Test my cover like a shopper

Upload your cover at the size of a stamp, about 160 pixels wide.

```text
I've attached my book cover, very small, the way people see it in a store list. Don't be polite.

Kind of book: [genre or topic]
Reader: [one person]

1. Before you read my notes: what kind of book is it? What would it cost? Who is it for?
2. Which words can you read at this size? Which can't you?
3. What do you see first? Is that the thing that sells it?
4. Does anything look like a mistake: letters that aren't letters, an odd hand, a cut-off word?
5. What's the one change that helps most at this size?
6. Write three questions I can ask five real readers, with no hint of what I hope

Don't say it looks great. Don't design a new one. If you can't see something, say so.
```

## How to tell it worked

- The title reads at stamp size.
- People guess the right kind of book.
- The spine matches your page count.

An example written by Automation Squad, not a real result:

```text
WHAT KIND OF BOOK?
A cookbook. You said it's a mystery. That's the soup bowl.

I CAN READ
"FERRY". Not "The Last", and not your name.

ONE CHANGE
Make the boat big and the bowl go away.

ASK FIVE READERS
"What happens in this book, do you think?"
```

## If you get stuck

Amazon says the file is the wrong size? Nine times out of ten the page count changed after the cover was made. Put the new number in the calculator.

## More, when you need it

### White or cream paper?

Cream is easier on the eyes and a bit thicker, so novels often use it. White suits pictures, charts and workbooks. The choice changes the spine.

### Do I need a barcode?

Not for Amazon. If you don't add one, it puts one on the back. Leave that corner empty.

### Can I use an AI picture?

Amazon allows it, and wants to be told. You can't register the picture itself as yours, and some readers don't like it. If you run a press, ask the author first.

### Is this right for IngramSpark and others?

No. Other printers use other paper. The idea is the same, but get the spine from their own calculator.

## Sources

- Amazon KDP: paperback cover, spine and bleed: https://kdp.amazon.com/en_US/help/topic/G201953020
- Amazon KDP: Kindle cover size: https://kdp.amazon.com/en_US/help/topic/G200645690
- Amazon KDP: trim sizes: https://kdp.amazon.com/en_US/help/topic/G201834180

This course was written with AI help, using Claude, which Anthropic makes. The facts come from Amazon, Bowker, the US Copyright Office, the Authors Guild, BookNet Canada, Jane Friedman and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, every book in the examples is invented, and the prompts have not been run. It isn't legal advice.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from Amazon, Bowker, the US Copyright Office, the Authors Guild, BookNet Canada, Jane Friedman and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, every book in the examples is invented, and the prompts have not been run. It isn't legal advice. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-publishers/book-cover-size/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

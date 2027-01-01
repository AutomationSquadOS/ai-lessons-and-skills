# Records without the feed sack

**Lesson page:** [automationsquad.ai/learn/ai-for-agriculture/spray-records/](https://automationsquad.ai/learn/ai-for-agriculture/spray-records/)  
**Course:** [AI for agriculture](../README.md), lesson 6

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to turn a voice note into a clean record the same day.

**Have ready:** your last spray, the label and two minutes.

## Say it in the truck. File it at lunch.

In the US, private applicators must write down each restricted use pesticide they apply, within 14 days, and keep the record for two years. Your state may ask for more. Nobody remembers the wind speed in December. Say it out loud when you climb down.

## Steps

1. **Record a voice memo.** Read the product name and EPA number straight off the jug.
2. **Turn it into text.** Most phones do this for you.
3. **Send the request below.** It sorts your words and shows what's missing.
4. **Check each line against the label.** Numbers first. Voice typing mixes up 15 and 50.
5. **Paste it in the [spray record](https://automationsquad.ai/learn-files/ai-for-agriculture/spray-record.csv).** The sheet is the record. The chat isn't.

## Prompt: Turn my voice note into a record

It sorts. It never fills a gap.

```text
Turn this voice note into one row for my spray record: [paste the text]

Columns, in this order: date, product or brand name, EPA registration number, total amount applied, where, crop or site, size of area, certified applicator's name, certificate number, wind, notes.

Rules:
- Use only what I said. If something isn't there, write MISSING
- Copy numbers exactly. If one sounds wrong or could be heard two ways, such as 15 and 50, write CHECK next to it
- Don't work out a rate or say if it was the right amount
- Put [NAME] and [CERT NO.] as blanks. I'll write those in myself

Then list everything marked MISSING or CHECK as questions I can answer from the jug or my notebook.
```

## How to tell it worked

- Every box is filled or says MISSING.
- You checked the numbers with the label in your hand.
- It's saved somewhere that isn't a chat.

An example written by Automation Squad, not a real result:

```text
| Date | Product | EPA no. | Total | Where | Crop | Area |
| May 14 | [as you said it] | MISSING | 15 gal CHECK | North field | Sweet corn | 3 acres |

Applicator: [NAME]   Certificate: [CERT NO.]
Wind: "light, from the west"

Questions:
1. What's the EPA registration number? It's on the front of the label
2. Was it 15 or 50 gallons?
3. Do you want a wind speed? You only said "light"
```

## If you get stuck

Forgot to record one? Write down what you know today, and mark which parts are from memory. Don't let AI fill in the rest.

## More, when you need it

### What are the nine things?

Product name, EPA registration number, total amount, date, place, crop or site, size of the area, the certified applicator's name and their certificate number. That's the USDA list for restricted use products.

### Do I need it for everything I spray?

The federal rule is about restricted use pesticides. Some states want more, and a buyer or an organic certifier may too. Writing them all down the same way is easier than remembering which is which.

### Who can ask to see them?

USDA and your state's pesticide people can. So can a health worker who's treating somebody who may have been exposed, and in an emergency they get it at once. That's the best reason to keep it where anyone can find it.

### Can I do animals the same way?

Yes, for what you did and when: moved, weighed, treated, by whom. Copy the product and the wait time from the label or the vet's note yourself.

## Sources

- USDA: pesticide records: https://www.ams.usda.gov/rules-regulations/pesticide-records
- USDA: understanding federal pesticide recordkeeping: https://www.ams.usda.gov/node/37905

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the USDA, Purdue, Cornell, UC Davis, the University of Illinois and the other sources listed at the end of each lesson. The prompts and examples are ours, the farms and numbers in them are invented, and the prompts have not been run. It isn't agronomy, veterinary, legal or financial advice.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the USDA, Purdue, Cornell, UC Davis, the University of Illinois and the other sources listed at the end of each lesson. The prompts and examples are ours, the farms and numbers in them are invented, and the prompts have not been run. It isn't agronomy, veterinary, legal or financial advice. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-agriculture/spray-records/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

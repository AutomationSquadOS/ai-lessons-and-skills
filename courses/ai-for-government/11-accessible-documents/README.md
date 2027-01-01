# Documents everyone can read

**Lesson page:** [automationsquad.ai/learn/ai-for-government/accessible-documents/](https://automationsquad.ai/learn/ai-for-government/accessible-documents/)  
**Course:** [AI for government](../README.md), lesson 11

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to post a file that works with a screen reader, and know your deadline.

**Have ready:** one PDF you posted this month.

## April 26, 2027 or April 26, 2028

That's when US state and local governments have to meet the web accessibility rule. It's 2027 if 50,000 people or more live there. Smaller places and special districts have until 2028. New files you post after your date have to work for everybody. So the cheapest fix is to stop making bad ones today.

| What it is | Does it have to work? |
| --- | --- |
| A form to apply for something | Yes, old or new |
| An agenda posted after your date | Yes |
| An old PDF nobody needs for a service | Usually excused, if it was up before your date and you leave it alone |
| An old PDF you change | Yes, once you change it |
| Someone asks for one they can't read | Help that person, whatever the rule excuses |

## Steps

1. **Open your last PDF and try to select a word.** You can't? It's a picture of a page. A screen reader gets nothing.
2. **Go back to the Word or Google file.** Use real headings, real lists and links that say where they go.
3. **Send the request below.** It writes picture descriptions and finds the trouble spots.
4. **Run the checker in your software.** Word has one under Review. Acrobat Pro has one too.
5. **List your forms.** Fix the one people use most first.

## Prompt: Find what a screen reader would trip on

For files that are public anyway.

```text
I'm getting a public document from a [town, county] office ready to post. People who are blind or have low vision will use it with a screen reader. Here it is: [attach or paste]

1. List the headings in order with a level (1, 2, 3). Mark lines that look like headings only because they're bold, and levels that are skipped
2. For each picture, chart or map: write a description under 30 words that says what it tells people, not how it looks. For a chart, give the main point and say the numbers must be in the text too. If it's only decoration, write DECORATION. If you can't read it, write CAN'T READ
3. Find places where color is the only clue, such as "items in red"
4. Find links that say "click here" and write better words
5. Find tables used only for layout, tables with no header row, and merged cells
6. List what you can't see from here, such as reading order, tags or contrast, so I check them with a real tool

Don't say it meets any standard. You can't test that. Don't change names, dates or amounts.
```

## How to tell it worked

- You can select the words in the PDF.
- Each picture has a description or is marked as decoration.
- The checker in your software has no errors left.

An example written by Automation Squad, not a real result:

```text
Headings: "AGENDA" is level 1. "Old business" is only bold, so make it a real heading, level 2.

Map, page 3: "Elm Street is closed between 2nd and 4th. Drivers go around by Oak Street." Write the same thing in the text.

Town seal: DECORATION

Color only: "Streets in red will be closed." Name the streets.

Link: "click here" could be "Read the full budget (PDF)".

Check with a tool: the reading order on page 2, which has two columns.
```

## If you get stuck

Hundreds of old PDFs? Don't fix them all. Ask which ones people need to get a service, and start there.

## More, when you need it

### What's the standard called?

WCAG 2.1, Level AA. It's a list of checks for websites, apps and documents. Put those words in your next website [RFP](https://automationsquad.ai/learn/ai-for-government/rfp-template/), and ask for proof.

### Didn't the deadline already pass?

The first one was April 24, 2026. Four days before it, the Justice Department moved both dates back about a year. If you get money from the federal health department, its own rule moved too: May 11, 2027 with 15 or more employees, and May 10, 2028 with fewer.

### Can a widget on the website fix it?

Be careful. A button that changes colors and text size doesn't fix a scanned PDF or a form without labels. Fix the page itself.

### Can AI fix the PDF for me?

It can write the descriptions and plan the headings. Then a person puts them in and tests them. Best of all, ask somebody who uses a screen reader to try one form.

## Sources

- Federal Register: new compliance dates, April 2026: https://www.federalregister.gov/documents/2026/04/20/2026-07663/extension-of-compliance-dates-for-nondiscrimination-on-the-basis-of-disability-accessibility-of-web
- ADA.gov: the web rule, explained: https://www.ada.gov/resources/2024-03-08-web-rule/
- Connecticut: what's excused and what isn't: https://portal.ct.gov/accessibility/knowledge-base/articles/compliance-requirements/accessibility-exceptions
- US health department: its own new dates: https://www.hhs.gov/press-room/hhs-extends-mobile-and-web-accessibility-deadline.html

This course was written with AI help, using Claude, which Anthropic makes. The facts come from US federal rules, state agencies, the University of North Carolina's School of Government, Harvard's procurement guides, national surveys and the other sources listed at the end of each lesson. The prompts and examples are ours, the towns and numbers in them are invented, and the prompts have not been run. It isn't legal, tax or procurement advice. Your state's law comes first, and your attorney knows it.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from US federal rules, state agencies, the University of North Carolina's School of Government, Harvard's procurement guides, national surveys and the other sources listed at the end of each lesson. The prompts and examples are ours, the towns and numbers in them are invented, and the prompts have not been run. It isn't legal, tax or procurement advice. Your state's law comes first, and your attorney knows it. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-government/accessible-documents/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

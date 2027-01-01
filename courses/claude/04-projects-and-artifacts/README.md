# Projects, files and artifacts

**Lesson page:** [automationsquad.ai/learn/claude/projects-and-artifacts/](https://automationsquad.ai/learn/claude/projects-and-artifacts/)  
**Course:** [Claude](../README.md), lesson 4

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to stop explaining the same job, and get finished files back.

**Have ready:** one job you do every week, and one or two good past results. The Free plan allows five Projects.

## Three words to know

- **Project:** a place that keeps the files, instructions and chats for one job. Every chat inside starts with that background
- **File:** something you give Claude, up to 20 in a chat
- **Artifact:** a finished piece that opens beside the chat, such as a document, slides, a chart or a small calculator

## Steps

1. **Create the Project.** Open **Projects**, then **New project**. See a **Project coordinator** switch? Turn it off for the simple kind described here.
2. **Add instructions.** Click **Set project instructions** and paste the text below. Claude can't see the Project's name or description, so put nothing important there.
3. **Add your files.** Click **+** beside the project knowledge. Start with one price list, template or good example.
4. **Start a chat inside the Project.** Ask for one real piece of work. If it ignores your file, check that the chat is inside the Project.
5. **Turn the answer into a file.** Say "Make this an artifact". Documents export to Word, PDF or Google Docs. Slides export to PowerPoint, PDF or Google Slides.

## Prompt: Write your Project instructions

A sample for quotes. Change the job and the rules to yours, then paste it into the Project.

```text
This project is for: quotes for my [type] business.
Always use the prices in the attached price list. Never make up a price.
Write in short sentences, in a friendly tone. Use US dollars.
Every quote needs: the customer's name, what is included, what is not, the total, and how long the price is good for.
If you are missing something, ask before you write.
```

## How to tell it worked

- A new chat in the Project knows your rules without being told.
- Every price in the quote matches your file.
- When something was missing, Claude asked.

An example written by Automation Squad, not a real result:

```text
Quote for Lee Morgan
Fence repair, 40 feet, cedar
Included: materials, labor, haul-away
Not included: painting
Total: $1,450
Good until: [date missing. How long should this price hold?]
```

## If you get stuck

No artifact appears? Turn on **Create and edit files** in **Settings**, **Capabilities**, then say "Make this an artifact".

## More, when you need it

### How big can files be?

If a chart in a Word file matters, save the file as a PDF first.

| Limit | In a chat | In a classic Project |
| --- | --- | --- |
| Size of one file | 500 MB | 30 MB |
| Number of files | 20 | 2,000 kept in their original format |
| PDF with 100 pages or fewer | Reads text, charts and pictures | Can read pictures in some PDFs |
| PDF with 101 to 1,000 pages | Reads the text only | Not stated |
| Word and other documents | Text only. Pictures inside are ignored | Text only |

### What catches people out?

- **Chats don't read each other.** The Project builds its own memory, but put key facts in a file or the instructions
- **Deleting is permanent.** It removes the chats, files and instructions. Archive it if you may want it back
- **Sharing needs a Team or Enterprise plan**

### Can I make a small tool?

Yes. Ask in plain words, and it runs in the page. For a tracker or a budget with formulas, ask for a spreadsheet (see the next question).

```text
Make a small calculator as an artifact.
It works out my delivery fee: $8 plus $1.50 a mile, with a $60 maximum.
One box for miles, one result in large type.
If the box is empty or not a number, show a short message.
Then give me three test cases with the right answers so I can check it.
```

### Can Claude make a real spreadsheet?

Yes, on every plan since December 17, 2026. Claude Sheets makes a spreadsheet with tabs and working formulas, and you can edit it yourself afterwards. Check the totals against a few rows you add up by hand.

```text
Make a spreadsheet to track my monthly spending.
Tab 1: a list with date, shop, category and amount.
Tab 2: a summary by category, with formulas that read tab 1.
Add five made-up rows so I can see it work, and mark them as examples.
Then tell me which cells hold formulas, so I don't type over them.
```

### Where do I find what I made?

Open **Your library** in the sidebar. It keeps your chats and artifacts in one place, on the web and in Claude Desktop, for Free, Pro, Max and Ultra. The phone apps, and Team and Enterprise accounts, still show **Artifacts** there.

### Who can see my artifacts?

They start private. Change the sharing settings on the web or in Claude Desktop, since the phone apps can't do it. Don't type private details into an artifact made by a stranger. Its owner may be able to see them.

### Project, artifact or skill?

A Project holds background for one job or client. An artifact is a finished thing. A [skill](https://automationsquad.ai/learn/claude/claude-skills/) is a method Claude can use in any chat.

## Sources

- Anthropic: What are Projects?: https://support.claude.com/en/articles/9517075-what-are-projects
- Anthropic: Create and manage Projects: https://support.claude.com/en/articles/9519177-how-can-i-create-and-manage-projects
- Anthropic: What are artifacts?: https://support.claude.com/en/articles/17153992-what-are-artifacts-and-how-do-i-use-them
- Anthropic: Upload files: https://support.claude.com/en/articles/8241126-upload-files-to-claude
- Anthropic: Claude Sheets: https://claude.com/changelog/claude-sheets-is-generally-available
- Anthropic: Your library: https://claude.com/changelog/your-library

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. Facts checked December 25, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/claude/projects-and-artifacts/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

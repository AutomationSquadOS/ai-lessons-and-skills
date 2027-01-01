# Claude Docs, Sheets and Whiteboards

**Lesson page:** [automationsquad.ai/learn/claude/docs-and-sheets/](https://automationsquad.ai/learn/claude/docs-and-sheets/)  
**Course:** [Claude](../README.md), lesson 5

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to get a real document, spreadsheet or board that you and Claude both edit.

**Have ready:** a Claude account on any plan, and notes or numbers you already have. Sheets and Whiteboards are still reaching accounts, so you may not see them yet.

## Which one to ask for

All three are artifacts, so they stay in your account and you can come back to them. Say the word and Claude makes that kind.

| Ask for | Good for | Take it out as |
| --- | --- | --- |
| **A doc** | Plans, letters, reports, guides | Word, PDF, Google Docs, Markdown |
| **A sheet** | Trackers, budgets, forecasts | Excel, CSV, Google Sheets |
| **A whiteboard** | Options, steps, messy ideas | PNG picture, Miro, Lucid |

## Steps

1. **Say what it is for and who reads it.** "A two-page plan for my staff" beats "a plan". Name the file Claude should use.
2. **Answer its questions.** Claude asks a few before it starts a doc. Skip one and it may guess.
3. **Click in and type.** It saves by itself. You don't have to ask Claude for small changes.
4. **Send Claude a comment.** In a doc, select the words, write a comment and mention **@Claude**. It makes the change and says why.
5. **Export it.** In a doc or on a board, click **Share**, then **Export**. A sheet downloads as Excel or CSV.

## Prompt: Turn rough notes into a one-page doc

Works best with your own notes, even ugly ones.

```text
Make a doc from the notes below.
It is for: [who will read it].
They need to decide: [the decision].
One page. Start with the answer, then the reasons, then what happens next with a name and date for each step.
Use only my notes. Where something is missing, write [missing] and leave me a comment about it.

Notes:
[paste them here]
```

## How to tell it worked

- Every fact in the doc is in your notes.
- Gaps show as [missing], not as a guess.
- You changed a word yourself and it stayed changed.

An example written by Automation Squad, not a real result:

```text
Decision: open on Sundays from March, for a three-month trial.
Why: Saturday lines run past 30 minutes, and two staff asked for Sunday hours.
Next: Dana prices the extra shifts by [missing].
```

## If you get stuck

Got plain text in the chat? Say "Make this a doc", or type /docs before your request.

## More, when you need it

### How do I ask for a spreadsheet that works?

Tell it what one row is and which numbers you type. The formulas stay in the cells, so you can click one and check it.

```text
Make a sheet to track my [jobs].
One row for each [job]: customer, date, price, cost, paid or not.
Make "paid" a checkbox.
Second tab: profit by month and the total still unpaid, with formulas that read the first tab.
Color a row red when it is over 30 days old and not paid.
Add three rows marked EXAMPLE so I can test it.
```

### Can I edit a sheet without the chat?

- Type **=** and describe the sum in plain words, then choose **Write this formula**
- On a cell with an error, choose **Fix with Claude**. You keep or discard the fix
- Under conditional formatting, type a rule such as "red if over budget"
- Right-click a cell and choose **View history** to see who changed it

### What is a whiteboard good for?

The stage before you know the answer. Talk through a plan and Claude sorts it into groups, steps and arrows. Then ask it to turn the board into a doc or slides. A board on the Free plan stays private.

```text
Start a whiteboard about this decision: [the decision].
Make one group for each option, with its cost, its upside and what could go wrong.
Add a group called "What we don't know yet".
Draw an arrow between things that depend on each other.
Don't pick a winner. Ask me two questions that would settle it.
```

### Claude Sheets or Claude in Excel?

Use Claude Sheets for something new. If the file has to stay in Excel or Google Sheets, use the [add-in](https://automationsquad.ai/learn/claude/connect-your-apps/) there. Claude Sheets can't run macros, VBA or Power Query, so leave files that need those where they are.

### How do I undo what Claude did?

In a sheet, a small card appears when Claude finishes. **Undo** on that card takes back only that change, and it goes away soon after you start working again. After that, open **Version history**. Restoring an old version also removes everything done since.

### What can't they do yet?

- **Docs:** charts don't refresh by themselves. Ask Claude to pull the newest numbers
- **Sheets:** no PDF export and no print layout
- **Whiteboards:** you can add pictures, but you can't open a board from a file

### What should I know before I delete one?

Deleting a doc is permanent. There is no trash, and everyone you shared it with loses it too. Export a copy first.

### Can other people work on it?

Yes, on a paid plan you can invite them. On the Free plan you can only give out a view link to a doc or sheet. [How to share from Claude](https://automationsquad.ai/learn/claude/share-chats-and-artifacts/) covers who sees what.

## Sources

- Anthropic: Get started with Claude Docs: https://support.claude.com/en/articles/16923645-get-started-with-claude-docs
- Anthropic: Get started with Claude Sheets: https://support.claude.com/en/articles/18324300-get-started-with-claude-sheets
- Anthropic: Get started with Claude Whiteboards: https://support.claude.com/en/articles/18324319-get-started-with-claude-whiteboards
- Anthropic: Share artifacts: https://support.claude.com/en/articles/9547008-share-artifacts

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. Facts checked December 25, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/claude/docs-and-sheets/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

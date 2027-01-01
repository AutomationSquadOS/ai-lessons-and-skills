# Claude Cowork

**Lesson page:** [automationsquad.ai/learn/claude/claude-cowork/](https://automationsquad.ai/learn/claude/claude-cowork/)  
**Course:** [Claude](../README.md), lesson 10

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to hand Claude a whole job with files, and check the result.

**Have ready:** a paid Claude plan, from $20 a month, and a folder with copies of 10 to 20 files.

## What it is for

A plain chat answers you. Cowork plans, opens files, uses apps and returns finished work. Anthropic is merging it into normal chat, so if you see no Cowork option, type the job into a new conversation.

| Job | Verdict | Why |
| --- | --- | --- |
| Receipts to an expense sheet | Good | You can check the count and the total |
| Rename 300 photos by date | Good, on a copy | Easy to see, and hard to undo on originals |
| Turn ten interview notes into themes | Good | Ask for a quote from each note as proof |
| Monday summary of email and calendar | Good, read only | Runs in the cloud, sends nothing |
| Send 200 personal emails | Do it in two parts | Let it draft. You read and send |
| Clean up a full hard drive | Bad | One wrong path can wipe real files |
| Pay bills or run payroll | Bad | Mistakes cost money, and Anthropic advises against sensitive sites |
| Sort patient or client identity files | Bad | Check your legal duties before any AI sees them |
| Copy each new order to a sheet, all day | Wrong tool | A fixed automation is steadier and doesn't use your plan |

## Steps

1. **Install Claude Desktop.** Get it from [claude.com/download](https://claude.com/download). Skip this if your files are all online.
2. **Make a work folder.** Create a new folder and put in copies of only the files for this job. Never connect your whole Documents folder.
3. **Connect the folder and choose Manual.** The permission setting is at the bottom of the message box. In **Manual**, Claude asks before it acts.
4. **Ask for a plan first.** Send the prompt below. If the number of receipts is wrong, stop and ask why.
5. **Say go, and answer its questions.** Say no to anything you don't recognize. One yes to a deletion covers the whole folder until the task ends.
6. **Check three by hand.** Compare the count, the grand total and three receipts. Look at the smudged ones first.

## Prompt: Turn receipts into an expense sheet

The same words work for supplier quotes or survey replies. Change the columns and keep the rules.

```text
Make an expense sheet from the receipts in this folder.

Result: one Excel file with columns for date, shop, what it was for, tax, total and the receipt's file name. Add totals by month.
Rules: Do not move, rename or delete any receipt. If you can't read something, leave the cell empty and list it on a second tab called "Check these". Do not guess.
First: tell me how many receipts you found and show me your plan. Wait for my OK.
At the end: tell me how many receipts are in the sheet and how many need my eyes.
```

## How to tell it worked

- The number of rows matches the number of receipts.
- Three receipts you checked are right.
- Unclear ones sit on the "Check these" tab, not guessed.
- Your original files are untouched.

## If you get stuck

Can't find your files? Open Claude Desktop on that computer and check that the folder is connected. If results are missing from the folder, open the conversation and download them there.

## More, when you need it

### When does it ask first?

Auto is becoming the default on Pro, Max, Ultra and Team, and it doesn't stop at each step. Check the setting before each job.

| What Claude wants to do | In Manual | In Auto |
| --- | --- | --- |
| Use an app tool marked “Needs approval” | Asks you | Goes ahead unless a check flags it |
| Use an app tool marked “Always allow” | Goes ahead | Goes ahead, mostly with no check |
| Use an app tool marked “Always ask” | Asks you | Asks you |
| Delete a file in your connected folder for good | Asks you | Asks you |
| Use a program on your screen for the first time | Asks for each program | Asks for each program |

### What can go wrong?

- **Screen control goes around the folder limit.** When Claude clicks in your programs, it can change files outside the folders you connected
- **Pages and emails can carry hidden orders.** Anthropic says the risk is not zero, even with its defenses
- **One user reported a large loss.** In October 2026 a Windows user said a cleanup job wiped about 275 GB, with edits set to go through automatically. It is one person's report. Work on copies

### Can it run on a schedule?

Yes: hourly, daily, on weekdays or weekly. Do the job once by hand first, then type how often it should run. Open **Scheduled** in the sidebar to edit, pause or delete it.

Scheduled tasks start in Auto, each run starts fresh, and a local folder needs your computer awake.

```text
Every Friday at 3 pm, read this week's emails and calendar events. Give me one page: what I promised, to whom, and by when. Mark anything that looks late. Link each item to its email or event. Read and report only. Do not send, reply, move or delete anything.
```

### Does my computer need to be on?

| The job uses | Computer on, Claude Desktop open? | Works from web or phone? |
| --- | --- | --- |
| Files you uploaded | No | Yes |
| Connected apps such as Gmail or Google Drive | No | Yes |
| A folder on your computer | Yes | Yes, through that computer |
| The browser inside Claude Desktop | Yes | Yes, through that computer |
| Your own Chrome, with Claude's extension | Chrome must be open. The Claude app can be closed | Yes. A phone also needs a linked computer |
| A program on your screen | Yes. Mac and Windows only | Yes, through that computer |
| A schedule, with no local folder | No | Yes |

### Why does it use up my plan faster?

Every step costs something: opening a file, running code, reading a page. Point it at the ten files that matter, split big jobs, and look at **Settings**, **Usage** afterwards. See [plans and limits](https://automationsquad.ai/learn/claude/plans-and-limits/).

### Cowork, Claude Code, Duet or ChatGPT?

Ask what you will hold at the end. A document means Cowork. Something that runs means [Claude Code](https://automationsquad.ai/learn/claude-code/set-up-claude-code/).

| What | Cowork | Claude Code | Duet | ChatGPT |
| --- | --- | --- | --- | --- |
| Best at | Sheets, reports, decks, sorting files | Apps, scripts, websites | Follow-ups and a morning brief | The same kind of office work |
| Who starts | You, or a schedule | You | It messages you | You, or a schedule |
| Files on your computer | Folders you connect | Your project folder | Reads folders you allow on a Mac | Through its desktop app |
| Where it runs | Anthropic's servers | Your computer, or the cloud | The cloud | The cloud, or your computer |

### Something isn't working

| What you see | Likely reason | Try this |
| --- | --- | --- |
| No Cowork option | Your account is merged, incognito is on, or your company turned it off | Leave incognito, then type the job into a new conversation |
| It can't find your files | Claude Desktop is closed, or the folder isn't connected | Open the app on that computer and check the folder |
| Files are missing from the folder | The result was saved with the task in the cloud | Open the conversation, look at its files and download them |
| A scheduled job did nothing | It was waiting for a yes, or your computer was asleep | Open **Scheduled** and read the last run |
| It stops at a “prove you're human” page | The site wants a person | Do that step yourself, or use a connector |
| The limit ran out in one job | Too many files, or a very long conversation | Split the job and start a new conversation |
| You need to share the task with a coworker | Sessions can't be shared | Send the finished file instead |

## Sources

- Anthropic: Get started with Claude Cowork: https://support.claude.com/en/articles/13345190-get-started-with-claude-cowork
- Anthropic: Cowork and chat are one Claude: https://support.claude.com/en/articles/16761823-claude-cowork-and-chat-are-one-claude
- Anthropic: Cowork on web, desktop and mobile: https://support.claude.com/en/articles/15520349-use-claude-cowork-on-web-desktop-and-mobile
- Anthropic: Schedule recurring tasks: https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-claude-cowork
- Anthropic: Use Claude Cowork safely: https://support.claude.com/en/articles/13364135-use-claude-cowork-safely
- Anthropic docs: Cowork safety: https://claude.com/docs/cowork/safety
- Anthropic: Let Claude use your computer: https://support.claude.com/en/articles/14128542-let-claude-use-your-computer-in-cowork
- Anthropic: Projects in Cowork: https://support.claude.com/en/articles/14116274-organize-your-tasks-with-projects-in-cowork
- Anthropic: plans and prices: https://claude.com/pricing
- GitHub: user report of a 275 GB deletion: https://github.com/anthropics/claude-code/issues/106205

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. Facts checked December 25, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/claude/claude-cowork/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

# Connect your apps, Office and browser

**Lesson page:** [automationsquad.ai/learn/claude/connect-your-apps/](https://automationsquad.ai/learn/claude/connect-your-apps/)  
**Course:** [Claude](../README.md), lesson 7

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to let Claude read your calendar, mail and files, with safe limits.

**Have ready:** one app Claude should read. Connectors work on every plan, and add-ins and the browser extension need a paid one.

## Which way in

Use a connector first. Use an add-in when you are working inside a file. Use the browser extension when neither fits.

| Way in | What it does | Plan | Watch for |
| --- | --- | --- | --- |
| Connectors | Search and act in apps you sign in to | All | Some can change things in the app |
| Microsoft 365 connector | Links Claude to your Microsoft account | All | Work accounts need an admin's OK |
| Microsoft add-ins | Work in Excel, PowerPoint, Word and Outlook | Paid | Mac and Windows |
| Google add-ins | Work in Docs, Sheets and Slides | Paid | Still in beta |
| Claude in Chrome | Clicks, types and fills in forms | Paid | Chrome on a computer only |

## Steps

1. **Open the list.** Click **+** in the message box, then **Connectors**, then **Manage connectors**.
2. **Read what it can do.** Some connectors can change things in the app, not only read them. Our [connector list](https://automationsquad.ai/mcp-servers/) marks which ones send, delete or move money.
3. **Click Connect and sign in.** Claude can see only what your own login can see. At work, an owner or admin may have to allow it first.
4. **Ask something you can check.** Try the prompt below, then open your calendar and compare.
5. **Set sending to ask.** Open the app's permissions and set the sending tool to **Always ask**, if your account has that option.

## Prompt: Test a new connection

It only reads, so nothing changes.

```text
Look at my calendar for the next five working days.
List each meeting with the day, time, who is coming and whether I need to prepare.
Then say which day has the longest free block.
Read only. Don't create, move, accept or cancel anything.
If you can't open something, say so. Don't guess.
```

## How to tell it worked

- The list matches your calendar, line by line.
- Nothing in the app changed.
- You know which of its tools can send or edit.

## If you get stuck

If the app is connected but Claude ignores it, name the app in your message: "Use my Google Calendar".

## More, when you need it

### Can I connect two Google accounts?

Yes, since December 16, 2026, in beta on Free, Pro and Max. In **Customize**, open Gmail, Calendar or Drive and choose **Add another account**. After that, name the account in your request, such as "my work calendar", and check which one the answer came from.

### Can Claude save a file into my apps?

Yes, with connectors from Claude's own list whose maker has added it. Claude can send a file to the app or save one from it, and it asks before the first transfer to each app. It is on for Pro, Max and Ultra, and still reaching Free accounts. Team and Enterprise owners have to switch it on.

Google Drive, Gmail and Microsoft 365 are separate. Anthropic says they move files with their own tools, so the limits below may not match.

- It moves files, not whole folders. A chat can take 10 files and 500 MB in total
- It doesn't work in incognito chats or with connectors you added yourself
- Deleting the chat doesn't delete the copy in the app
- If a transfer fails, look in the app before you send it again, so you don't end up with two

```text
Save the document you just made to [app name].
Name it: [Client name] proposal, [date].
First check that this app can take a file from you. If it can't, say so and stop.
Before you save, tell me which account and folder you will use, and wait for my OK.
Afterwards tell me where to find it. If it didn't save, say so.
```

### Is the browser extension safe?

Anthropic says it is still risky even with its safety checks, because Claude acts on live websites. Keep it away from banking and payroll. [Let Claude use a website for you](https://automationsquad.ai/learn/claude/claude-in-chrome/) shows a safe first job.

### Are connected files used for training?

Files Claude reads through a connector are left out of training unless you copy the content into a chat. If you handle health, legal or financial records for clients, check your own rules first.

### What does each add-in need?

- **Microsoft add-ins:** Excel, PowerPoint, Word and Outlook on Mac and Windows, on a paid plan
- **Google add-ins:** Docs, Sheets and Slides, in beta, on a paid plan
- **Microsoft 365 connector:** all plans. Work accounts need an admin's OK

### Can I choose when Claude uses an app?

Yes. Click **+**, then **Connectors**, then **Tool access**. **Auto** lets Claude decide. **On demand** makes it look a tool up only when a job needs it, which leaves more room in a long chat. **Always available** loads them all from the start, and suits one or two apps.

### Can Claude work with QuickBooks?

Yes, in the US on every plan, on the web and in the desktop app. Open **Plugins**, search for QuickBooks and add it. It replaces an older QuickBooks connector that stops in January 2027. It can make changes in your books, so read each one before you approve it, and don't choose **Always allow** for sending or deleting.

```text
Use QuickBooks. List every customer invoice more than 30 days late.
For each: customer, invoice number, amount, days late.
Add a total at the bottom.
Read only. Don't change, send or delete anything in QuickBooks.
Then draft one polite reminder I can send myself.
```

### Can Claude look at my bank accounts?

Yes, in beta in the US on Pro, Max and Ultra. **Personal Finance** connects up to 16 banks through a company called Plaid and can read up to 24 months. It can't move money. Treat its answers as a way to find a charge, not as financial advice, and disconnect the bank when you're done.

### Can Claude sign in to websites for me?

With 1Password, in beta on paid plans, on a Mac with the desktop app and Claude in Chrome. You approve each sign-in in 1Password, and Anthropic says Claude never sees the password. Never type a password into a chat.

### How do I disconnect an app?

Go to claude.ai/customize/connectors/yours and remove it. Then remove Claude in that app's own security settings too.

## Sources

- Anthropic: Connectors: https://support.claude.com/en/articles/11176164-use-connectors-to-extend-claude-s-capabilities
- Anthropic: Connect multiple Google accounts: https://claude.com/changelog/connect-multiple-google-accounts
- Anthropic: Send files to connected apps: https://support.claude.com/en/articles/18534325-send-files-to-connected-apps-and-save-files-from-them
- Anthropic: Tool access: https://support.claude.com/en/articles/13730515-manage-claude-s-tool-access
- Anthropic: QuickBooks: https://support.claude.com/en/articles/18795823-use-intuit-quickbooks-in-claude
- Anthropic: Personal Finance: https://support.claude.com/en/articles/18185620-use-personal-finance-in-claude
- Anthropic: 1Password for Claude: https://support.claude.com/en/articles/15936181-get-started-with-1password-for-claude
- Anthropic: Model training: https://privacy.claude.com/en/articles/10023580-is-my-data-used-for-model-training
- Anthropic: Claude in Chrome: https://support.claude.com/en/articles/12012173-get-started-with-claude-in-chrome
- Connect to Microsoft 365: https://support.claude.com/en/articles/15183774-connect-to-microsoft-365
- Use Claude in Google Docs, Sheets and Slides: https://support.claude.com/en/articles/16951679-use-claude-in-google-docs-sheets-and-slides
- Claude for Excel, PowerPoint and Word: https://claude.com/changelog/claude-for-excel-powerpoint-word-generally-available

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. Facts checked December 25, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/claude/connect-your-apps/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

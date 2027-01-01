# Connect Gmail, Drive and other apps

**Lesson page:** [automationsquad.ai/learn/grok/connect-your-apps/](https://automationsquad.ai/learn/grok/connect-your-apps/)  
**Course:** [Grok](../README.md), lesson 2

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to ask Grok about your own email, files and calendar, and disconnect them when you're done.

**Have ready:** a Grok account and the sign-in for one app. On a Grok Business or Enterprise team, an admin has to add the app first.

## Which apps can you connect?

All Grok users can connect apps, xAI says. A connector lets Grok look things up with your own access, so it sees only what you can already open. Look at the last column first.

| App | What Grok can do | Catch |
| --- | --- | --- |
| Gmail | Search and read | Drafts and sending are extra permissions |
| Google Calendar | Read events and find free time | Changing events is an extra permission |
| Google Drive | Search and read files | Making and trashing files is an extra permission |
| Outlook mail and calendar | Read, write, send and delete | All of that at once. Work or school account |
| OneDrive | Browse files and upload new ones | Grok Business or Enterprise only |
| Notion, Canva, Box, GitHub, Linear, Gamma | Depends on the app | From the catalog |

## Steps

1. **Open the connectors page.** Go to [grok.com/connectors](https://grok.com/connectors) and click **New Connector**.
2. **Pick one app.** Start with the one you search most. Calendar is a safe first choice.
3. **Sign in and read the permission screen.** It comes from Google, Microsoft or the app itself. It lists what Grok may do. Then choose **Allow**, or **Accept** with Microsoft.
4. **Ask something you already know.** Use the prompt below. If Grok gets a known answer wrong, don't trust it with an unknown one.
5. **Decide if it stays.** Used it once? Disconnect it on the same page.

## Prompt: Find what I still owe people

Connect Gmail first. It starts out read-only.

```text
Look through my Gmail from the last 7 days.
List emails where someone asked me for something and I haven't answered.
For each one: who, what they want, the date they need it, and the subject line so I can find it.
Oldest first, ten at most.
Read only. Don't write, send, archive or delete anything.
If you can't search my mail, say so.
```

## How to tell it worked

- You can find each subject line in your inbox.
- It didn't list an email you already answered.
- Your Sent folder has nothing new in it.

## If you get stuck

Grok says it can't find your files? Check that the app is on the connectors page, and that you signed in with the right account.

## More, when you need it

### Does xAI train on my email?

The maker says no. Its pages for Gmail, Calendar, Drive and Outlook also say your data isn't stored. The OneDrive page mentions saved search data, which it deletes when you disconnect. What Grok writes in the chat is still part of your chat. Read [plans and settings](https://automationsquad.ai/learn/grok/getting-started/) for the training switch, and keep client secrets out either way.

### How do I disconnect an app for good?

- Open the connectors page, pick the app and choose **Disconnect**
- For Google, also remove Grok at [myaccount.google.com/permissions](https://myaccount.google.com/permissions)
- For Microsoft, do the same at [myapps.microsoft.com](https://myapps.microsoft.com)

### Should I let Grok send email?

Not at first. Outlook gets the right to send when you connect it, so end each prompt with "Don't send anything". Gmail starts as read-only. An email from a stranger can hide instructions meant for the AI. If Grok can only read, the worst result is a bad answer. If it can send, the worst result goes out in your name.

### What can I ask once Drive is connected?

Name the file or the folder and ask for the source. That keeps Grok from mixing three old versions.

```text
In my Google Drive, find the newest version of [the supplier contract].
Tell me the file name and the date it was last changed.
Then answer from that file only: when does it end, how do I cancel, and what does it cost each month?
Quote the sentence behind each answer. Write "not in the file" if it isn't there.
```

### My app isn't in the list. Now what?

Grok can also use a custom MCP server, a standard plug that many tools offer. Only add an address from the maker of the tool. [What is MCP](https://automationsquad.ai/learn/ai-agents/mcp-servers/) explains it in plain words.

### What about a work account?

On Business and Enterprise, an admin adds the connector for the team, and then each person signs in with their own account. Teams, SharePoint and Salesforce are built in as well. Ask your company before you connect its mail to any AI.

## Sources

- xAI: Connectors in Grok: https://docs.grok.com/grok/connectors
- xAI: Gmail and Google Calendar: https://docs.grok.com/grok/connectors/gmail-google-calendar
- xAI: Google Drive: https://docs.grok.com/grok/connectors/google-drive
- xAI: Outlook: https://docs.grok.com/grok/connectors/outlook
- xAI: OneDrive: https://docs.grok.com/grok/connectors/onedrive

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. Facts checked December 26, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/grok/connect-your-apps/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

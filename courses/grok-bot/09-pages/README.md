# Make a page or a small app

**Lesson page:** [automationsquad.ai/learn/grok-bot/pages/](https://automationsquad.ai/learn/grok-bot/pages/)  
**Course:** [Grok Bot](../README.md), lesson 9

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to turn your bot's work into a page you can share, and keep it up to date by itself.

**Have ready:** a working bot, and a result you look at more than once, such as weekly sales. The desktop app is easiest for this.

## Page or app?

A chat answer scrolls away. A page stays put in the bot's Library, and the bot keeps editing that same page, so a link you sent still works. Choose an app only if other people have to type things in.

|  | Page | App |
| --- | --- | --- |
| For | Reading: reports, dashboards, trackers | Doing: forms, sign-ups, tools |
| Made by | Your bot, in the chat | Grok Build, after your bot passes it on |
| Goes live | Private until you share it | Only when you press publish |
| Address | On pages.grok.bot | You pick the address |

## Steps

1. **Ask for the page.** Say who reads it and what they have to decide. The prompt below does both.
2. **Open the card.** The bot posts it in the chat. Check three numbers against where they came from.
3. **Point at what's wrong.** On the desktop, press **Comment**, click the chart or the line, and type the change. Your comments go with your next message.
4. **Put it on a schedule.** Say "Refresh this page every weekday at 8 AM". That makes a routine.
5. **Share it with the smallest group.** Press **Share** and pick who. **Anyone with the link** needs no sign-in, so keep private numbers off those.

## Prompt: A one-screen page for a small business

Connect the app that holds the numbers first, or attach a file.

```text
Make a page called "[This week at the shop]" for [me and my manager].
It helps us decide [what to reorder and who to call back].
At the top: the one thing that needs a decision today.
Below it:
1. Sales by day for the last 7 days, as a chart
2. The 5 items that will run out first, with how many are left
3. Customers waiting for an answer, oldest first
Under each part write where the number came from and when you read it.
If something is missing, write "not available". Don't estimate.
Leave out phone numbers, addresses and card details.
```

## How to tell it worked

- The first line tells you what to do.
- Three numbers match their source.
- Opening the link in a private window shows only what you meant to share.

## If you get stuck

A picture is missing? Pages only show images the bot made or saved. It can't show one that lives on another website.

## More, when you need it

### Are the numbers live?

They can be, if the page reads a connected app. It first asks the person to choose **Allow live data** or **Keep snapshot**, and uses that person's own connections. So two people may see different numbers. A public link shows the numbers saved with the page.

### Who can open it?

| Choice | Who gets in |
| --- | --- |
| Private to you, or people you invite | You, or the teammates you add |
| Your team | Everyone on the team, after signing in |
| Anyone with the link | Anyone at all, with no sign-in |

### Can a page have buttons?

Yes. A button runs one of the bot's routines or one action in a connected app. Only you, the owner, can press it, and it asks you to confirm each time.

```text
Add a button to this page called "Refresh now".
It runs the routine that updates this page, and nothing else.
Under the button, show the date and time of the last update.
```

### How do I save it as a PDF?

- Open the page on the desktop and press **Share**
- Choose **Open in browser**
- Choose **Download PDF**, then **Save as PDF**

### How do I delete one?

Open the bot's **Library** on the desktop, choose **More actions** beside the page, then **Delete**. It goes for everyone, and the link stops working. Your dashboard lists every page you've shared, under **Grok Bot Pages**.

### When do I need an app?

When visitors fill something in. Say "build an app", or you may get a page. You see a preview first, and Grok Build runs security checks when you publish. If you collect names or emails, you also need a privacy notice, and that part is your job.

```text
Build an app: a sign-up form for [my Saturday bread class].
Fields: name, email, number of people. Nothing else.
Stop taking sign-ups at [12] people and show "Full, join the waiting list".
Only I can see the list.
Show me a preview with made-up names. Don't publish until I say "publish".
```

### Does a page use up my allowance?

The bot's work counts, so every refresh costs something. Once a day is plenty for most pages. [What a job costs](https://automationsquad.ai/learn/grok-bot/cost-and-limits/) shows how to measure it.

## Sources

- Grok Bot: pages: https://docs.grok.com/grok-bot/pages
- Grok Bot: make and share a page: https://docs.grok.com/grok-bot/make-and-share-a-page
- Grok Bot: apps: https://docs.grok.com/grok-bot/apps

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the maker's help pages and named reports, listed at the end of each lesson. On December 27, 2026, Claude ran the prompts in lessons 1, 6, 7 and 8 once in the Grok Bot Mac app, with made-up data. Lessons 2 to 5, 9 and 10 have not been run.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the maker's help pages and named reports, listed at the end of each lesson. On December 27, 2026, Claude ran the prompts in lessons 1, 6, 7 and 8 once in the Grok Bot Mac app, with made-up data. Lessons 2 to 5, 9 and 10 have not been run. Facts checked December 26, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/grok-bot/pages/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

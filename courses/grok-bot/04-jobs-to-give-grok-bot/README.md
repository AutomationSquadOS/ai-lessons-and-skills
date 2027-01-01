# Jobs to give Grok Bot

**Lesson page:** [automationsquad.ai/learn/grok-bot/jobs-to-give-grok-bot/](https://automationsquad.ai/learn/grok-bot/jobs-to-give-grok-bot/)  
**Course:** [Grok Bot](../README.md), lesson 4

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to hand over the right jobs, with words you can copy.

**Have ready:** Grok Bot with Gmail connected. [Set it up here](https://automationsquad.ai/learn/grok-bot/set-up-your-first-bot/).

## Who does what

The bot reads, sorts, checks and drafts. You do the last step. The prompt for each job is on this page.

| Job | Bot hands you | You do |
| --- | --- | --- |
| Chase quiet quotes | A list and drafts | Send |
| Answer a new lead | A draft with two free times | Send and book |
| Draft support replies | Drafts with the rule it used | Send |
| Prepare a refund | A one-page case | Decide and refund |
| List unpaid invoices | A list and reminders | Check, then send |
| Check your website | A list of errors | Fix them |

## Steps

1. **Pick the job that costs you most when you forget it.** Skip any job that takes as long to check as to do.
2. **Copy its prompt and fill in the brackets.** Quotes are first, just below. The other eight fold out under Fixes and details.
3. **Run it once and check every line.** Correct the bot in the same chat until you would use the result.
4. **Writing your own? Give it four parts.** Where to look. What to give back. What never to do. What to do when unsure.

## Prompt: Chase quotes that went quiet

It reads your sent mail and stops at drafts. You press send. In Claude, connect Gmail first.

```text
Look in my Gmail sent mail from the last 45 days for quotes and estimates.
List the ones where the customer has not answered for 7 days or more.
For each: name, what they asked for, amount, date sent, link to the email.
Leave out anyone who said no or asked us to stop.
Then draft a reply in the same thread, under 60 words. Ask one simple question. No discount and no made-up deadline.
Save drafts only. Don't send.
```

## How to tell it worked

- Every quote on the list is real, and the amounts match.
- You would send the drafts with small edits.
- The drafts are in Gmail, and none has gone out.

An example written by Automation Squad, not a real result:

```text
Quiet for 7 days or more: 2
1. Lee Morgan, fence repair, $1,450, sent December 9
2. Oak Street Dental, monthly cleaning, $620, sent December 15

Draft for Lee:
"Hi Lee, I'm checking in on the fence repair quote from December 9. Would you like us to hold a spot for you in January, or has the plan changed?"
```

## If you get stuck

If the bot can't find your quotes, tell it the word you use in the subject line, such as "estimate" or "proposal".

## More, when you need it

### Answer a new lead

Connect Gmail and Google Calendar. You send the reply and book the time.

```text
Every weekday at 9 AM, find new inquiries in Gmail since the last run.
For each: name, job wanted, place, how to reach them, and what is missing.
Check my Google Calendar and find two free one-hour times in the next five working days.
Draft a reply that thanks them, asks for what is missing and offers the two times.
Don't give a price. Don't book anything. Don't send.
If there are no new inquiries, say "No new leads" and stop.
```

### Draft support replies

First fill in the [business facts page](https://automationsquad.ai/learn/grok-bot/jobs-to-give-grok-bot/#files) with your hours, delivery times, return rules and warranty. Without it, the bot has nothing reliable to answer from. Keep injuries, legal threats, card problems and anything about a child for yourself.

```text
Every weekday at 8 AM, read new customer emails in Gmail since the last run.
Use only the file [policy file] to answer.
Sort them: easy question, needs me, angry or urgent.
For each easy question, save a draft reply and note which line of the policy you used.
For the others, write no draft. Tell me who, what they want and how long they have waited.
Never promise a refund, a discount, a date or a repair.
Don't send, archive or delete.
```

### Prepare a refund

The Shopify connection can manage orders, so treat it as able to change things. You decide and press refund.

```text
Customer [name], order [number], wants a refund.
Find the order in Shopify and the messages in Gmail.
Give me one page: what was bought, date, amount paid, delivery date, what the customer says, and what we already offered.
List earlier refunds for the same order, so we don't pay twice.
Quote the line of [refund policy file] that applies. If none fits, say so.
Suggest: full, partial, replace or decline, with one reason.
Don't issue the refund. Don't send. Don't change the order.
```

### List unpaid invoices

Connect QuickBooks and Gmail. Check each line before you send a reminder.

```text
Every Monday, open QuickBooks and list invoices past their due date.
For each: customer, number, amount, days late, last reminder.
Then search Gmail for that customer. Say if they reported a payment, a problem or a dispute.
Draft a friendly reminder only where there is no dispute. Use the exact number and amount.
Show the total owed, and the three oldest first.
Don't send. Don't edit, cancel or mark any invoice as paid.
```

### Check your website

No sign-in needed, because the bot reads your public pages.

```text
Read every public page of [your site], up to 40 pages.
Check: phone, address, hours, prices, staff names, dates in the past, spelling, and links that fail.
Compare them with these correct facts: [paste them].
Make a table: page link, exact words that are wrong, what they should say.
List pages you could not open. Don't guess.
Don't fill in forms, log in or change anything.
```

### Find renewal dates before they cost you

Connect Gmail and Drive. Read the cancel date in the contract yourself before you rely on it.

```text
Search Gmail and the Drive folder [name] for subscriptions, insurance, leases and supplier contracts.
Make a sheet: company, what it is for, price, renewal date, last day to cancel, link to the proof.
Sort by last day to cancel. Mark prices that went up and tools that do the same job.
Write "not found" where the paper doesn't say.
Don't cancel, sign or pay anything.
```

### Find pages on your site worth improving

Connect Google Search Console, a free Google tool that shows which searches lead to your site.

```text
Every Monday, open Google Search Console for [your site].
Compare the last 28 days with the 28 days before.
Give me three pages that get seen often but clicked rarely.
For each: the main search, times shown, clicks, and the current page title.
Suggest one better title and one question the page should answer.
Use only facts already on our site. Mark anything I need to confirm.
Don't change the site.
```

### Turn one finished job into posts

Check the facts and post them yourself. Never ask a bot to write customer reviews.

```text
Open the Drive folder [name]. It has notes and photos from one finished job.
Write three drafts: a Facebook post, a Google Business update and a short email.
Each one: the problem, what we did, the result, and one tip for the reader.
Use only facts in the folder. Leave out the customer's name, address and face unless the folder has their written yes.
No prices, no promises and no invented quotes.
Don't post anything.
```

### Can it send cold emails or make sales calls?

Take care with email. In the US, one marketing email that breaks the rules can cost up to $53,088, and you stay responsible when something else sends it for you.

Don't plan on cold calls. The bot may only call people who agreed to hear from you, and its terms ban marketing calls and mass calls.

### Can Grok Bot make me money, or trade for me?

It can save time or catch missed work. We found no independent proof that it earns money by itself.

For trading, no official source we read says AI can beat the market. Robinhood lets customers connect outside agents. It says you carry any loss, and that approvals are off by default. This is not investment advice.

## Sources

- Small business connections: https://grok.com/news/grok-bot-small-business-connectors
- Grok Bot terms: https://spacexsi.com/legal/grok-bot-terms
- Grok changelog: https://grok.com/product/changelog
- FTC: rules for marketing email: https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business
- CFTC: AI trading bots: https://www.cftc.gov/LearnAndProtect/AdvisoriesAndArticles/AITradingBots.html
- Robinhood: trading with your agent: https://robinhood.com/us/en/support/articles/trading-with-your-agent/

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the maker's help pages and named reports, listed at the end of each lesson. On December 27, 2026, Claude ran the prompts in lessons 1, 6, 7 and 8 once in the Grok Bot Mac app, with made-up data. Lessons 2 to 5, 9 and 10 have not been run.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the maker's help pages and named reports, listed at the end of each lesson. On December 27, 2026, Claude ran the prompts in lessons 1, 6, 7 and 8 once in the Grok Bot Mac app, with made-up data. Lessons 2 to 5, 9 and 10 have not been run. Facts checked December 26, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/grok-bot/jobs-to-give-grok-bot/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

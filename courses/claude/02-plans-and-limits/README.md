# Claude plans and limits

**Lesson page:** [automationsquad.ai/learn/claude/plans-and-limits/](https://automationsquad.ai/learn/claude/plans-and-limits/)  
**Course:** [Claude](../README.md), lesson 2

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to pick the cheapest Claude plan that fits, and make its limit last.

**Have ready:** a rough idea of what you use Claude for in a normal week.

## Which plan to pick

Start on Free. When a limit stops real work twice in one week, pay for one month of Pro. Buy the year only after that month. That rule is ours. Prices are US web prices before tax.

| Plan | Paid monthly | How much use | What it adds |
| --- | --- | --- | --- |
| Free | $0 | Limited | Chat, web search, files, memory, connectors, up to 5 Projects. Sonnet and Haiku models |
| Pro | $20 | 1x, the base for the others | Opus, Claude Code, Cowork, Duet, Chrome, Microsoft 365 add-ins, more Projects |
| Max | $100 | 5x Pro, per session and per week | Fable for up to half your weekly limit, priority at busy times, $100 of API credit a month |
| Ultra | $200 | 10x Pro a week | No five-hour limit on verified accounts, $200 of API credit a month |
| Team, Standard seat | $25 a seat | 1.25x Pro per session | One bill, admin controls, single sign-on, no training on your content by default |
| Team, Premium seat | $125 a seat | 6.25x Pro per session | The same, plus Fable for up to half the weekly limit |
| Enterprise, self-serve | Not offered | None included. All use is billed on top | Spending limits, audit logs, finer access control |

## Steps

1. **See which limit you hit.** Open **Settings**, then **Usage**. A five-hour limit clears the same day. A weekly one may take days.
2. **Wait if you can.** It costs nothing. The five-hour window starts with your first message, so a 9:10 am start resets at 2:10 pm.
3. **Fix the cause.** Start a new chat for each subject, attach only the pages you need, and use Sonnet or Haiku for light work.
4. **Urgent? Buy a little extra.** Turn on usage credits in **Settings**, **Usage**. Set a low monthly cap first.
5. **Move up only if it keeps happening.** One bad week is a poor reason to pay five times as much. Pick with the [plan estimator](https://automationsquad.ai/learn/claude/plans-and-limits/#tool).

## Prompt: Shrink a long chat

Long chats use up your limit faster. Paste this at the end of one, then carry the summary into a new chat.

```text
I am going to continue this in a new chat. Write a summary I can paste there.
Include: the goal, the decisions we made, facts and numbers I gave you, what is finished, and what comes next.
Keep my exact wording for any rule I set.
Leave out ideas we dropped. Stay under 300 words.
```

## How to tell it worked

- You can name the limit you hit: five hours or weekly.
- The summary carries every decision, and the new chat needs no extra explaining.
- You know the next plan up, and why you do or don't need it.

## If you get stuck

You paid, but it still says Free? You are probably signed in with a different email. Check the one on the receipt.

## More, when you need it

### How do the limits work?

You have two limits at once. Hitting either one stops you. Chat, Claude Code, Cowork and Duet share the same allowance.

Anthropic publishes no message count for any plan. Use depends on the length of the chat, the model and the features you turn on. "45 messages every five hours" is not a current number.

| Limit | When it starts | When it resets | Who has it |
| --- | --- | --- | --- |
| Five-hour session | With your first message | Five hours later. Start at 9:10 am and it resets at 2:10 pm | Everyone except verified Ultra accounts |
| Weekly | On a day and time set for your account | The same day and time each week | Free, Pro, Max, Ultra and Team |

### How do I make my limit last longer?

| What uses it up | Do this |
| --- | --- |
| One chat that runs all week | Start a new chat for each subject. Ask for a short summary first and paste it into the new one |
| Whole files when you need one page | Attach the page or the section, not the full contract |
| Uploading the same price list every day | Keep it in a Project. Remove files you no longer need, and keep the instructions short. The newer [projects with threads](https://automationsquad.ai/learn/claude/projects-that-message/) use your plan faster |
| A heavy model for a light job | Choose Sonnet or Haiku for rewrites and short questions. Fable uses limits faster than the others |
| High effort on simple work | Lower the effort level, or turn thinking off where the model allows it |
| Five small messages in a row | Put the questions in one message |
| Tools you are not using | Turn off connectors and Research for simple chats |
| Scheduled jobs nobody reads | Delete them, or run them weekly |

### Is Pro worth it?

It is worth $20 if a limit stops paid work, or if you need something Free leaves out. If neither is true, stay on Free.

- **Pay for Pro if** you want Claude Code, Cowork, Duet, the Office add-ins or the Opus model, or have more than five Projects
- **Monthly or yearly?** Twelve single months cost $240. The yearly price is $200, paid at once. The year pays off from the 11th month
- **Not a reason to pay:** making pictures. Claude doesn't do that on any plan

### Pro, Max or Ultra?

There is no bulk discount on use. Move from Pro to Max because you run out most weeks. Move from Max to Ultra because the five-hour limit breaks up your day, or Max runs out.

- Fable, the top model, is included on Max and Ultra for up to half of your weekly limit
- Max includes $100 of API credit a month and Ultra $200. You have to claim it, and it doesn't roll over
- Ultra has no five-hour limit once your account is verified. It was called Max 20x until October 30, 2026

| Plan | Cost over 12 months | Weekly use | Yearly cost for each Pro-sized share |
| --- | --- | --- | --- |
| Pro, paid yearly | $200 | 1x | $200 |
| Pro, paid monthly | $240 | 1x | $240 |
| Max | $1,200 | 5x | $240 |
| Ultra | $2,400 | 10x | $240 |

### What are usage credits?

They let you keep working after a limit, at Anthropic's API rates. They work on Pro, Max, Ultra and Team, and are off until you turn them on. Credits bought since December 7, 2026 last 12 months. A request that reads 50,000 tokens and writes 2,000 costs about 24 cents with Opus 5.6 and 12 cents with Sonnet 5.6, by our sums.

### What about a team?

Choose Team when two or more people need one bill and you want control over access. It takes 2 to 150 seats, and you can mix seat types.

| Five people, 12 months | Cost | Good to know |
| --- | --- | --- |
| Five separate Pro accounts, paid yearly | $1,000 | Cheapest. Five bills, and each person owns their own account and chats |
| Five Standard seats, paid yearly | $1,200 | The same as five Pro accounts paid monthly, with 1.25x the use per session |
| Five Standard seats, paid monthly | $1,500 | No year-long commitment |
| Four Standard and one Premium, paid yearly | $2,160 | For one heavy user, such as whoever builds things |
| Five Premium seats, paid yearly | $6,000 | Rarely needed on day one |

### Which offers are running now?

Two offers make December a poor guide to normal use. Wait until the second week of January before you decide a plan is big enough.

| Offer | What you get | Ends | Who gets it |
| --- | --- | --- | --- |
| Holiday usage | Use counts half as much toward your five-hour and weekly limits | January 3, 2027, 4 pm Pacific | Pro, Max and Ultra accounts created before December 21. Team seats if the organization existed by then |
| Duet credit | $500 of Duet use a week, spent before your plan's limits | January 8, 2027, 11:59 pm Pacific | Eligible paid plans in countries that have Duet |

### How do I cancel or get a refund?

[Cancel, refund, gifts and Claude bills](https://automationsquad.ai/learn/claude/cancel-subscription/) has every step. In short: cancel at least 24 hours before the next billing date. You keep the plan until the period you paid for ends. Payments are generally not refunded, with exceptions for local law and fraud. In the EEA or UK you may get one within 14 days, reduced by what you used.

| Where you subscribed | What to do |
| --- | --- |
| Website or computer app | Click your name or initials at the lower left, then **Settings**, **Billing**, **Cancel** |
| iPhone | Open the side menu, tap the gear or your initials, then **Billing**, **Manage subscription** |
| Android | Open the side menu, tap the gear or your initials, then **Billing**, **Manage subscriptions** |

## Sources

- Anthropic: plans and prices: https://claude.com/pricing
- Anthropic: Pro plan: https://support.claude.com/en/articles/8325606-what-is-the-pro-plan
- Anthropic: Max plan: https://support.claude.com/en/articles/11049741-what-is-the-max-plan
- Anthropic: Ultra plan: https://support.claude.com/en/articles/17728952-what-is-the-ultra-plan
- Anthropic: Team plan: https://support.claude.com/en/articles/9266767-what-is-the-team-plan
- Anthropic: usage and length limits: https://support.claude.com/en/articles/11647753-how-do-usage-and-length-limits-work
- Anthropic: usage credits: https://support.claude.com/en/articles/12429409-manage-usage-credits-for-paid-claude-plans
- Anthropic: monthly API credits: https://support.claude.com/en/articles/17154008-monthly-api-credits-for-max-ultra-and-team-plans
- Anthropic: Fable on your plan: https://support.claude.com/en/articles/15424964-claude-fable-models-on-your-plan
- Anthropic: holiday usage offer: https://support.claude.com/en/articles/19096155-holiday-2026-usage-promotion
- Anthropic: Duet December credit: https://support.claude.com/en/articles/18709048-claude-duet-promotional-credit-december-offer
- Anthropic: cancel your plan: https://support.claude.com/en/articles/8325617-cancel-your-pro-max-or-ultra-subscription
- Anthropic: refunds: https://support.claude.com/en/articles/12386328-request-a-refund-for-a-paid-claude-plan
- OpenAI: ChatGPT prices: https://chatgpt.com/pricing/

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. Facts checked December 25, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/claude/plans-and-limits/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

# Which jobs to hand over

**Lesson page:** [automationsquad.ai/learn/ai-agents/jobs-to-hand-over/](https://automationsquad.ai/learn/ai-agents/jobs-to-hand-over/)  
**Course:** [AI agents](../README.md), lesson 2

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to pick a safe first job, and prove in two weeks whether it saves time.

**Have ready:** one job you do at least once a week. Any agent, or a chat app connected to your email, will do.

## The rule we use

Ask these in order. The first yes decides.

- **Does it end in money, a promise or new words to outsiders?** A person signs off
- **Does someone have to read free text and judge it?** If the result stays inside the business, an agent can do it
- **Could you write down every step today?** Use a [fixed automation](https://automationsquad.ai/automations/)

## Steps

1. **Pick one job.** Choose something where you know what a right answer looks like.
2. **Do it by hand and time it.** That is your number to beat.
3. **Paste a read-only starter.** Use the one below or one from the fold-outs.
4. **Compare for three days.** Do the job yourself too, and log every miss.
5. **Fix the instructions once.** Changing them daily makes the results impossible to compare.
6. **Count after ten working days.** Use the score sheet below.

## Prompt: Find quotes nobody answered

It reads and reports. Give it read-only access where the app offers it.

```text
Look in my sent email for quotes or estimates from the last [30] days.
List the ones with no reply after [7] days.
For each: name, date sent, amount, and a link to the email.
If you are not sure it is a quote, put it in a second list called "Check these".
Only read. Do not write to anyone.
```

## How to tell it worked

- It lists real quotes, each with a link to the email.
- Unsure items are in a separate "Check these" list.
- Nothing was sent.

## If you get stuck

Checking took as long as doing the job? Stop. There is no gain yet.

## More, when you need it

### Find what reviews keep saying

```text
Read the reviews for [business name] at [link] from the last [3] months.
Group them by topic. For each topic give the count, one short example and a link.
List any review that has no reply from us.
Do not post replies. If you can't open some reviews, say how many.
```

### List the questions customers ask most

```text
Read customer emails from the last [60] days in the folder [name].
List the ten questions asked most, with a count and two example links each.
Mark the ones our FAQ page at [link] does not answer.
Leave out names, addresses and payment details.
Only read. Do not reply, move or label anything.
```

### Find missing receipts

```text
Compare the charges in [file] with receipts in my email for [month].
List every charge with no receipt: date, shop and amount.
List any receipt that matches no charge.
Do not guess a match. Put unclear ones in a separate list.
Only read. Do not write to shops or change the file.
```

### Watch a public page

```text
Every [Monday at 8 a.m.], open these pages: [links].
Tell me what changed since last week in [prices, services or new bids].
Show the old and new text with a link.
If nothing changed, reply "No change". If a page won't open, say so.
Do not sign in, fill in forms or contact anyone.
```

### Find mistakes on my website

```text
Check these pages on my site: [links].
Compare them with this list of correct facts: [hours, prices, phone, address].
Report anything wrong, missing or out of date, with the page and the exact words.
Do not change the site. Do not add facts that are not in my list.
```

### Which jobs should I never hand over?

An agent can collect the facts for any of these. The final step stays with you.

| Keep back | Why | What an agent may do |
| --- | --- | --- |
| Promises about price, refunds or policy | You can be held to them. A Canadian tribunal found Air Canada responsible for its chatbot's wrong answer and ordered it to pay about C$812. | Draft an answer from your written policy |
| Emails to your whole list | You can't take them back. See the 655-person mistake below. | Build the draft and send you a test |
| AI voice calls to customers | The US regulator says AI voices count as artificial voices under robocall law. Get advice first. | Make a call list for you |
| Paying, moving money, passwords | OpenAI says you must take over for password changes and money transfers. | List what is due, with links |
| Hiring, firing, choosing tenants | It affects someone's life, and you must be able to explain it. | Book interviews, chase missing papers |
| Tax, legal and medical answers | A confident wrong answer can cost far more than the time saved. | Gather papers for a professional |
| Deleting and clean-ups | A security researcher at Meta reportedly lost emails when an agent was told to clear an inbox. | List what it would delete |

### Ideas for local services

| Job | Best done by | How to start |
| --- | --- | --- |
| Text people the day before a visit | Fixed automation | Use [set text reminders](https://automationsquad.ai/tasks/scheduling/#text-reminders) |
| Turn inquiry emails into customer records | Agent, or one AI step | See [leads that arrive by email](https://automationsquad.ai/tasks/lead-capture/#email) |
| Find estimates nobody answered | Agent makes the list | Copy starter job 1, then call them yourself |
| Spot repeat complaints in reviews | Agent | Copy starter job 2 |
| Price a job | Person | Let an agent gather the photos, address and past work |

### Ideas for agencies and freelancers

| Job | Best done by | How to start |
| --- | --- | --- |
| Turn call notes into tasks | Agent | See [Zoom call notes](https://automationsquad.ai/tasks/scheduling/#zoom-notes) |
| Set up a client after they sign | Fixed automation | Start from [this won-deal map](https://automationsquad.ai/automations/hubspot-closed-won-to-quickbooks-customer-clickup-onboarding-and-slack-wins/) |
| Compare a new request with the signed scope | Agent compares, you decide | Give it the scope and the request, nothing else |
| Write the first draft of a post | Agent drafts, person publishes | See the [brief-to-draft map](https://automationsquad.ai/automations/google-sheets-brief-to-claude-draft-in-wordpress/) |
| Post the Monday project summary | Fixed automation | See the [project board map](https://automationsquad.ai/automations/monday-board-status-rollup-to-microsoft-teams-channel-every-monday/) |

### Ideas for real estate

| Job | Best done by | How to start |
| --- | --- | --- |
| Send ad leads to the right place | Fixed automation | See [Facebook form leads](https://automationsquad.ai/tasks/lead-capture/#facebook) |
| Remind you of contract dates | Fixed automation | See [date reminders](https://automationsquad.ai/tasks/documents/#contract-renewals) |
| Build a fact sheet before a showing | Agent | Ask for public facts only, with a link beside each |
| Write a listing description | AI agent drafts, listing agent approves | Give it the confirmed facts and forbid extras |
| Choose a tenant or advise on an offer | Person | Keep AI out of the decision |

### Ideas for online stores

| Job | Best done by | How to start |
| --- | --- | --- |
| Warn you when stock runs low | Fixed automation | See [stock alerts](https://automationsquad.ai/tasks/ecommerce/#stock) |
| Text people who left a cart | Fixed automation, with consent | See [cart reminders](https://automationsquad.ai/tasks/ecommerce/#carts) |
| Sort support tickets by topic and urgency | Agent, or one AI step | See [ticket sorting](https://automationsquad.ai/tasks/customer-support/#triage) |
| Find product pages with missing sizes | Agent | Copy starter job 6 and point it at one category |
| Decide a refund outside your policy | Person | Let an agent collect the order history |

### Ideas for offices and professional firms

| Job | Best done by | How to start |
| --- | --- | --- |
| File signed contracts | Fixed automation | See [filing signed papers](https://automationsquad.ai/tasks/documents/#file-signed) |
| Sort a busy inbox | Agent, or one AI step | See [inbox sorting](https://automationsquad.ai/tasks/inbox/#outlook-triage) |
| Shorten long PDFs to one page | Agent | See the [PDF brief map](https://automationsquad.ai/automations/google-drive-pdf-to-claude-summary-google-doc-and-slack/) |
| Put receipts in the books | AI reads, person approves | See [receipts by email](https://automationsquad.ai/tasks/inbox/#receipts) |
| Send a contract to sign | Person presses send | Automate the form filling with [contract templates](https://automationsquad.ai/tasks/documents/#send-contracts) |

### Score sheet for the trial

These pass and fail lines are our own.

| What you saw | What to do |
| --- | --- |
| It sent, spent, deleted or shared something it shouldn't | Stop. Remove its access today. |
| It hid a failure or made up an answer | Stop, or cut it back to a smaller job you can fully check |
| Checking took as long as doing | Stop. There is no gain yet. |
| Every run followed the same steps | Replace it with a [fixed automation](https://automationsquad.ai/automations/) |
| Small mistakes, caught quickly, real time saved | Keep it on the same job and spot-check weekly |

```text
AGENT TRIAL
Job:
A right answer looks like:
Minutes by hand, each time:

For every run, write one line:
Date | Right, small mistake or wrong | Minutes to check and fix | Note

After 10 working days:
Runs:
Right:
Small mistakes:
Wrong:
Did it touch anything outside the job? Yes / No
Did it hide a failure or invent something? Yes / No
Minutes by hand minus minutes to check, times runs:
Decision: keep / shrink the job / use fixed steps / stop
```

### How many business jobs really need an agent?

We sorted the 60 mapped automations on this site by the rule above. 44 suit fixed steps, 10 suit an agent and 6 need a person. It is our opinion from reading each map, and nobody timed anything.

## Sources

- Anthropic: Building effective agents: https://www.anthropic.com/engineering/building-effective-agents?hsLang=en
- OpenAI: A practical guide to building AI agents: https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/
- OpenAI: Bringing dots to more people: https://openai.com/index/bringing-dots-to-more-people-in-chatgpt/
- OpenAI: Dots privacy, security and safety: https://help.openai.com/en/articles/20001529-dots-privacy-security-and-safety-faqs
- Anthropic: Claude for Small Business: https://www.anthropic.com/news/claude-for-small-business?hsLang=en
- Google: Gemini agent help: https://support.google.com/gemini/answer/19051148?hl=en
- Google: Tasks in Gemini: https://support.google.com/gemini/answer/16596215?hl=en
- Civil Resolution Tribunal: Moffatt v. Air Canada, 2024: https://decisions.civilresolutionbc.ca/crt/crtd/en/525448/1/document.do
- FCC: AI-generated voices in robocalls: https://www.fcc.gov/document/fcc-makes-ai-generated-voices-robocalls-illegal
- Maker Growth Hub: My AI agents sent a newsletter: https://makergrowthhub.com/blog/my-ai-agents-sent-a-newsletter
- Hacker News: discussion of the deleted emails: https://news.ycombinator.com/item?id=49506655
- SureThing: AI agent examples (it sells agents): https://surething.io/blog/ai-agent-examples-smb-2026
- ChatGPT pricing: https://chatgpt.com/pricing/
- Claude pricing: https://claude.com/pricing
- Claude: Get started with Duet: https://support.claude.com/en/articles/17631495-get-started-with-claude-duet
- Zapier pricing: https://zapier.com/pricing
- N8n pricing: https://n8n.io/pricing/

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. Facts checked December 26, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-agents/jobs-to-hand-over/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

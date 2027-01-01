# Plan your social posts with Claude

**Lesson page:** [automationsquad.ai/learn/claude/plan-social-posts/](https://automationsquad.ai/learn/claude/plan-social-posts/)  
**Course:** [Claude](../README.md), lesson 16

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to see what worked last month and get next week's posts on the calendar.

**Have ready:** a Claude account and a Metricool account. Both have a free plan. Connect your social accounts inside Metricool first.

## Which tool to connect

Claude can't see your Instagram or LinkedIn by itself. A scheduling tool links the two. Start with the free one, and read your numbers before you write anything.

|  | Metricool | Blotato |
| --- | --- | --- |
| Price | Works on the free plan | 7-day trial, then a paid plan |
| Good for | Numbers and the best time to post | Making and posting pictures, carousels and videos |
| Limits | Free: 20 scheduled posts a month and 30 days of numbers | Shows numbers only for posts sent through Blotato, and none for LinkedIn |
| Can't do from Claude | Read comments or messages | Buy more credits |

## Steps

1. **Find the connector.** In Claude, open **Settings**, **Connectors**, **Add**, **Browse connectors**, and search for Metricool.
2. **Connect it.** Choose **+**, read what it may do, then **Grant access**. It should say **Connected**.
3. **Ask for your numbers first.** The prompt below only reads. Compare two of its numbers with the Metricool app.
4. **Ask for three drafts.** Use the second prompt further down. Change the words until they sound like you.
5. **Schedule after you've read each one.** Say which drafts are good. Then look at the calendar in Metricool yourself.

## Prompt: What worked last month?

It only reads. Nothing gets posted or changed.

```text
Use Metricool. Look at my posts from the last 30 days on [Instagram].
Read only. Don't create, edit or schedule anything.

1. Make a table of my five best and five weakest posts: date, first words, format, reach, saves or comments.
2. Say what the best ones share, and how sure you are. With fewer than 10 posts, say that it's too early to tell.
3. Give me the two best times to post, from Metricool, not from general advice.
4. Suggest three ideas for next week. For each, name the post that gave you the idea.

If a number is missing, write "not available". Don't guess.
```

## How to tell it worked

- Two numbers match what Metricool shows.
- Each idea points to one of your own posts.
- Nothing new is on your calendar yet.

## If you get stuck

Claude answers with general tips? Start your message with "Use Metricool", and name the brand or account as it's written there.

## More, when you need it

### How do I get drafts and put them on the calendar?

Keep the approval with you. One wrong post reaches everyone at once.

```text
Write three posts for [Instagram] from these ideas: [paste the ideas].
Here are two posts that sound like me: [paste them].
Use only facts I give you. No invented results, customers or prices.
Show me all three with a suggested day and time. Then stop and wait.

When I say which ones are good, schedule only those in Metricool.
Afterwards list what you scheduled: account, day, time and time zone, first words.
Never publish right away and never delete a post.
```

### How do I connect Blotato?

- In Claude on the web, open **Plugins** and search for Blotato
- Choose **Add** or **Connect**, then **Approve access** while you're signed in to Blotato
- Ask Claude to list your connected Blotato accounts. That's a safe first test
- The listed version leaves out Blotato's AI pictures and videos. Blotato's help page has a custom address that includes them

### Does Blotato ask before it posts?

Blotato says it doesn't ask by itself. The app you use does. So in Claude, keep its posting tools on **Always ask**, and read the post in the box before you allow it. [Connect your apps](https://automationsquad.ai/learn/claude/connect-your-apps/) shows where that setting is.

### Will posting more with AI help me grow?

We can't promise that. What Claude does well is the dull part: reading the numbers each week and keeping the calendar full. Your own stories and photos are what nobody else can post.

### Can this run every Monday?

The reading part can. Have a [scheduled task in Cowork](https://automationsquad.ai/learn/claude/claude-cowork/) send you the table and three ideas. Leave the posting step for when you're there to read it.

## Sources

- Metricool: Connect it with Claude: https://help.metricool.com/en/article/how-to-connect-metricools-mcp-with-claude-0l84v/
- Metricool: Limits and plans: https://help.metricool.com/mcp-limits-and-plan-requirements-h72jg
- Blotato: Connect it with Claude: https://help.blotato.com/api/mcp/setup
- Blotato: Questions and answers: https://help.blotato.com/api/mcp/faqs

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. Facts checked December 25, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/claude/plan-social-posts/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

# Claude plugins

**Lesson page:** [automationsquad.ai/learn/claude/claude-plugins/](https://automationsquad.ai/learn/claude/claude-plugins/)  
**Course:** [Claude](../README.md), lesson 12

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to add a ready-made set of skills and app connections to Claude, and remove it if it doesn't help.

**Have ready:** a Claude account. Plugins are on every plan, Free included.

## A plugin is a bundle

One click adds several things that belong together: skills, app connections and sometimes helper agents. It's the quickest way to get a setup someone else has already built.

| What's inside | What it does | Works in |
| --- | --- | --- |
| Skills and commands | Instructions Claude follows for one kind of job | Chat, Cowork and Claude Code |
| Connectors | Links to apps such as Drive or Slack | Chat, Cowork and Claude Code |
| Helper agents and hooks | Take part of a job, or run a command | Cowork and Claude Code. Most chats skip them |

## Steps

1. **Open the plugins page.** Choose **Plugins** in the left menu. If you see **Customize** there instead, open that first. In a browser, [claude.ai/customize](https://claude.ai/customize) works too.
2. **Look under Discover.** You'll find sets for sales, finance, legal, marketing, HR and more.
3. **Read what it contains.** Select a plugin. Its page lists the skills and the apps it wants to reach. Stop here if one surprises you.
4. **Press Add.** It's saved to your account, so it also shows up in Cowork and in Claude Code when you sign in there.
5. **Connect only what you need.** Look under **Connectors** on the plugin's page. The skills load even if you connect nothing.
6. **Try it on a real job.** Type `/` in the message box, then the plugin's name. Pick a skill from the list and give it some work from this week.

## Prompt: See if a plugin is worth keeping

Run your job once with the plugin and once without. Then paste both answers here in a new chat.

```text
I did the same job twice. Answer A used a plugin. Answer B didn't.
The job: [what you asked for]
Who reads it: [boss / customer / just me]
Answer A: [paste]
Answer B: [paste]
Compare them in a table: facts that are wrong or missing, steps I'd have to redo, length, and how close each is to what I asked for.
Quote the words behind each point.
Then tell me whether A is better enough to keep the plugin, in two sentences. "No real difference" is a fine answer.
```

## How to tell it worked

- The plugin's name appears when you type `/`.
- You know which apps it can reach.
- The job came out better than without it.

## If you get stuck

Nothing in the list after you type `/`? Reload the page. On a Team or Enterprise plan, an owner decides which plugins you can add.

## More, when you need it

### Plugin, skill or connector?

| Pick | When |
| --- | --- |
| A connector | Claude only needs to read or use one app |
| [A skill](https://automationsquad.ai/learn/claude/claude-skills/) | You want one job done your way each time |
| A plugin | You want several of those at once, set up by someone else |

### Are Claude plugins safe?

It depends on where the plugin comes from. Anthropic runs an automatic check and a security scan on every version in its directory. Nobody does that for a plugin you upload or add from a web address.

- In Cowork and Claude Code, a plugin can run programs on your computer
- Its connectors use your account, with your access
- If a stranger sends you a plugin file, don't add it

### Do plugins cost money?

Adding one from the list is part of every plan. The apps behind it may not be free, so a plugin for QuickBooks still needs a QuickBooks account. What you ask it to do counts toward [your Claude limit](https://automationsquad.ai/learn/claude/plans-and-limits/).

### How do I turn one off or remove it?

Open the plugin from your list. Use its switch if it has one. Otherwise open the menu on its page and choose **Remove**. You can add it back any time.

### How do I add one that isn't in the list?

On the plugins page, choose **Add**, then **Upload plugin** for a file or **Add marketplace** for a GitHub address. A marketplace is just a shared folder of plugins. If you remove it later, the plugins you added from it go too.

### Can I make my own?

Yes. Choose **Add**, then **Create with Claude**, and describe the job. Start with one skill, and only make a plugin once you have two or three that belong together.

### Will it work on my phone?

Skills, commands and connectors work in the phone app. Add the plugin on a computer or in a browser first.

### Can I share a plugin with my team?

On Team and Enterprise plans, you can share one you made. Open the three dots beside it and choose **Share**. People can use it but not change it, and when you update it they get the new version.

## Sources

- Anthropic: use plugins in Claude: https://support.claude.com/en/articles/13837440-use-plugins-in-claude
- Anthropic: install and use plugins: https://claude.com/docs/plugins/overview
- Anthropic: the directory: https://support.claude.com/en/articles/14328846-browse-skills-connectors-and-plugins-in-one-directory

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. Facts checked December 25, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/claude/claude-plugins/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

# Claude isn't working

**Lesson page:** [automationsquad.ai/learn/claude/not-working/](https://automationsquad.ai/learn/claude/not-working/)  
**Course:** [Claude](../README.md), lesson 18

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to read Claude's error message, and know whether to wait, fix something or start over.

**Have ready:** the exact words on your screen. They tell you which of four problems you have.

## Match the message

Start with [Claude's status page](https://status.claude.com). If it shows an incident, there's nothing wrong on your side and nothing to fix.

| What you see | What it means | Do this |
| --- | --- | --- |
| "5-hour limit reached" or "weekly limit" | You used up your plan's share | Wait for the time shown |
| "Will exceed the length limit for this chat" | The message or files are too big | Fewer files, or a new chat |
| "Unexpected capacity constraints" | Everyone is using it at once | Try again in a few minutes |
| "There was an error logging you in" | Often a VPN, an extension or old cookies | See the steps below |
| Nothing loads for anyone | An outage | Watch the status page |

## Steps

1. **Open the status page.** A busy moment won't be on it. Anthropic only lists real faults there.
2. **Can't sign in? Turn off the VPN.** Then switch off your browser extensions and try again.
3. **Still no? Clear the cookies for claude.ai.** A private window tests this in ten seconds. If it works there, old cookies or an extension were the problem.
4. **Chat stuck? Carry on in a new one.** Use the prompt below to take the useful part with you.
5. **Write down what you did.** Support will want the message, the time and the device.

## Prompt: Move a stuck chat to a fresh one

Send this in the old chat. If it no longer answers, paste your last few messages into a new chat and send it there.

```text
This chat has become too long. Write a handover I can paste into a new chat.
Include:
1. What we are making, in two sentences
2. Decisions we made, and why
3. The latest version of the text, in full
4. What is still open
5. Facts I gave you that the new chat will need
Leave out ideas we dropped. If you can no longer see the start of this chat, say so.
```

## How to tell it worked

- You know which row of the table you're in.
- The new chat answers a question about the old one correctly.
- You stopped paying for a fix you didn't need.

## If you get stuck

Still broken after all of this, and the status page is clear? Try the phone app on mobile data. If that works, the trouble is your browser or your network.

## More, when you need it

### Is Claude down right now?

Look at [status.claude.com](https://status.claude.com). The "capacity" message is different. It means Claude is running but crowded, and Anthropic doesn't post it as an incident.

### Why does Claude give wrong answers?

It writes what is likely, and that isn't always what is true. Recent events and exact quotes are weak spots. Open the links it cites, and check anything about money, health or law with a person. [How to catch made-up answers](https://automationsquad.ai/learn/ai-basics/catch-made-up-answers/) has a routine for this.

```text
Check your last answer before I use it.
List each fact in it. For every one say: from my file, from a web page (with the link), or from your own memory.
Mark the ones you would not bet on.
Then search the web for those, and correct what was wrong.
```

### It said it sent an email, and it didn't

Claude can only send mail if a mail app is connected. Without one it can still sound as if it did. Look in your Sent folder. [Connect your apps](https://automationsquad.ai/learn/claude/connect-your-apps/) shows what it can really reach.

### The link it gave me doesn't open

It may have made the address up. Ask it to search the web and give you only pages it opened.

### The answer is too short, or misses the point

Write as if to someone on their first day. Say who it's for, how long it should be, and what you already tried. Split a big job into parts and ask for one at a time.

```text
I need [a reply to a customer]. The reader is [someone upset about a late delivery].
It should be [about 150 words, polite, no jargon].
Here is what happened: [facts].
I already tried [this], and it didn't work because [reason].
Ask me up to three questions before you write.
```

### I hit the limit. Do I have to pay more?

No. It tells you when you can go on. Long chats and big files use it up fastest. On a paid plan with usage credits switched on, Claude carries on and charges you for it, so check that setting. [Plans and limits](https://automationsquad.ai/learn/claude/plans-and-limits/) explains each option.

### Claude in Chrome can't see the page

- Refresh the page, and give it a moment to finish loading
- Check that you allowed Claude on this site
- Update Chrome, and switch off other extensions that change pages
- Some kinds of site are blocked on purpose

## Sources

- Anthropic: error messages explained: https://support.claude.com/en/articles/12466728-troubleshoot-claude-error-messages
- Anthropic: wrong or misleading answers: https://support.claude.com/en/articles/8525154
- Anthropic: links that don't work and emails never sent: https://support.claude.com/en/articles/8241188
- Anthropic: when a prompt isn't helping: https://support.claude.com/en/articles/7996857
- Anthropic: Claude in Chrome troubleshooting: https://support.claude.com/en/articles/12902405
- Claude status page: https://status.claude.com

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. Facts checked December 25, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/claude/not-working/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

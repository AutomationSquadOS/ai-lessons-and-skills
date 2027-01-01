# Help articles from tickets you already closed

**Lesson page:** [automationsquad.ai/learn/ai-for-msps/it-documentation/](https://automationsquad.ai/learn/ai-for-msps/it-documentation/)  
**Course:** [AI for MSPs and IT support](../README.md), lesson 10

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to turn one good ticket into a page the next person can follow.

**Have ready:** a fix you've explained three times.

## Write it while you still remember

Nobody has time to write documentation. But you did the work an hour ago and the notes are right there. Let AI shape them. Then hand the page to somebody who has never done it. Where they stop, the page is wrong, not the person.

| For | Write | Length |
| --- | --- | --- |
| People in the office | A help article. One question, its steps | One screen |
| Your techs | A runbook. Check, do, check, undo | One page |
| A new tech at a client | What's special here | Half a page |

## Steps

1. **Pick the ticket you see most.** Top three are enough for this month.
2. **Talk through the fix out loud.** Voice typing on your phone works.
3. **Send the request below.** Names and addresses out.
4. **Watch a colleague follow it.** Say nothing. It hurts, and it works.
5. **Put a date and an owner on top.** No owner means it's old already.

## Prompt: Turn this fix into a page

Passwords never go in the page. Write where they're kept.

```text
Turn my notes into a page somebody can follow without me.

Who reads it: [office staff, or a tech on their first week]
My notes or what I said out loud, without names and addresses:
[paste]

For office staff:
- Title: the question the way they'd ask it
- "This helps if you see:" the exact message
- Steps, one action each, and what they should see after it
- "Stop and call us if:" two lines

For a tech, use this instead:
- When to use it, and when not to
- Before you start: rights, backup, who to warn
- Steps with a check after each risky one
- How to undo it
- How you know it's done

Rules: only steps that are in my notes. Where one is missing, write [STEP MISSING: what happens between 3 and 4?]. If I gave a password or an address, leave it out and write where to find it. Mark risky steps with STOP. Put today's date, [owner] and "check again in 6 months" on top.

After that, ask me the three questions a beginner would ask.
```

## How to tell it worked

- Somebody new did it without asking.
- There's no password in it.
- It says how to undo it.

An example written by Automation Squad, not a real result:

```text
MY SCANNER SAYS "ACCESS DENIED"
Checked: January 2027. Owner: Sam. Check again: July.

This helps if you see: "Access denied" after you press Scan.

1. Press Home on the scanner. You'll see four squares.
2. [STEP MISSING: which square?]

Stop and call us if it asks for a password.

A BEGINNER WOULD ASK
"Do I have to be at my desk or at the scanner?"
```

## If you get stuck

Two hundred old pages and no one trusts them? Don't fix them. Write three new ones, and mark the rest "old, ask first".

## More, when you need it

### What's a runbook?

A page for a job you do again and again: what to check, what to do, how to undo it. If it has no "undo", it's a wish list.

### Can a chatbot answer from our pages?

Yes, if the pages are right. It will repeat a wrong one with a smile. Test it with ten real questions first. [Here's how](https://automationsquad.ai/learn/ai-for-customer-service/chatbots/).

### Is a video better?

For clicking through menus, sometimes. But nobody can search it, and it's old after one update. Write the page, and add a 30-second clip for the hard step.

## Sources

This course was written with AI help, using Claude, which Anthropic makes. The facts come from CISA, NIST, Microsoft, Google, Nerdio, Kaseya and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, Fernhill IT is invented, and the prompts have not been run. It isn't legal or insurance advice.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from CISA, NIST, Microsoft, Google, Nerdio, Kaseya and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, Fernhill IT is invented, and the prompts have not been run. It isn't legal or insurance advice. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-msps/it-documentation/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

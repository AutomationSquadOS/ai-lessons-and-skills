# IT support replies people can follow

**Lesson page:** [automationsquad.ai/learn/ai-for-msps/ticket-replies/](https://automationsquad.ai/learn/ai-for-msps/ticket-replies/)  
**Course:** [AI for MSPs and IT support](../README.md), lesson 3

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to answer a ticket so the person doesn't write back.

**Have ready:** one reply you sent that got a "huh?" back.

## Three lines: what we know, what you do, when you hear from us

People don't read IT emails. They look for the part that's about them. So put that first. No "per my last email", no name of the server. If they have to do something, give it a number.

| Instead of | Write |
| --- | --- |
| "We're experiencing degraded mail flow" | "Email is slow this morning. It isn't lost" |
| "Please clear your cache" | "Close every browser window, then open it again" |
| "The ticket has been escalated" | "Priya has it now. You'll hear from her by 2" |
| "Resolved. Closing ticket" | "Fixed. Please print one page to check" |
| "Have you tried...?" | "Let's rule out two things first" |

## Steps

1. **Open the [ticket replies](https://automationsquad.ai/learn-files/ai-for-msps/ticket-replies.md).** Eight of them. Change the words until they sound like you.
2. **Write your notes the way you think.** Short and ugly is fine.
3. **Send the request below.** Say "the user", not the name.
4. **Do the steps yourself once.** Menus move. AI doesn't know yours.
5. **Save the good ones.** That's your next [help article](https://automationsquad.ai/learn/ai-for-msps/it-documentation/).

## Prompt: Turn my tech notes into a reply

Take out names, machine names and addresses first.

```text
Turn my notes into a reply to somebody who isn't technical and is a bit annoyed.

What they wrote: [paste, without names]
My notes: [paste, as messy as they are]
What they have to do, if anything: [fill in or "nothing"]
When they'll hear from us next: [time]

The reply:
1. First line: what's going on, or that it's fixed
2. Steps, if there are any. Numbered, one action each, six at most. Say what they'll see when it worked
3. Last line: who has it and when they'll hear back

Under 110 words. No blame, no jokes, no "simply". Explain any tech word in three words, or drop it.

Then, separately, for me:
- A note for the ticket: what was wrong, what fixed it, how long. So the next tech doesn't start from zero
- Anything in the steps you're unsure about, marked CHECK THE MENU
- If my notes don't say the cause, write "cause not known". Don't make one up
```

## How to tell it worked

- Your least technical relative could do it.
- You tried the steps.
- There's a time in it, and you can keep it.

An example written by Automation Squad, not a real result:

```text
REPLY
Your mail works again. Nothing was lost.

1. Close Outlook.
2. Wait ten seconds and open it.
3. Type your new password when it asks.

You'll see yesterday's messages come in, oldest first. Not working by 11? Write back here. Sam has it until 5.

NOTE FOR THE TICKET
Old password saved after yesterday's change. Cleared it. 12 minutes.
Cause of the lockout: old phone still trying. CHECK.
```

## If you get stuck

They're furious? Call. Then send the three lines. [Upset customers](https://automationsquad.ai/learn/ai-for-customer-service/upset-customers/) has the words.

## More, when you need it

### Somebody calls for a password reset. How do I know it's them?

You don't, from the voice. Barracuda's advice is to check every such call the same way, over a channel that was set up before, and not to trust security questions or a good story. Send a prompt to the phone or app you already have on file. Doesn't work? Then a manager you know confirms it in another way. No exceptions for a boss in a hurry.

### How fast should we reply?

As fast as you promised. That's in your [service agreement](https://automationsquad.ai/learn/ai-for-msps/sla-template/). A short "we have it" counts as a reply. A robot saying so doesn't feel like one.

### Can I translate replies?

Yes, AI is good at it. Keep button names in the language the person's computer uses, or they'll look for a word that isn't there.

## Sources

- Barracuda: checking a caller before a reset, December 2026: https://blog.barracuda.com/2026/12/01/help-desk-verification

This course was written with AI help, using Claude, which Anthropic makes. The facts come from CISA, NIST, Microsoft, Google, Nerdio, Kaseya and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, Fernhill IT is invented, and the prompts have not been run. It isn't legal or insurance advice.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from CISA, NIST, Microsoft, Google, Nerdio, Kaseya and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, Fernhill IT is invented, and the prompts have not been run. It isn't legal or insurance advice. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-msps/ticket-replies/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

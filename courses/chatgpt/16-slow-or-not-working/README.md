# Fix a slow or stuck ChatGPT

**Lesson page:** [automationsquad.ai/learn/chatgpt/slow-or-not-working/](https://automationsquad.ai/learn/chatgpt/slow-or-not-working/)  
**Course:** [ChatGPT](../README.md), lesson 16

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to find out in two minutes whether the problem is ChatGPT or you, and fix your side.

**Have ready:** the exact words of the error, if there is one.

## Two checks first

**1. Is it down for everyone?** Open [status.openai.com](https://status.openai.com). If it shows a problem, wait. Nothing you change will help.

**2. Is it only this chat?** Start a new chat and send "Hello". If that works, the old chat has grown too long.

## Steps

1. **Start a new chat.** Long chats get slow. It comes right after the status page in OpenAI's own list.
2. **Reload properly.** Press **Ctrl + Shift + R**, or **Cmd + Shift + R** on a Mac. In the app, close it fully and open it again.
3. **Try a private window.** If it works there, an extension or old cookies are the cause.
4. **Turn off extensions, VPN and web filters.** Do one at a time, so you learn which one it was. Turn your security tools back on afterwards.
5. **Switch networks.** Try your phone's data. If that works, the problem is your Wi-Fi or your office network.
6. **Sign out and in, then clear site data.** Clear it for chatgpt.com only. Clearing everything signs you out of other sites.

## Prompt: Carry a long chat into a new one

Paste this at the end of the slow chat. Then paste the answer into a new chat.

```text
This chat is getting slow, so I'm moving to a new one. Write a handover I can paste there.
Include: the goal, what we decided, the facts and numbers I gave you, what is done, and the next step.
Keep my exact words for any rule I set.
Leave out ideas we dropped. Stay under 300 words.
```

## How to tell it worked

- A new chat answers "Hello" within a few seconds.
- You know which change fixed it.
- The new chat knows the goal and the rules without more explaining.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened. The chat was about writing a handbook for a cafe.

```text
It kept our rules word for word:
- "Rule: every section must be five lines or fewer."
- "We open at 7:00 AM and staff arrive at 6:30."
- "Servers can offer a free drink, up to $6, without asking a manager."

It listed the finished sections: opening checklist, complaints.
It left out the section we had dropped.

"Next step: Write the sick day section. Sick day policies have not yet been provided."
```

## If you get stuck

Still broken after all six? Note the time, the error and what you tried, then use the help chat at help.openai.com.

## More, when you need it

### What does the error message mean?

| Message | Usual cause | Try first |
| --- | --- | --- |
| Something went wrong | A short fault, theirs or yours | Refresh, or start a new chat |
| A network error occurred | Your connection is dropping | Turn off the VPN, or change network |
| Unusual activity detected | Traffic that looks automated | Turn off the VPN. If you share the login, stop and change the password |
| There was a problem preparing your chat | An extension is blocking the page | A private window |
| There was an error generating a response | One failed answer | **Regenerate** |
| You've reached the maximum length | This chat is full, even on a paid plan | A new chat with the handover above |
| Download failed, or File not found | Files it makes expire quickly | Ask it to make the file again, and download it at once |

### Why is ChatGPT so slow today?

- **The chat is long.** Start a new one
- **An outage or a busy time.** Look at the status page
- **You chose deeper thinking.** It takes longer on purpose. Use Instant for simple questions
- **An extension or VPN.** Test in a private window

### It's stuck on "Thinking"

Wait up to a minute. Then press **Stop**, and **Regenerate**. If it sticks again, send the same request in a new chat.

### The chat is full. Did I lose it?

No. You can still read it. On the web, open an earlier finished answer, choose **•••**, then **Branch in new chat** to carry on from there. Going back to a much earlier answer leaves more room.

### My chats have disappeared

Check that you're in the right account and workspace. Then look in **Settings**, **Archived chats**, and use search. A chat you deleted can't be brought back.

### I've hit a limit. What now?

On Free, everyday text chat stays open. Uploads and pictures have their own limits, and ChatGPT shows when you can try again. Paid plans show theirs in **Settings**, **Usage**. There's more on this in [plans and limits](https://automationsquad.ai/learn/chatgpt/plans-and-limits/).

### What can I use while ChatGPT is down?

Claude, Gemini and Grok all have free plans. Set one up now, before you need it. Our [comparison](https://automationsquad.ai/learn/ai-basics/pick-your-ai/) shows which suits you.

## Sources

- OpenAI: Error messages: https://help.openai.com/en/articles/7996703-troubleshooting-chatgpt-error-messages
- OpenAI: Free plan, and full chats: https://help.openai.com/en/articles/9275245-chatgpt-free-tier-faq
- OpenAI: Missing chats: https://help.openai.com/en/articles/8809935-deleting-and-archiving-chats-in-chatgpt
- OpenAI status: https://status.openai.com

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. Facts checked December 26, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/chatgpt/slow-or-not-working/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

# You hold everybody's keys

**Lesson page:** [automationsquad.ai/learn/ai-for-msps/keep-out-of-ai/](https://automationsquad.ai/learn/ai-for-msps/keep-out-of-ai/)  
**Course:** [AI for MSPs and IT support](../README.md), lesson 2

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to use AI without leaking a client, and without letting a ticket boss it around.

**Have ready:** the last log you were tempted to paste.

## One paste can be a map of a client's network

A log looks like noise. But it holds names, addresses, versions and sometimes a password. And you don't hold one company's keys, you hold all of them. Verizon's 2026 report, as summed up by the Cyber Readiness Institute, says 67% of the people using AI on work computers do it from an account the company doesn't control.

- **Never:** passwords, keys, recovery codes, customer lists, a full log or config file.
- **Swap first:** client to CLIENT-A, server to SERVER-1, every IP address to 10.0.0.X.
- **Fine:** an error code, a line from the maker's own docs, a made-up example.
- **Look at screenshots twice.** The other tab is in there too.

## Steps

1. **Try the picker.** It's [on this page](https://automationsquad.ai/learn/ai-for-msps/keep-out-of-ai/#tool).
2. **Paste ten lines, not ten thousand.** The ones around the error.
3. **Send the request below.** It makes you a swap list for your own logs.
4. **Print the [AI rules for techs](https://automationsquad.ai/learn-files/ai-for-msps/ai-rules-for-techs.md).** One page. Everybody signs it, you too.

## Prompt: Make me a swap list for my logs

Describe the log. Don't paste it.

```text
I want to ask AI about errors without leaking a client's details. Help me clean the text first, on my own computer.

The kind of text: [Windows event log, firewall log, email headers, config file]
The editor or shell I have: [Notepad++, VS Code, PowerShell, bash]

1. List what usually hides in this kind of text: names, machine names, addresses, emails, license keys, tokens, paths with a user's name in them
2. For each, give me one find-and-replace for my tool, with a MADE-UP line before and after
3. Use names that keep the sense: USER-1, SERVER-1, 10.0.0.X. The same thing must get the same name every time
4. Tell me what these rules would miss, so I can look for it by eye
5. Give me a final check: three searches to run before I paste anything

Don't ask me to paste the real text. If I do, and you see what looks like a password or a key, say so first and tell me to change it.
```

## How to tell it worked

- You can't tell which client it is.
- You ran it on a copy.
- You read the ten lines once more by eye.

An example written by Automation Squad, not a real result:

```text
MADE-UP LINE, BEFORE
login failed for m.ortiz from 203.0.113.24 on FERN-DC01

AFTER
login failed for USER-1 from 10.0.0.X on SERVER-1

THESE RULES MISS
A client's name inside a folder path. Names typed in a comment.

BEFORE YOU PASTE, SEARCH FOR
1. @
2. the client's name
3. the word "key"
```

## If you get stuck

Pasted a password by mistake? Change it now, then tell somebody. Deleting the chat isn't enough.

## More, when you need it

### Can a ticket trick our AI?

Yes. In 2025 Cato Networks showed it on a test setup. They sent a support ticket with hidden orders in it. When a helper used AI to handle it, the AI read other tickets and posted them back to the stranger. So an AI that reads tickets shouldn't also be able to open everything. More in [keep an agent safe](https://automationsquad.ai/learn/ai-agents/keep-an-agent-safe/).

### What may an AI agent do on client systems?

Look, and suggest. A person presses the button. Give it its own account with few rights, never a tech's admin login, and keep a log of what it did.

### Is a paid account safe enough?

Safer. Many business plans say they don't train on your words by default. Your contract with the client still counts. If it says their data stays with you, a chatbot is somebody else.

## Sources

- Cyber Readiness Institute: Verizon's 2026 breach report, summed up: https://cyberreadinessinstitute.org/news-and-events/verizon-dbir-2026-small-businesses-face-escalating-cyber-threats/
- SC World: a support ticket that tricked an AI: https://www.scworld.com/news/jira-tickets-become-attack-vectors-in-poc-living-off-ai-attack

This course was written with AI help, using Claude, which Anthropic makes. The facts come from CISA, NIST, Microsoft, Google, Nerdio, Kaseya and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, Fernhill IT is invented, and the prompts have not been run. It isn't legal or insurance advice.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from CISA, NIST, Microsoft, Google, Nerdio, Kaseya and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, Fernhill IT is invented, and the prompts have not been run. It isn't legal or insurance advice. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-msps/keep-out-of-ai/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

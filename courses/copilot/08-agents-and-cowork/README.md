# Copilot agents, Cowork and Copilot Studio

**Lesson page:** [automationsquad.ai/learn/copilot/agents-and-cowork/](https://automationsquad.ai/learn/copilot/agents-and-cowork/)  
**Course:** [Microsoft Copilot](../README.md), lesson 8

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to build a simple Copilot agent and know when Cowork or Copilot Studio fits better.

**Have ready:** a work account where agents are switched on. On a home plan, read the Cowork part.

## Three names, three jobs

A Copilot agent is a helper you set up once, with its own instructions and files. You make a simple one inside Copilot by describing it. No code.

| Tool | What it's for | Who can use it |
| --- | --- | --- |
| Agent Builder | A helper that answers from your files | Work accounts, on the web and in Teams on a computer |
| Cowork | Longer jobs across email, files and calendar, with your approval | Premium and Pro at home, or a work license with billing turned on |
| Copilot Studio | Agents that act in other systems or talk to customers | Companies, usually with IT |

## Steps

1. **Pick one question people keep asking you.** "How do I claim expenses?" is a better start than "help the whole team".
2. **Open Copilot on a computer.** Sign in with your work account and choose **New agent**. You can't build one on a phone.
3. **Describe it.** Paste the prompt below. Copilot fills in the name, description and instructions.
4. **Add the files.** Use the **+** in the chat box, or the **Configure** tab, to add the pages and files it may answer from.
5. **Try to break it.** On the **Try it** tab, ask five real questions. Include one that isn't in the files.
6. **Share it with one person.** Watch where they get stuck, fix that, then share it wider.

## Prompt: Describe your first agent

Paste it into New agent in Copilot.

```text
Create an agent that answers questions about [topic] for [who].
It may use only the files and sites I add.
Each answer: three sentences at most, then the name of the file it came from.
If the answer isn't there, say "I can't find that" and send people to [name or address].
It must never give [legal / medical / pay] advice or guess a number.
Suggest four starter questions people here would really ask.
```

## How to tell it worked

- It names the file behind each answer.
- It said "I can't find that" to your trick question.
- A coworker got an answer without your help.

## If you get stuck

No **New agent** button? Your company may have it switched off, or your license may not include it. Ask your IT team which one it is.

## More, when you need it

### What is Copilot Cowork?

Cowork does a longer job for you, step by step. You might ask it to prepare for a meeting or tidy your inbox. Choose **Cowork** next to **Chat** in the Copilot app.

It asks before it sends an email, posts a message or books a meeting. **Always allow** skips that question for the rest of the chat, so leave it alone at first.

- At home it's a preview for Premium and Pro, in the US and Canada
- At work it needs a license, and your company pays for what it uses
- You can put a job on a schedule
- A web page or email can hide instructions meant to fool it. Read each approval before you press the button

### What is Copilot Studio?

It's Microsoft's tool for building bigger agents. They can use other systems, follow a set flow, and work on a website or app for people outside your company.

| Way to pay | Price |
| --- | --- |
| With a Microsoft 365 Copilot license | Included for agents used inside Microsoft 365 |
| Credit pack | $200 a month for 25,000 credits |
| Pay as you go | By use, through an Azure account |

### Can a simple agent send emails or update another system?

No. Agents made in Agent Builder can't take actions in outside services. Microsoft says to copy the agent to Copilot Studio when you need that.

### What limits does Agent Builder have?

- Name: 30 characters
- Description: 1,000 characters
- Instructions: 8,000 characters
- It can also make pictures, charts and documents if you switch those on

### What happened to Copilot Tasks?

It's moving into Cowork. Scheduled tasks arrive switched off, so turn on the ones you still want. People on Personal and Family can look at old tasks but can't run new ones.

### Should I build an agent at all?

Not for a one-time job. A saved prompt does that. Build one when the same question comes up each week and the answer sits in a file. Our [AI agents course](https://automationsquad.ai/learn/ai-agents/) covers the ideas for any tool.

## Sources

- Microsoft: build agents in Agent Builder: https://learn.microsoft.com/en-us/plugins/agent-builder-build-agents
- Microsoft: get started with Cowork: https://support.microsoft.com/en-us/microsoft-365-copilot/get-started-with-cowork
- Microsoft: AI limits by plan: https://support.microsoft.com/topic/68530f1a-4459-4d02-9818-8233c1f673b8
- Microsoft: Copilot Studio prices: https://www.microsoft.com/en-us/copilot/pricing/copilot-studio
- Microsoft: changes to the Copilot app: https://support.microsoft.com/microsoft-365-copilot/learning/changes-microsoft-copilot-app

This course was written with AI help, using Claude, which Anthropic makes. Claude models are also one of the choices inside Copilot, so keep that in mind where we compare. The facts come from Microsoft's help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run.

---

This course was written with AI help, using Claude, which Anthropic makes. Claude models are also one of the choices inside Copilot, so keep that in mind where we compare. The facts come from Microsoft's help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/copilot/agents-and-cowork/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

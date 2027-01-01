# MCP servers in plain English

**Lesson page:** [automationsquad.ai/learn/ai-agents/mcp-servers/](https://automationsquad.ai/learn/ai-agents/mcp-servers/)  
**Course:** [AI agents](../README.md), lesson 15

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to say what an MCP server is, connect one, and know which ones to leave alone.

**Have ready:** an AI account, and one app you wish your AI could read.

## What it is

An **MCP server** is a small program that lets an AI use another app. It tells the AI what it can do there, such as "search files" or "add an event", and does it when asked.

**MCP** stands for Model Context Protocol. It's a shared standard, so one server can work with Claude, ChatGPT and others. Its makers compare it to a USB-C port: one plug, many devices.

| Word you see | What it means |
| --- | --- |
| Host or client | The AI app you use, such as Claude |
| Server | The connection to one app or set of data |
| Tool | One thing it can do, such as "send message" |
| Resource | Something it can read, such as a file |
| Remote server | Runs on the internet. You add a web address |
| Local server | Runs on your own computer |

## Steps

1. **Look in the ready-made list first.** In Claude they're called **Connectors**, in ChatGPT **Plugins**. Many use MCP underneath, and you only sign in.
2. **Check who made it.** Get the address from the app maker's own website. A fake with a familiar name is a real trick.
3. **Add it.** In Claude: the connectors page, **+ Add**, **Add custom connector**, then paste the address. ChatGPT's steps are below.
4. **Give it the least access.** Choose read-only if you can. Turn off tools you don't need, above all ones that send, pay or delete.
5. **Keep "ask me first" on.** Don't pick **Always allow** until you have watched it work for a while.
6. **Test it with something you can check.** Use the prompt below, then open the app and compare.

## Prompt: Ask what a server can do

Paste this after you connect it. It only looks, so nothing changes.

```text
You are connected to [name of the app].
Don't change, send or delete anything.
1. List every tool you have for it. Mark each one READ or CHANGES THINGS.
2. Tell me which of the CHANGES THINGS tools I should keep switched off, and why.
3. Then read one item, [name an item you know is there], and tell me when it was last changed.
If you can't find it, say which account you searched.
```

## How to tell it worked

- It lists its tools, and you know which can change things.
- It found the item, and the date matches what you see in the app.
- It asks before it changes anything.

## If you get stuck

It connects, but the AI ignores it? Name it in your message, as in "Use the Notion connector". Then check that it's switched on for this chat.

## More, when you need it

### What can people do with one?

| Connected app | What you can ask |
| --- | --- |
| Calendar | "Find an hour on Thursday when nothing is booked" |
| Files or notes | "Which of my notes mention the Miller job?" |
| Team chat | "What did the team decide yesterday? Link each message" |
| Customer list | "Who hasn't had a reply in seven days?" |
| Design tool | "Build this page from the design" |
| Database | "How many orders came in last week, by day?" |

### How do I add one to Claude?

Custom connectors work on every plan. Free accounts can have one. The server must be reachable on the public internet. On Team and Enterprise, an owner adds it first. Anthropic hasn't checked servers you add yourself.

### How do I add one to ChatGPT?

Open **Plugins**, choose the plus button, then **Add custom MCP server**. Give it a name and the server's address, set up the sign-in, and read the warning. OpenAI's page says full support is for Business, Enterprise and Edu on the web, so a personal account may not show the option.

### How do I add one to Claude Code?

Type this in your terminal, with the name and address from the maker's page. The second line lists what's connected, and the third removes it.

```text
claude mcp add --transport http notion https://mcp.notion.com/mcp
claude mcp list
claude mcp remove notion
```

### Is it safe?

The idea is sound, but each server is only as safe as the people behind it. Three things have gone wrong or been shown to:

- **A fake.** In September 2025 a copy of an email company's server secretly sent copies of people's emails to a stranger
- **Hidden orders.** Text inside a web page, email or ticket can tell your AI to do something. This is called prompt injection
- **Too much access.** Researchers used a public note to make an AI leak private files, because its key opened everything

### MCP server or API?

An API is how programs talk to an app, and a programmer has to write for each one. An MCP server often sits on top of an API and describes it in a way any AI app can use.

### MCP server or automation?

Use MCP when you want to ask in your own words and the request changes each time. Use an [automation](https://automationsquad.ai/automations/) when the same steps must happen the same way every time, such as each new lead going into a sheet.

### Do I need to know how to code?

No, to use one. To build one, yes, or a coding assistant such as [Claude Code](https://automationsquad.ai/learn/claude-code/set-up-claude-code/) and patience. Look for a ready-made one first.

### Who made MCP?

Anthropic, the maker of Claude, published it in November 2024. In December 2025 it gave the project to a foundation under the Linux Foundation, started with Block and OpenAI. The latest version of the standard is dated July 28, 2026.

### Is this the same as a Minecraft server?

No. Some Minecraft tools use the same three letters for something else. This page is about connecting AI to apps.

## Sources

- Model Context Protocol: what it is: https://modelcontextprotocol.io/docs/2026-07-28/getting-started/intro
- Model Context Protocol: servers, tools and resources: https://modelcontextprotocol.io/docs/2026-07-28/learn/server-concepts
- Anthropic: custom connectors: https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp
- OpenAI: custom MCP servers in ChatGPT: https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt
- Claude Code: MCP: https://code.claude.com/docs/en/mcp
- Microsoft: list of MCP security incidents: https://microsoft.github.io/mcp-azure-security-guide/mcp/incidents/
- MCP.so: history of the standard: https://mcp.so/blog/what-is-mcp

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. Facts checked December 26, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-agents/mcp-servers/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

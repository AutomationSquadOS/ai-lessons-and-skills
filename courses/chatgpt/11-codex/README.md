# Codex, the coding side of ChatGPT

**Lesson page:** [automationsquad.ai/learn/chatgpt/codex/](https://automationsquad.ai/learn/chatgpt/codex/)  
**Course:** [ChatGPT](../README.md), lesson 11

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to build a small tool by describing it, with safe limits on what Codex can touch.

**Have ready:** the ChatGPT desktop app and an empty folder. The Free plan works, with a smaller model.

## What it is

Codex is OpenAI's coding agent. You describe a tool, and it writes, runs and tests the code. Use it when the result is software that has to run.

| Place | Best for | Whose computer | Plans |
| --- | --- | --- | --- |
| ChatGPT desktop app | Beginners. Choose **Codex** in the product selector | Yours | All, Free included |
| Terminal (Codex CLI) | Typed commands and scripts | Yours | Plus and up |
| Editor add-on | People who read the code | Yours | Plus and up |
| Codex Cloud | Jobs that run while your computer sleeps | OpenAI's | Plus and up |
| Phone | Starting, approving and checking | OpenAI's, or yours if it's on | Plus lists iOS |

## Steps

1. **Install the app.** Get the ChatGPT desktop app from OpenAI's [quickstart page](https://learn.chatgpt.com/docs/quickstart), sign in and select **Codex**.
2. **Choose an empty folder.** Never your whole Documents folder or drive.
3. **Pick Ask for approval.** It is in the control under the message box. The app starts on **Approve for me**, where a second AI answers.
4. **Paste the request below.** Use your own prices and answer its questions.
5. **Test it with sums you know.** Try three real quotes. Then leave a box empty and type a huge number.
6. **Ask for one fix at a time.** Say what you did, what you saw and what you expected.

## Prompt: Build a quote calculator

One file, with no internet needed.

```text
Goal: Make a one-page quote calculator for my business in this folder.
Context: I am [a house painter]. I charge [$45 an hour], plus [$30 a room for paint]. My minimum job is [$200].
Constraints: One HTML file. No outside services, sign-ins or tracking. Easy to use on a phone. Ask me before you add anything I did not mention.
Done when: I can type hours and rooms and see the total. Blank, zero and negative entries show a clear message, not a price. Show me three worked examples so I can check the sums.
Ask me up to five questions before you start.
```

## How to tell it worked

- Three quotes you already knew come out right.
- An empty box shows a message, not a price.
- The file works with the internet off.

## If you get stuck

It seems stuck? It may be waiting for a yes or no. Look for a request.

## More, when you need it

### Which permission setting should I use?

Match the job in the [setting chooser](https://automationsquad.ai/learn/chatgpt/codex/#tool). We never suggest full access. In September 2026 one Windows user reported that Codex deleted hundreds of gigabytes while using it.

| What you want | In the app | In the terminal | Who answers requests |
| --- | --- | --- | --- |
| Look, don't touch | Set it in config.toml | **/permissions**, then Read Only | You |
| Work in one folder | **Ask for approval** | **/permissions**, then Auto | You |
| Same folder, fewer stops | **Approve for me** | **codex --approve-for-me** | A second AI |
| No limits at all | **Full access** | **--yolo** | Nobody. Avoid it |

### What is AGENTS.md?

A text file of rules that Codex reads before it works. Test examples with known answers are the most useful lines.

```text
# About
A quote calculator for [my painting business]. I am not a programmer.

# Rules
- Explain every change in one or two plain sentences.
- Prices live at the top of the file. Never change them unless I ask.
- Ask before adding a library, service or new file.

# Check before you say it is done
- 10 hours and 2 rooms must give [$510].
- An empty box must show a message, not a price.
```

### How do I install it in the terminal?

This is OpenAI's line for Mac and Linux. It needs Plus or higher. Compare it with OpenAI's page before you press Enter.

```text
curl -fsSL https://chatgpt.com/codex/install.sh | sh
```

### How do I get a way back?

Ask "Set up Git in this folder and save a checkpoint. Explain each step." Git is a free tool that saves versions. Keep a copy Codex can't reach as well.

### What does it cost?

There is no separate subscription. Codex and ChatGPT share one allowance.

| Plan | Price a month | What Codex gets | Limit |
| --- | --- | --- | --- |
| Free, Go | $0, $8 | Desktop app, GPT-6 Luna, still rolling out | Smaller. No number given |
| Plus | $20 | Everywhere, with GPT-6.3 Astra and GPT-6.2 Sol | Five-hour and weekly |
| Pro | $100, $200 or $500 | Same places, more use | Weekly only |
| Business, Standard | $25 a seat, or $20 billed yearly | Like Plus, with admin controls | Five-hour and weekly |
| API key | By use | App, terminal and editor. No cloud | What you spend |

### Common errors

| What you see | What it means | What to do |
| --- | --- | --- |
| It seems stuck | It may be waiting for a yes or no | Look for a request. If there's none, start a new chat with a smaller job |
| A download or web request fails | Commands have no internet by default | Read what it wants, then approve that one request |
| codex: command not found | Your open window doesn't know about the new program | Close the terminal and open a new one. If it still fails, run the install line again |
| It won't start, and your settings say **untrusted** | OpenAI retired that approval setting | Remove the line, or use the read only lines from the chooser |
| --full-auto is rejected | Old guides use it. It is no longer supported | Use **--approve-for-me** if you want fewer stops |
| Running scripts is disabled on this system | Windows is blocking PowerShell scripts | Follow OpenAI's Windows fix. On a work computer, ask IT first |
| A bwrap warning on Linux | The sandbox is missing a part | Install the bubblewrap package |
| **Approve for me** is missing | Old app version, or a company rule | Update the app, then ask your admin |
| No reply to **@codex review** | Reviews are off, or the project isn't connected | Check the review settings and the exact wording |

### Codex, Claude Code or Grok Build?

| Question | Codex | Claude Code | Grok Build |
| --- | --- | --- | --- |
| Can I use it free? | Yes, desktop app | No | Yes, with limited requests |
| First paid plan | $8 Go, or $20 Plus for the terminal and cloud | $20 Pro | $8 Plus |
| How it starts | Limited to your folder. In the app, an AI answers requests to go further | In the terminal, auto mode, with an AI check on risky steps | A sandbox, then an AI check, in the recommended mode |
| Message numbers published? | Yes, as estimates | No | No, only multiples |
| Included usage | Shared with ChatGPT | Shared with Claude chats | Shared with Grok. Other companies' models cost extra |

## Sources

- Approvals and security: https://learn.chatgpt.com/docs/agent-approvals-security
- Sandbox: https://learn.chatgpt.com/docs/sandboxing
- Permission modes: https://learn.chatgpt.com/docs/permission-modes
- Auto-review: https://learn.chatgpt.com/docs/sandboxing/auto-review
- Config basics: https://learn.chatgpt.com/docs/config-file/config-basic
- Quickstart: https://learn.chatgpt.com/docs/quickstart
- Codex CLI: https://learn.chatgpt.com/docs/codex/cli
- Editor extension: https://learn.chatgpt.com/docs/codex/ide
- Windows app: https://learn.chatgpt.com/docs/windows/windows-app
- Codex on GitHub: https://github.com/openai/codex
- Codex pricing: https://learn.chatgpt.com/docs/pricing
- Shared usage limits: https://help.openai.com/en/articles/20001625-understanding-chatgpt-and-codex-shared-usage-limits
- AGENTS.md: https://learn.chatgpt.com/docs/agent-configuration/agents-md
- Cloud environments: https://learn.chatgpt.com/docs/environments/cloud-environments
- GitHub reviews: https://learn.chatgpt.com/docs/third-party/github
- Best practices: https://learn.chatgpt.com/guides/best-practices
- Troubleshooting: https://learn.chatgpt.com/docs/reference/troubleshooting
- Report of deleted files on Windows: https://github.com/openai/codex/issues/46022
- Cursor is now Grok Build: https://grok.com/news/cursor-is-now-grok-build
- X subscription prices: https://docs.grok.com/x-subscription/pricing
- Claude Code permission modes: https://code.claude.com/docs/en/permission-modes
- Claude pricing: https://claude.com/pricing
- Codex CLI guide: https://roughworks.ca/blog/codex-cli-guide/

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. Facts checked December 26, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/chatgpt/codex/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

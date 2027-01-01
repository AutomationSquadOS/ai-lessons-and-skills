# Set up Claude Code

**Lesson page:** [automationsquad.ai/learn/claude-code/set-up-claude-code/](https://automationsquad.ai/learn/claude-code/set-up-claude-code/)  
**Course:** [Claude Code](../README.md), lesson 1

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to install Claude Code and build your first web page with it.

**Have ready:** a paid Claude plan, from $20 a month, or a pay-by-use Console account. The Free plan doesn't include Claude Code.

## What it is, and where to run it

Claude Code is Anthropic's coding assistant. You say what you want in plain English. It opens the files in your folder, makes the change, runs the result and fixes what broke. If you have never used a terminal, start with the desktop app.

| Place | Best for | Where it works |
| --- | --- | --- |
| Desktop app | Beginners | Your computer |
| Terminal | Full control | Your computer |
| VS Code or JetBrains | People who already use an editor | Your computer |
| Browser | Jobs that run while you are away | Anthropic's computers |
| Phone | Starting and checking jobs | Anthropic's computers, or your own through Remote Control |

## Steps

1. **Get the official install.** Use the [picker](https://automationsquad.ai/learn/claude-code/set-up-claude-code/#tool) for your computer. Skip the ads: in March 2026 researchers found fake install pages that led to password-stealing software.
2. **Make an empty folder.** Choose it in the app's **Code** tab. In a terminal, go to the folder and type `claude`. Then sign in.
3. **Choose Manual mode.** In a terminal, press Shift and Tab until the bar at the bottom shows manual. In the app, use the mode selector under the message box.
4. **Paste the request below.** Fill in the brackets first.
5. **Read, then approve.** Claude shows each change and waits. Not sure? Ask "What does this do, in plain words?"
6. **Open the page and ask for one change.** Double-click the HTML file. Say exactly what is wrong: "The phone number is hard to read. Make it bigger and dark blue."

## Prompt: Build your first page

It stays on your computer until you put it online.

```text
Make a one-page website in this folder for my business.
Business: [name, what you do, town]
Show: opening hours, phone number, three services, and an email link.
Keep it to one HTML file with no outside services.
Make it easy to read on a phone.
Ask me up to five questions first. Do not invent prices, reviews or facts.
```

## How to tell it worked

- The page opens in your browser and reads well on a phone.
- It has no price, review or fact that you didn't give.
- Claude asked before it changed a file.

An example written by Automation Squad, not a real result:

```text
index.html
Riverside Mowing, Dayton
Open: Monday to Saturday, 8 to 6
Services: mowing, edging, leaf cleanup
Email us: [you did not give an address. What should it be?]
```

## If you get stuck

See "command not found"? Open a new terminal window first. For anything else, type `claude doctor`. It checks your setup and changes nothing.

## More, when you need it

### Which permission mode should I use?

In the terminal and VS Code, new sessions now start in auto mode, which works without asking about most steps. Many older guides still say it asks first.

**Update before February 16, 2027.** From that day auto mode needs Claude Code 2.1.345 or later, or Claude Desktop 19.9903.1 or later. An older version may lose auto mode.

| Mode | What Claude does without asking | Use it when |
| --- | --- | --- |
| Manual | Reads files. Asks before most edits and commands | You are new, or the files matter |
| Accept edits | Edits files and runs common file commands in your folder, including delete | You have a backup and will review at the end |
| Plan | Looks around, then proposes a plan | The job is large or unclear |
| Auto | Most things, with an AI check on risky steps | You trust the task and could undo the damage |
| Bypass permissions | Nearly everything | Never on your own computer. Anthropic keeps it for isolated machines |

### How do I stay safe?

- **Back up first.** `/rewind` restores files Claude edited, but not files a command deleted. One Windows user reported losing about 50 GB in November 2026
- **Work in one project folder,** never your home folder or Documents
- **Keep secrets out.** No passwords, card numbers or customer lists
- **Get a developer to review it** before you take payments or store customer details with something it built

### Can I use Claude Code for free?

Not on the Free plan. These programs give it away to the people they accept. A guest pass from a friend on Max or Ultra gives you seven days of Pro if you have never paid for Claude. It asks for a card and turns into a paid plan unless you cancel.

| You are | What is offered | Main rule | Dates |
| --- | --- | --- | --- |
| US K-12 educator | Claude for Teachers, free, with Claude Code | Anthropic verifies you. Not for pupils | Free through July 30, 2028 |
| Open source maintainer | Six months of Claude Ultra, normally $200 a month | One of several tests, such as 100 merged pull requests in 12 months to projects you don't own | No deadline stated |
| Student | No standard Claude discount. Universities can buy a campus plan | Ask your IT office if your school has it, and if it includes Claude Code | Not stated |
| Nonprofit | Discounted Team and Enterprise plans | Apply as an organization | Not stated |
| Startup | Claude Startups, with API credits | Closed. The page says the current group is full | Next opening not stated |

### Which free tools do a similar job?

For most beginners, Codex is the easiest to try. Antigravity has [its own lesson](https://automationsquad.ai/learn/gemini/antigravity/). Check what each company may do with your code.

| Tool | What you get for $0 | Published limit | Your code and AI training |
| --- | --- | --- | --- |
| Codex, by OpenAI | The GPT-6 Luna model in the desktop app. No terminal or cloud version | No number. “Subject to rollout” | On by default for personal plans. You can switch it off |
| Antigravity, by Google | Gemini Helium and Hydrogen in the app, terminal and editors | No number. Refreshed weekly | May be used, by Google's terms. You can switch it off in Settings |
| GitHub Copilot Free | Agent mode, terminal tool and app. It picks the model for you | 2,000 code suggestions a month, plus an AI credit allowance with no number | May be used, since April 24, 2026. You can opt out |
| OpenCode | Ten free chat models in an open source tool | No number. Each is free “for a limited time” | Depends on the model. Several may use your data, so read the privacy notes on [OpenCode's page](https://opencode.ai/docs/zen/) first |
| Grok Build, once Cursor | A free plan with “limited” use | No number, and the page doesn't say how much of Grok Build is in it | Not stated on that page. Check privacy settings first |

### Pay by use, or pay $20 for Pro?

Pay by use is cheaper only for a few short sessions. On an average company developer's day, Pro costs less from the second day of the month. For every plan and price, see [how much Claude Code costs](https://automationsquad.ai/learn/claude-code/what-it-costs/).

| A day like this | Cost by use | Days that $20 buys |
| --- | --- | --- |
| One short session, Sonnet 5.6 | $0.27 | 72 |
| One short session, Opus 5.6 | $0.55 | 36 |
| Average company developer | $13 | 1 |
| Heavy day | $30 | 0 |

### Can I run it with a local model?

Yes, with a strong computer and lower expectations. Ollama says coding tools need at least 64,000 tokens of context. Anthropic says it doesn't support Claude Code with other companies' models. Ollama's one-line start is below. We have not run it.

```text
ollama launch claude
```

### What do the common errors mean?

| What you see | What it means | What to do |
| --- | --- | --- |
| claude: command not found, or “not recognized” | Your computer does not know where Claude Code is | Open a new window first. If it still fails, use the fix below |
| The token '&&' is not a valid statement separator | You are in PowerShell with the Command Prompt line | Use the PowerShell line from the picker |
| 'irm' is not recognized | You are in Command Prompt with the PowerShell line | Use the Command Prompt line from the picker |
| syntax error near unexpected token '<' | The download returned a web page, not the installer | Try again later, or install with Homebrew or WinGet |
| You've hit your session limit | Your plan's five-hour limit is used up | Wait for the time shown. Changing model does not help here |
| 529 Overloaded | Anthropic's servers are busy. It is not your limit | Wait a few minutes and check the status page |
| Prompt is too long | The conversation has grown too large | Type **/compact** to shorten it, or **/clear** to start again |
| The **Code** tab asks you to upgrade | You are on the free plan, or signed in to the wrong account | Sign in with the account that has the paid plan |

### Claude Code, Codex or Grok Build?

Start with the one that comes with the AI you already pay for.

| Tool | Choose it if | Starting price | Watch out for |
| --- | --- | --- | --- |
| Claude Code | You use Claude, or want the terminal, an app and the browser in one plan | $20 a month | No free version. The limit is shared with your chats |
| Codex | You already pay for ChatGPT, or want to try one for free | Free to try, $20 a month for Plus | Free use has a smaller model and fewer places to run. See our [Codex guide](https://automationsquad.ai/learn/chatgpt/codex/) |
| Grok Build, once Cursor | You want a full code editor where you see and edit every file | Free plan, then $8 a month for Plus | Using other companies' models costs extra |

### How do I update or uninstall it?

Use the same tool you installed it with. For the official installer, set the [picker](https://automationsquad.ai/learn/claude-code/set-up-claude-code/#tool) to **Uninstall it**. Removing the program doesn't cancel your plan. [Uninstall Claude Code, or fix it](https://automationsquad.ai/learn/claude-code/uninstall-or-fix/) has every step, leftovers included.

| Tool | Install | Update | Uninstall |
| --- | --- | --- | --- |
| Homebrew | brew install --cask claude-code | brew upgrade claude-code | brew uninstall --cask claude-code |
| WinGet | winget install Anthropic.ClaudeCode | winget upgrade Anthropic.ClaudeCode | winget uninstall Anthropic.ClaudeCode |
| npm | npm install -g @anthropic-ai/claude-code@latest | Run the install line again | npm uninstall -g @anthropic-ai/claude-code |

## Sources

- Anthropic: Auto mode changes on February 16: https://claude.com/changelog/auto-mode-changes-february-16
- Claude Code overview: https://code.claude.com/docs/en/overview
- Quickstart: https://code.claude.com/docs/en/quickstart
- Terminal guide: https://code.claude.com/docs/en/terminal-guide
- Setup: https://code.claude.com/docs/en/setup
- Permission modes: https://code.claude.com/docs/en/permission-modes
- Security: https://code.claude.com/docs/en/security
- Checkpointing: https://code.claude.com/docs/en/checkpointing
- Data usage: https://code.claude.com/docs/en/data-usage
- CLAUDE.md and memory: https://code.claude.com/docs/en/memory
- Best practices: https://code.claude.com/docs/en/best-practices
- Costs: https://code.claude.com/docs/en/costs
- Claude pricing: https://claude.com/pricing
- The holiday usage offer: https://support.claude.com/en/articles/19096155
- Install Claude Desktop: https://support.claude.com/en/articles/10065433-install-claude-desktop
- Report of a deleted user folder: https://github.com/anthropics/claude-code/issues/106818
- Fake Claude Code install guides: https://www.bleepingcomputer.com/news/security/fake-claude-code-install-guides-push-infostealers-in-installfix-attacks/
- Claude Code usage complaints: https://the-decoder.com/anthropic-says-claude-codes-usage-drain-comes-down-to-peak-hour-caps-and-ballooning-contexts/
- Codex pricing: https://learn.chatgpt.com/docs/pricing
- Cursor is now Grok Build: https://grok.com/news/cursor-is-now-grok-build
- X subscription prices: https://docs.grok.com/x-subscription/pricing
- Guest passes: https://support.claude.com/en/articles/12875061-claude-code-guest-passes
- Guest pass terms: https://www.anthropic.com/legal/guest-pass-terms
- API credits: https://support.claude.com/en/articles/8977456-how-do-i-pay-for-my-claude-api-usage
- Claude for Teachers: https://www.anthropic.com/news/claude-for-teachers
- Open source program: https://claude.com/open-source-max
- Claude Startups: https://claude.com/programs/startups
- Claude Code page: https://docs.ollama.com/integrations/claude-code
- Context length: https://docs.ollama.com/context-length
- What is not supported: https://docs.ollama.com/api/anthropic-compatibility
- The Register: https://www.theregister.com/2026/04/02/trojanized_claude_code_leak_github/?td=rt-3a

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours, and we have not run them.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours, and we have not run them. Facts checked December 26, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/claude-code/set-up-claude-code/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

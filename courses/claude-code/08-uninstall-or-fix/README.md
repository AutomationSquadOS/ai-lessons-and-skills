# Uninstall Claude Code, or fix it

**Lesson page:** [automationsquad.ai/learn/claude-code/uninstall-or-fix/](https://automationsquad.ai/learn/claude-code/uninstall-or-fix/)  
**Course:** [Claude Code](../README.md), lesson 8

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to remove Claude Code completely, or get it running again when it won't start.

**Have ready:** the computer it's on, and ten minutes. If you can remember how you installed it, even better.

## Use the tool you installed it with

Most people used the official install line, so start with that row. Removing the program doesn't cancel your plan, and it leaves your settings and old chats on the computer until you delete them too.

| You installed it with | Remove it with |
| --- | --- |
| The official install line | The commands in the box below |
| Homebrew | `brew uninstall --cask claude-code` |
| WinGet | `winget uninstall Anthropic.ClaudeCode` |
| npm | `npm uninstall -g @anthropic-ai/claude-code` |

## Steps

1. **Only broken? Check it first.** Type `claude doctor` in your terminal. It looks at the install and the settings, changes nothing, and suggests fixes.
2. **Find out which copy you have.** On Mac or Linux, type `which -a claude`. On Windows, type `where.exe claude`. Two lines mean two copies, and that alone causes odd errors.
3. **Close Claude Code.** Close your editor as well if you use it there.
4. **Remove it.** Use the matching row above. For the official install, copy the box below.
5. **Open a new terminal and type claude.** You want to see "command not found". If it still starts, there is a second copy. Go back to step 2.
6. **Decide about the leftovers.** Your settings and past sessions sit in a folder called `.claude`. Keep it if you may come back.

## Prompt: Remove the official install on Mac or Linux

Paste both lines into the terminal, exactly as they are. They delete the program and its old versions, and leave your settings alone.

```text
rm -f ~/.local/bin/claude
rm -rf ~/.local/share/claude
```

## How to tell it worked

- A new terminal says it can't find `claude`.
- Your own project folders are still there.
- If you're done paying too, Billing shows an end date.

## If you get stuck

Still there after you removed it? Look for a second copy with step 2. An old version may sit in `~/.claude/local`.

## More, when you need it

### How do I uninstall it on Windows?

Open PowerShell and paste these. They remove the official install. If you used WinGet or npm, use the line in the table instead.

```text
Remove-Item -Path "$env:USERPROFILE\.local\bin\claude.exe" -Force
Remove-Item -Path "$env:USERPROFILE\.local\share\claude" -Recurse -Force
```

### How do I delete the settings and history too?

This can't be undone. It removes your settings, connected servers, permissions and past sessions for every project. Uninstall the VS Code extension, the JetBrains plugin and the Claude desktop app first, or the folder comes back.

These two lines are for Mac and Linux. On Windows, delete the folder `.claude` and the file `.claude.json` in your user folder.

```text
rm -rf ~/.claude
rm ~/.claude.json
```

### "command not found: claude" right after installing

Open a new terminal window first. That's often all it takes. If it still fails on a Mac, the computer doesn't know where to look. These two lines tell it.

```text
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.zshrc
source ~/.zshrc
```

### What do the other install errors mean?

| You see | Do this |
| --- | --- |
| syntax error near unexpected token '<' | You got a web page, not the installer. It may be a network block, or your country isn't covered |
| irm is not recognized | That line is for PowerShell, and you're in Command Prompt. Open PowerShell |
| Killed | The computer ran out of memory. Close things and try again |
| Auto-update failed | Type `claude update` |
| App unavailable in region | Claude Code isn't offered in your country |

### It keeps asking me to log in

Type `/logout`, close Claude Code, start it again and sign in fresh. If the browser doesn't open, press `c` to copy the link and paste it yourself. Copy the whole code it gives you, including the # in the middle.

### It's frozen or very slow

- Press **Ctrl+C** once to stop the current job
- Still stuck? Close the window. Then type `claude --resume` in the same folder to pick up where you were
- Long session? `/compact` makes it shorter
- `claude --safe-mode` starts it without add-ons. If it's fast that way, one of them is the problem

### Does uninstalling cancel my plan?

No. You keep paying until you cancel. [Cancel Claude](https://automationsquad.ai/learn/claude/cancel-subscription/) has the steps.

### Can I use it without the terminal?

Yes. The Claude desktop app has Claude Code in it, with windows and buttons. Many install errors can't happen there. The [setup lesson](https://automationsquad.ai/learn/claude-code/set-up-claude-code/) compares the choices.

## Sources

- Anthropic: uninstall Claude Code: https://code.claude.com/docs/en/setup#uninstall-claude-code
- Anthropic: install and login problems: https://code.claude.com/docs/en/troubleshoot-install
- Anthropic: troubleshooting: https://code.claude.com/docs/en/troubleshooting

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours, and we have not run them.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours, and we have not run them. Facts checked December 26, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/claude-code/uninstall-or-fix/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

# Claude Code hooks

**Lesson page:** [automationsquad.ai/learn/claude-code/hooks/](https://automationsquad.ai/learn/claude-code/hooks/)  
**Course:** [Claude Code](../README.md), lesson 5

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to make something happen every time, without relying on Claude to remember.

**Have ready:** Claude Code set up, and five minutes. You will edit one settings file.

## Do you need a hook?

A hook is a line your computer runs at a set moment, such as when Claude finishes. Claude doesn't decide whether to run it, so it can't forget. Often a simpler tool is better.

| You want | Use | Why |
| --- | --- | --- |
| Claude to know a fact or a preference | A CLAUDE.md line | Free to write in plain words. Claude can miss it |
| Claude never to open or edit a file, or always to ask first | A permission rule | One line and no code. Claude Code enforces it |
| The same multi-step job done your way | [A skill](https://automationsquad.ai/learn/claude/claude-skills/) | Claude reads the steps and uses judgment |
| The same action every single time | A hook | It runs on its event, with no judgment needed |
| A plain beep, nothing more | The terminal bell setting | One setting: **preferredNotifChannel** |

## Steps

1. **Pick the job in the builder.** Choose your computer and where it should apply. The [builder](https://automationsquad.ai/learn/claude-code/hooks/#tool) gives you the settings and the file they go in.
2. **Test the line on its own.** Paste the command into your terminal. If it fails there, it fails in a hook.
3. **Save the settings.** If the file already has text in it, don't paste over it. Use the prompt below.
4. **Check that it loaded.** Type `/hooks` in Claude Code. Your hook should be under its event.
5. **Set it off for real.** In Manual mode, ask for something that needs your OK, then switch to another window and wait.

## Prompt: Add a hook without losing your settings

Paste the setup from the builder where it says to.

```text
Add the hook below to my settings file. Keep every setting that is already there.
Show me the change before you save it, then check that the file is valid JSON.

[paste the setup here, and say which file]
```

## How to tell it worked

- `/hooks` lists it under the right event.
- The alert or block happened when you set it off.
- Your older settings are still in the file.

## If you get stuck

The hook is listed but never runs? The matcher is probably lowercase or misspelled. Write "Edit|Write", with capitals.

## More, when you need it

### Show me one: a pop-up when Claude needs you (Mac)

This is a complete settings file for `~/.claude/settings.json`. The builder has the Windows and Linux versions.

```text
{
  "hooks": {
    "Notification": [
      {
        "matcher": "permission_prompt|idle_prompt",
        "hooks": [
          {
            "type": "command",
            "command": "osascript -e 'display notification \"Claude Code needs your attention\" with title \"Claude Code\"'",
            "async": true
          }
        ]
      }
    ]
  }
}
```

### How do I block edits to a file?

Start with a permission rule. This one stops Claude's file tools from reading or editing a file named .env, where passwords often sit. Claude can still reach a file with a shell command, so keep real secrets out of the folder.

```text
{
  "permissions": {
    "deny": ["Read(.env)"]
  }
}
```

### Which events matter most?

Anthropic lists 35 events. These are the ones you are most likely to use.

| Event | When it runs | Can it stop it? | Use it for |
| --- | --- | --- | --- |
| Notification | Claude is waiting for you, or something else needs your attention | No | A pop-up or a sound |
| Stop | Claude finishes an answer | Yes, it sends Claude back to work | A “done” sound |
| PreToolUse | Just before Claude edits a file, runs a command or uses another tool | Yes | Block a file or a command |
| PostToolUse | Just after a tool worked | No, it already happened | Tidy the file, keep a log |
| SessionStart | A session starts, resumes, or carries on after a clear or a compaction | No | Give Claude a reminder |
| UserPromptSubmit | You send a message, before Claude reads it | Yes | Add today's facts to each message |
| PermissionRequest | Claude is about to ask for your OK | By JSON only | An instant alert |
| SessionEnd | The session closes | No | Clean up temporary files |

### Where does the file go?

| File | Works in | Who gets it |
| --- | --- | --- |
| ~/.claude/settings.json | All your projects | Only you, on this computer |
| .claude/settings.json | One project | Everyone you share the project with |
| .claude/settings.local.json | One project | Only you |

### What do exit codes do?

| Code | What Claude Code does | Watch out |
| --- | --- | --- |
| 0 | Carries on. Your normal permission prompts still apply | It isn't an approval |
| 2 | Blocks the action, on events that can. Your error message tells Claude why | On a **Notification** hook it does nothing |
| 1 or another number | Shows a failure on most events, and **the action goes ahead** | The classic mistake in a “blocker” copied from elsewhere |

### Are hooks safe?

Hooks run with your full permissions and no prompt. A project you download can bring its own. Check Point researchers used one to start a program as soon as someone trusted the folder.

Before you open a stranger's project, list its hooks with this line on Mac or Linux. Then read each file it names. Plugins can add hooks too.

```text
grep -rnE '"?hooks"?[[:space:]]*:' .claude
```

### Why isn't my hook working?

| What you see | Likely cause | Fix |
| --- | --- | --- |
| /hooks doesn't list it | An extra comma, a comment in the file, or the wrong file | Run **claude doctor**. The file is .claude/settings.json, and .claude.json is a different one |
| Listed, but never runs | The matcher is lowercase, misspelled or written as a list in [ ] | Write one text, such as "Edit|Write" |
| Nothing runs in a new folder | You haven't accepted the trust question | Start Claude Code there and answer it, after the check above |
| jq: command not found | The helper isn't installed | Install jq, then open a new terminal window |
| Permission denied on a script | The script file isn't allowed to run | **chmod +x** and the script's path, on Mac and Linux |
| “hook failed”, but the action went ahead | It ended with 1, or didn't start | Use exit 2 to block, and add onFailure |
| The JSON answer is ignored | Your terminal's startup file prints a greeting first | Print it only in interactive windows |
| No pop-up, though the command works | You were typing, it came too soon, or no OK was needed | Wait with another window in front. See recipe 1 |
| “Git Bash wasn't found” on Windows | A Bash-style hook ran in PowerShell | Install Git for Windows, or use the Windows version |

## Sources

- Anthropic: Automate actions with hooks: https://code.claude.com/docs/en/hooks-guide
- Anthropic: Hooks reference: https://code.claude.com/docs/en/hooks
- Anthropic: Permissions and folder trust: https://code.claude.com/docs/en/permissions
- Anthropic: Settings files: https://code.claude.com/docs/en/settings
- Anthropic: Debug your configuration: https://code.claude.com/docs/en/debug-your-config
- Anthropic: CLAUDE.md, skills, hooks and more compared: https://code.claude.com/docs/en/features-overview
- Anthropic: Terminal bell and notifications: https://code.claude.com/docs/en/terminal-config
- Check Point Research: attacks through project files, February 2026: https://research.checkpoint.com/2026/rce-and-api-token-exfiltration-through-claude-code-project-files-cve-2025-59536/

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours, and we have not run them.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours, and we have not run them. Facts checked December 26, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/claude-code/hooks/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

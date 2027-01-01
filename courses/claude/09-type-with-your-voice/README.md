# Type with your voice in any app

**Lesson page:** [automationsquad.ai/learn/claude/type-with-your-voice/](https://automationsquad.ai/learn/claude/type-with-your-voice/)  
**Course:** [Claude](../README.md), lesson 9

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to hold a key, talk, and have your words typed for you.

**Have ready:** the Claude desktop app on macOS 14 or later, Windows, or Linux with X11, and a microphone. The free plan works. Quick write is in beta.

## Two things it does

**Dictate:** you hold a key and talk, and your words appear where the cursor is, in your email, a document or a form. **Write for me:** you hold two keys and say what you need, such as "reply that Thursday works", and Claude writes it there.

## Steps

1. **Turn it on.** In the Claude desktop app, open **Settings**, **Desktop app**. Under **Quick write**, turn on **Dictate anywhere**. Read the notice and click **Got it**.
2. **Allow it on a Mac.** Say yes to **Accessibility** and **Microphone** when your Mac asks.
3. **Dictate a sentence.** Click in an email. Hold **Right Command** on a Mac, or **Right Ctrl** on Windows and Linux. Talk, then let go.
4. **Ask for a draft.** Hold **Right Command + Right Option**, or **Right Ctrl + Right Shift**, and say what you want written.
5. **Fix something you wrote.** Select the text first, hold the same two keys and say "shorter and friendlier". Links and bold in that text are lost.
6. **Read it before you send it.** It types for you, but you press Send. Esc cancels.

## Prompt: Say this out loud

Open a reply to a real email, hold the two keys and read this with your own details.

```text
Write a reply. Say yes to [Thursday at 2], ask [who else is coming], and thank them for [the notes]. Three sentences, friendly, no greeting line.
```

## How to tell it worked

- Your words show up in another app, not in Claude.
- Names and numbers are spelled right.
- You know which key only types and which keys ask Claude.

## If you get stuck

Nothing happens when you hold the key? Hold it a little longer and press nothing else. Then check that **Dictate anywhere** is on, Claude may use the microphone, and you're online. No Quick write in Settings? Update the app. On a work computer an admin may have to turn it on.

## More, when you need it

### Which keys do what?

| You want to | Mac | Windows and Linux |
| --- | --- | --- |
| Dictate | Right Command | Right Ctrl |
| Ask Claude by voice | Right Command + Right Option | Right Ctrl + Right Shift |
| Ask Claude by typing | Right Option | Right Alt |
| Cancel | Esc | Esc |

### What can I say to it?

- "Turn these notes into a polite email to a customer"
- "Make this half as long"
- "Rewrite this as a clear request for an AI, with the goal, the details and the format I want"
- "What does this paragraph mean?" with the text selected

### Will it type my "ums"?

By default Claude tidies what you say, so you can correct yourself as you talk. For your exact words, turn off **Clean up dictation**. Add names it gets wrong under **Words to recognize**. Dictation stops by itself after two minutes.

### Does it use up my plan?

Asking Claude to write, and dictation that Claude cleans up, count toward your limit. They don't show up in your chat history.

### What does Claude hear and keep?

- Audio is sent once you have held the key for 0.7 seconds, and that includes people talking near you. Anthropic says the audio isn't stored
- Requests and cleaned-up dictation stay in a list until you delete them, under **Settings**, **Privacy**, **Your data**, **Quick write**. Anthropic also keeps its own record for a limited time
- Anthropic says none of it trains its models, unless something is flagged for a safety review
- It takes no screenshots. It may ask to read the text in a window. Say no if other people's messages are in it
- While it is on, Claude checks which key you press. Anthropic says it doesn't keep what you type

### Where doesn't it work?

- Terminals, password managers and password boxes
- Apps you put on the never-type list
- Rewriting selected text in Google Docs. Paste the text into the typing box instead
- Linux with Wayland

### I don't want to install anything

Windows and Macs have their own dictation built in, and your phone's keyboard has a microphone button. They type what you say and don't rewrite it the way you ask.

## Sources

- Anthropic: Use quick write in Claude Desktop: https://support.claude.com/en/articles/18981055
- Anthropic: Dictate with quick write: https://claude.com/changelog/dictate-with-quick-write

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. Facts checked December 25, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/claude/type-with-your-voice/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

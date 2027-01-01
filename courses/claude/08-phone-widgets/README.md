# Make a phone widget with Claude

**Lesson page:** [automationsquad.ai/learn/claude/phone-widgets/](https://automationsquad.ai/learn/claude/phone-widgets/)  
**Course:** [Claude](../README.md), lesson 8

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to describe a widget and put it on your Home Screen.

**Have ready:** a Claude Pro, Max or Ultra plan and the latest Claude app, on iOS or iPadOS 26.4 or later, or Android 12 or later. Widgets are in beta.

## How it works

You describe the widget in a normal chat in the Claude app, and Claude builds it. You then add it to your Home Screen like any other widget. To change it later, go back to the same chat and say what is wrong.

## Steps

1. **Pick one thing you check every day.** A countdown, a water count, today's meetings. One small job works better than a dashboard.
2. **Ask in a normal chat.** Use the Claude app on your phone and the prompt below. Incognito chats can't make widgets. For a head start, open **Settings**, **Widgets** and choose a template.
3. **Add it on iPhone or iPad.** Open the Claude app once. Touch and hold the Home Screen, tap **Edit**, **Add Widget**, choose Claude and pick a size.
4. **Add it on Android.** In the chat, pick a size and tap **Add to home screen**, then confirm.
5. **Read the question before you tap Allow.** Claude asks when a widget wants to use a connected app, a website or Claude itself. Allow only what the widget needs.
6. **Fix it in the same chat.** "Make the number bigger" is enough. Most changes arrive by themselves. If the widget shows **Update**, tap it.

## Prompt: Ask for your first widget

This one needs no connected app, so there is little to set up.

```text
Make me a Home Screen widget, small size.
It counts down the days to [event] on [date].
Show the number big, with the event name under it.
Style: [dark background, one bright color].
Use no connected apps, no websites and no location.
When it's ready, tell me how to add it to my phone.
```

## How to tell it worked

- The widget is on your Home Screen and the number of days is right.
- You can read it at arm's length.
- It asked for no access you didn't expect.

## If you get stuck

Can't find Claude under Add Widget on iPhone? Turn off **Require Face ID** for the Claude app, then look again. If your plan doesn't include widgets, the widget says it isn't available for your account.

## More, when you need it

### Which widgets are worth making?

- **No access needed:** a countdown, a habit or water count, a packing list
- **One connected app:** your next meeting, or the open items in one Google Sheet
- **A morning note:** Claude sets up a scheduled task that writes it. Each run uses some of your limit

### How fresh are the numbers?

Expect a new value every 15 to 60 minutes, because the phone decides when. Don't use one for anything you need to the minute, such as a train or a stock price. On Android, Battery Saver stops the updates until you tap the widget or open Claude.

### Does it use up my plan?

Yes. Making or changing a widget counts, and so does each answer a widget gets from Claude, up to 30 a day for each widget on each device. If you have turned on usage credits, widgets can spend those once your plan's limit is reached. See [Claude plans and limits](https://automationsquad.ai/learn/claude/plans-and-limits/).

### What can't a widget do?

- Use more than one connected app
- Use most finance, health and fitness apps
- Ring or send a notification, on Android
- Go on the lock screen, on Android. On iPhone it can
- Be shared. The other person asks Claude for their own

### What happens to what I type into it?

It is saved only on that device. It isn't backed up, and you lose it when you sign out, change phones or delete the app. Don't keep anything there you can't lose, and don't type in passwords.

### It stopped updating. Why?

Open the Claude app at least once a week. A widget that uses a connected app, a location or a scheduled task can stop after about seven days without it.

### How do I get rid of one?

Taking it off the Home Screen doesn't delete it, and its scheduled task can keep running. Open it under **Artifacts** and delete it there. Then check **Scheduled** for a task it left behind.

### I have the free plan. Is there anything for me?

On iPhone, the standard Claude widget has buttons for a new chat, dictation and the camera. Add it the same way. It isn't one you design.

## Sources

- Anthropic: Home Screen widgets from Claude: https://claude.com/changelog/home-screen-widgets-from-claude
- Anthropic: Make widgets on iPhone and iPad: https://support.claude.com/en/articles/18999074
- Anthropic: Make widgets on Android: https://support.claude.com/en/articles/18999073
- Anthropic: The Claude widget and shortcuts on iPhone: https://support.claude.com/en/articles/10263469-use-claude-app-intents-shortcuts-and-widgets-on-ios

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. Facts checked December 25, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/claude/phone-widgets/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

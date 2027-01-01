# Share a chat or something you made

**Lesson page:** [automationsquad.ai/learn/claude/share-chats-and-artifacts/](https://automationsquad.ai/learn/claude/share-chats-and-artifacts/)  
**Course:** [Claude](../README.md), lesson 6

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to send someone a chat, a document or a small app, and know exactly what they can see.

**Have ready:** a chat or an artifact you are happy for someone else to see. Set up sharing on a computer, because the phone apps can't do all of it.

## Email or link?

Everything starts private. **An email invite** is for one person. **A public link** works for anyone who gets hold of it, so treat it like a page on the open web.

| What you share | By email | By link |
| --- | --- | --- |
| A chat | All plans | Free, Pro, Max, Ultra. Not Team or Enterprise |
| A doc, sheet or slides | Paid plans, beta | All plans. Free accounts must be 30 days old |
| Another artifact, such as a small tool | Paid plans, beta | Paid plans |
| An older artifact with a **Publish** button | No | Free, Pro, Max, Ultra |

## Steps

1. **Read it once as a stranger.** Look for names, prices, account numbers and anything a client told you. The prompt below helps.
2. **Click Share.** It is at the top right. In a chat without it, open the **···** menu next to the chat's name.
3. **Type an email, or copy a link.** Choose email unless you truly want it to travel.
4. **Pick what they may do.** For an artifact: **Viewer** reads, **Commenter** adds notes, **Editor** changes it. A shared chat is read-only.
5. **Open the link in a private window.** You see what a stranger sees. Fix it now, not after ten people have it.

## Prompt: Check a chat before you share it

Run it in the chat you plan to share, then read back through the chat yourself. Claude can miss one.

```text
I want to share this chat with [who].
List everything in it that they should not see: names, contact details, prices, account numbers, health or money details, passwords, and anything a client told me.
For each one, say which message it is in, without repeating the detail itself.
Then say whether I should share this chat, or ask you for a clean summary in a new chat instead.
```

## How to tell it worked

- The private window shows only what you meant to share.
- An invited person can open it, and a second person with the same chat invite can't.
- The chat is listed under **Settings**, **Privacy**, **Shared chats**.

## If you get stuck

They see "You need access"? For a chat, they must sign in with the exact email address you invited.

## More, when you need it

### What does the other person see in a shared chat?

| Part of the chat | Do they see it? |
| --- | --- |
| Messages up to the moment you shared | Yes |
| Messages you send later | No, until you choose **Update shared chat** |
| Artifacts | Yes, in most chats. Some newer chats share a copy that leaves them out |
| Files you attached | No. Coworkers on a Team or Enterprise plan may |
| Raw data from connected apps | No, but Claude's answers about it, yes |

### Can Google find my shared chat?

Anthropic asks search engines to leave shared chats out, and each address is long and random. It can't stop someone from posting the link, or copying the page. Turning the link off doesn't remove copies people already made.

### How do I stop sharing?

- **A chat:** open **Share** and turn it off or set it to private. All of them are listed under **Settings**, **Privacy**, **Shared chats**
- **An artifact:** click **Shared**, then set it to **Only people invited**. Remove invited people one by one, because they keep access until you do
- **An older published artifact:** choose **Unpublish**. You can't publish that one again, and its saved data is deleted

### Can someone forward my artifact invite?

Yes, so send it to the right address. Anyone holding the email can accept it with their own Claude account, though each invite works once. Pending invites end after 30 days, and one artifact can have 50 outside people.

### What is different on a work account?

On Team and Enterprise, an owner decides whether anything can leave the company. Chats have no public links there. You can share with coworkers by name, or with everyone at the company. When a coworker opens an artifact that reads a connected app, it uses their access and not yours.

### Can I turn an artifact into an app on my computer?

Yes, in beta on every plan, with an up-to-date Claude app for Mac, Windows or Linux. Open the artifact there, open the menu on its title and choose **Install as app**. It gets its own window and icon. Docs, sheets and slides can't be installed.

An app asks before it sends notifications or uses the menu bar. Say no to **Full access to this computer** unless you trust everyone who wrote it. With that on, it can run programs and change or delete your files.

```text
Make a small focus timer I can install as an app on my computer.
25 minutes of work, then 5 minutes of rest, with a big number and one start button.
Show it in the menu bar or system tray, and send a notification when time is up.
It must not need full access to my computer.
```

### Can I use things other people made?

Look in **Explore**, in the sidebar or at claude.ai/explore. Open one, choose **Make your own**, and tell Claude what to change. Your copy is private and starts without the original's saved data. Strangers make these, so check one before you type anything private into it.

## Sources

- Anthropic: Share artifacts: https://support.claude.com/en/articles/9547008-share-artifacts
- Anthropic: Share and unshare chats: https://support.claude.com/en/articles/10593882-share-and-unshare-chats
- Anthropic: Share a chat with specific people: https://support.claude.com/en/articles/16762496-share-a-chat-with-specific-people
- Anthropic: Public links for shared chats: https://support.claude.com/en/articles/16762437-public-links-for-shared-chats
- Anthropic: Install an artifact as an app: https://support.claude.com/en/articles/18516354-install-an-artifact-as-an-app
- Anthropic: Use Explore: https://support.claude.com/en/articles/18944521-use-explore-to-find-and-make-your-own-artifacts

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. Facts checked December 25, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/claude/share-chats-and-artifacts/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

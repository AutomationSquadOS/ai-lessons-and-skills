# Privacy, signing in and deleting

**Lesson page:** [automationsquad.ai/learn/claude/privacy-and-deleting/](https://automationsquad.ai/learn/claude/privacy-and-deleting/)  
**Course:** [Claude](../README.md), lesson 17

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to stop Claude training on your chats, lock your account, and delete a chat or everything.

**Have ready:** ten minutes and a web browser. Several of these settings aren't in the phone app. This covers personal accounts.

## Is Claude private?

More than a public website, less than a locked drawer. You choose whether your chats help train Claude. Chats its safety checks flag can be used for safety work either way. So keep passwords, card numbers and other people's health details out.

| You want to | Go to |
| --- | --- |
| Stop training on your chats | **Settings**, **Privacy**, turn off **Help improve our AI models** |
| Delete one chat | Point at it in the sidebar, **⋮**, **Delete** |
| Delete many | [claude.ai/recents](https://claude.ai/recents), **Select**, then **Delete** |
| Ask without keeping it | The ghost icon at the top right of a new chat |
| Get a copy of everything | **Settings**, **Privacy**, **Export data** |
| Log out everywhere | **Settings**, **Account**, **Log out of all devices** |

## Steps

1. **Check the training switch.** Open [claude.ai](https://claude.ai) in a browser and use the first row above.
2. **Look at where you're logged in.** **Settings**, **Account** lists each device with a rough location. Don't recognize one? Choose **⋮**, **Log out**.
3. **Turn on two-step verification.** It is on the same page. Claude texts you a code each time you sign in. Use a mobile number you plan to keep.
4. **Delete what shouldn't be there.** Look for chats with passwords, health details or client names. Deleting can't be undone.
5. **Use incognito for the private ones.** Click the ghost before you type. You can't turn a normal chat into an incognito one later, or back.

## Prompt: Ask Claude to find what you shouldn't keep

It needs chat search, which looks through your own old chats. Delete what it finds by hand.

```text
Search my past chats for things I should not leave lying around:
- passwords, sign-in codes or keys
- card, bank or ID numbers
- health details about me or anyone else
- names of clients next to private facts

For each one give me the chat's title and date and the kind of detail.
Don't repeat the detail itself.
If you find nothing, say so. Tell me which kinds of chats you could not search.
```

## How to tell it worked

- The training switch is off, if that's what you chose.
- Every device on the list is yours.
- Signing in on another browser asks for a texted code.

## If you get stuck

"Sign in again to change this setting"? Claude only lets you change two-step verification soon after signing in. Log out, sign in and go straight back.

## More, when you need it

### How long does Anthropic keep my chats?

| Kind | Kept |
| --- | --- |
| Normal chat | Until you delete it |
| Deleted chat | Gone from your history at once, and from the back-end systems within 30 days |
| Chats used for training | Up to five years, with your identity removed |
| Thumbs up or down | That whole chat, up to five years |
| Chats that break the usage rules | Up to two years, and safety scores up to seven |

### I turned training off. What about my old chats?

They won't be used for future training. Anthropic says it can't pull them out of a model that has already been trained. Be careful with the thumbs buttons too, because feedback sends the whole chat.

### How do I delete my Claude account?

It's permanent, and nobody can bring it back. Do it in this order.

- **Export first.** The link in the email works for 24 hours, and maybe only once
- **Save your files and artifacts by hand.** The export leaves out files you uploaded and lists artifacts only as links
- **Cancel a paid plan** and wait until the time you paid for runs out
- **Using Claude to sign in to other apps?** Add another way in to each of them
- **On the web:** **Settings**, **Account**, **Delete account**. On a phone it's under **Profile** or **Account**

### I lost the phone that gets the codes. What now?

This is the weak spot. Anthropic says its support team can't switch two-step verification off for you. Move to a new number while the old one still works: **Settings**, **Account**, **Change**. Landlines and numbers from calling apps aren't accepted.

### Can I change the email on my account?

Not at the moment. You would cancel the plan, export your data, delete the old account and start a new one. Old chats can't be imported into another personal account.

### What does an incognito chat hide?

It stays out of your history, out of memory and out of training. Close it and it's gone, so copy what you need first. Claude still sees your saved preferences in there. On a Team or Enterprise plan the company can still export it, and it is kept for at least 30 days.

### Does deleting a chat delete what Claude remembers?

No. Memories are separate. [Getting started](https://automationsquad.ai/learn/claude/getting-started/) shows where to read and delete them. Links you made public are separate as well, and [sharing chats and artifacts](https://automationsquad.ai/learn/claude/share-chats-and-artifacts/) covers those.

### What was the hidden check on my computer in December?

Anthropic ran a fraud prevention test in the computer app from December 15 to 27, 2026, on fewer than 10% of personal accounts. It collected details about the device. Anthropic says it read no chats or files, and that it is deleting the data. Update the app. The full answer is in [Getting started](https://automationsquad.ai/learn/claude/getting-started/).

### Did Anthropic share my chat titles with another company?

Yes, by mistake. Anthropic says it sent chat, project and artifact titles to Sift, a company it uses to find fake accounts. A title can repeat words from your prompt. It says full conversations weren't shared, that Sift doesn't train AI on the titles, and that they're being deleted.

It covers Claude on the web and the computer app on every plan, from June 2024 to December 2026. In some cases Sift also got a phone's location, if the Claude app was allowed to see it.

- **On a phone:** update the Claude app to version 1.260709 or later
- **On a computer:** refresh open Claude tabs and restart the Claude app
- **From now on, our advice:** rename a chat whose title gives away something private, and turn off location if Claude doesn't need it

### I think someone got into my account

- Choose **Log out of all devices**. This also signs out Claude Code and Claude in Chrome
- Change the password on your email, because Claude can send its sign-in link there
- Turn on two-step verification
- Check **Connectors** and remove any app you didn't add

## Sources

- Anthropic: delete or rename a conversation: https://support.claude.com/en/articles/8230524
- Anthropic: delete your account: https://support.claude.com/en/articles/9028421
- Anthropic: export your data: https://support.claude.com/en/articles/9450526
- Anthropic: how long data is stored: https://privacy.claude.com/en/articles/10023548-how-long-do-you-store-my-data
- Anthropic: is my data used for training: https://privacy.claude.com/en/articles/10023580-is-my-data-used-for-model-training
- Anthropic: two-step verification: https://support.claude.com/en/articles/18927075
- Anthropic: manage active sessions: https://support.claude.com/en/articles/13124001
- Anthropic: log out of all sessions: https://support.claude.com/en/articles/10310342
- Anthropic: changing your email: https://support.claude.com/en/articles/8452276
- Anthropic: removing a fraud prevention test: https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude
- Anthropic: incognito chats: https://support.claude.com/en/articles/12260368-use-incognito-chats
- Anthropic: chat titles and location data shared by mistake: https://support.claude.com/en/articles/19350237-chat-titles-and-location-data-erroneously-shared-with-our-fraud-prevention-provider

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. Facts checked December 25, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/claude/privacy-and-deleting/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

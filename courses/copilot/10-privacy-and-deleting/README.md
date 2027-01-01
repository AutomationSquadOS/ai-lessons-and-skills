# Copilot privacy and deleting your chats

**Lesson page:** [automationsquad.ai/learn/copilot/privacy-and-deleting/](https://automationsquad.ai/learn/copilot/privacy-and-deleting/)  
**Course:** [Microsoft Copilot](../README.md), lesson 10

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to see what Copilot keeps, delete it and switch off what you don't want.

**Have ready:** your Microsoft account, and five minutes on a computer.

## Is Copilot private?

It depends on the account. A work account has the strongest promises. On a free personal account, act as if someone could read your chats.

| Account | Used to train AI? |
| --- | --- |
| Work or school | No, according to Microsoft. Your company may still be able to see your use |
| Microsoft 365 Personal, Family, Premium or Pro | In the Office apps, no. Prompts, answers and file contents aren't used to train the models |
| Free, in the older Copilot app | Yes, unless you switched it off |
| Free, in the updated Copilot app | Not clear. We found no Microsoft help page that says |

## Steps

1. **Open the settings.** In the updated Copilot app, open **Settings**, then **Personalization**.
2. **Decide about memory.** Turn off **Saved memories** if you don't want it to remember you. Choose **Manage** to delete what it already saved.
3. **Turn off ads based on you.** The switch is **Allow ads personalization**, on the same page.
4. **Look for a training switch.** If you see **Training on conversation activity** or **Training on voice conversations** under **Privacy**, turn both off.
5. **Delete one chat.** In the list of chats, choose **More** beside it, then **Delete**.
6. **Delete the rest.** Sign in at [account.microsoft.com/privacy](https://account.microsoft.com/privacy) and open the Copilot section. You can export your history there first, then delete it all.

## Prompt: Clean a text before you paste it

Do the swaps yourself, before the text goes into any AI. This list tells you what to look for.

```text
Before I paste, I replace:
- Names of people and companies with Person A, Company B
- Emails, phone numbers and addresses with [contact]
- Account, card, tax and ID numbers with [number]
- Passwords and keys: delete them
- Health, pay and legal details: leave them out
- Exact amounts with rounded ones, if the exact figure doesn't matter
Then I ask: would I mind if a stranger read this?
```

## How to tell it worked

- The memory page shows only what you want kept.
- The deleted chat is gone after you reload.
- Your history page is empty, if you cleared it.

## If you get stuck

Your settings don't look like this? You may be on a work account, where your company decides, or in the older app.

## More, when you need it

### How long does Copilot keep my chats?

For the older home app, Microsoft says 18 months, unless you delete them sooner. We didn't find a number for the updated app.

### Do people read Copilot chats?

Some of them. Microsoft's page on the older app says some chats are reviewed by people to improve the product and keep it safe. You couldn't opt out of that.

### Where was the training switch in the older app?

| Where | Path |
| --- | --- |
| copilot.com | Profile icon, your name, **Privacy** |
| Windows and Mac | Profile icon, **Settings**, **Privacy** |
| Phone | Menu, profile icon, **Account**, **Privacy** |

### How do I delete my Copilot history at Microsoft?

This is for personal accounts. The privacy dashboard has two lists, so look at both.

- **Copilot apps** covers copilot.microsoft.com
- **Copilot in Microsoft 365 apps** covers Word, Excel and the others, plus chat in the updated app
- Export gives you a CSV file, which opens in Excel
- Delete can't be undone, so export first if you may want something

### Can my boss see what I ask Copilot?

On a work account, assume so. Microsoft says admins can search stored Copilot chats and set how long they're kept. Use your own account and your own device for private things.

### Can Copilot show my files to coworkers?

It uses the access rights you already have. That cuts both ways: if a folder is shared with too many people, Copilot makes it easier for them to find. Check who can open your sensitive folders.

## Sources

- Microsoft: privacy controls in the updated app: https://support.microsoft.com/privacy/microsoft-copilot/privacy-controls
- Microsoft: privacy questions, older app: https://support.microsoft.com/microsoft-copilot/privacy-faq-for-microsoft-copilot
- Microsoft: Copilot in the Office apps at home: https://support.microsoft.com/privacy/copilot-in-microsoft-365-apps-for-home-your-data-and-privacy
- Microsoft: export or delete your history: https://support.microsoft.com/privacy/manage-your-copilot-activity-history-in-the-privacy-dashboard
- Microsoft: Copilot privacy and security at work: https://learn.microsoft.com/en-us/copilot/plan/microsoft-365-copilot-privacy
- Microsoft: privacy controls, older app: https://support.microsoft.com/microsoft-copilot/microsoft-copilot-privacy-controls

This course was written with AI help, using Claude, which Anthropic makes. Claude models are also one of the choices inside Copilot, so keep that in mind where we compare. The facts come from Microsoft's help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run.

---

This course was written with AI help, using Claude, which Anthropic makes. Claude models are also one of the choices inside Copilot, so keep that in mind where we compare. The facts come from Microsoft's help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/copilot/privacy-and-deleting/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

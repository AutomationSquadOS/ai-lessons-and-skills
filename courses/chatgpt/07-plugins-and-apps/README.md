# ChatGPT plugins and connected apps

**Lesson page:** [automationsquad.ai/learn/chatgpt/plugins-and-apps/](https://automationsquad.ai/learn/chatgpt/plugins-and-apps/)  
**Course:** [ChatGPT](../README.md), lesson 7

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to connect an app safely, and rebuild a custom GPT that stopped working.

**Have ready:** one app you use, or the instructions and files from your old GPT.

## What changed

Custom GPTs stopped on December 11, 2026 on personal and Business plans. Apps now come inside **plugins**, packages you install once. For one person with instructions and files, a Project is the simplest new home.

| Compare | Project | Your own plugin | Single skill |
| --- | --- | --- | --- |
| Best for | One client or ongoing job | A repeat job that uses apps or several skills | One method, such as a report format |
| Plans | Every plan | OpenAI gives no full plan list for Plugin Creator | Business, Enterprise, Healthcare and Edu |
| Holds | Chats, files and instructions | Skills, apps or both | Instructions, examples and code |
| How it starts | You open the Project | By itself when it fits, or when you type @ | By itself when it fits |
| Sharing | By invitation, or a link | In a workspace, or as a ZIP copy | Inside your workspace |
| Main catch | People you invite see the chats | More to set up and test | Not listed for personal plans |

## Steps

1. **Open Plugins in the sidebar.** Search for the app or job you have in mind.
2. **Read what is inside.** Check who made it, its skills and its apps. **Desktop only** means it won't run on the web.
3. **Install and connect.** Sign in to the account that holds your information.
4. **Set it to Always ask.** Open **Settings**, **Plugins**, **Permissions**. Keep that for the first week.
5. **Try something small.** In a new chat, type **@** and the plugin's name, then paste the prompt below.

## Prompt: Test a new plugin

It only reads, so nothing changes. Add the plugin's name first.

```text
Find the file called [Price list 2027] and tell me when it was last changed, and by whom if you can see it.
Don't change, move, share or send anything.
If you can't find it, tell me which account you searched.
```

## How to tell it worked

- It found the right file in the right account.
- It asked before any action.
- You know how to disconnect it.

## If you get stuck

It can't find a file you know is there? It is often the wrong account. Check **Settings**, **Plugins**.

## More, when you need it

### How do I rebuild an old GPT?

Find your instructions in notes or emails. If they are gone, open your best old chats and write down the rules those answers followed. Put them in a new Project, add your files, and compare three old requests. The [rescue planner](https://automationsquad.ai/learn/chatgpt/plugins-and-apps/#tool) gives your steps in order.

### What moves and what is lost?

| Part of the old GPT | With official migration | If you rebuild by hand |
| --- | --- | --- |
| 1. Instructions | Moves. Becomes a skill | Paste them into a Project or a new plugin |
| 2. Knowledge files | Moves. Copied as reference files | Upload your originals again |
| 3. Connected apps | Moves. Each person still signs in | Install and connect again |
| 4. Custom actions | Lost | Find an app that does it, or have one built |
| 5. Chosen model | Lost | Pick a model in the chat |
| 6. People it was shared with | Starts private. A managed workspace can fill in the old list for you to save | Share again |
| 7. Public link | Not carried over | No like-for-like replacement |
| 8. Voice | Ended | Test the new version in Voice |
| 9. Old chats | Stay in your history | They can't be moved into a Project |
| 10. Conversation starters | Not stated | Save them as your test questions |
| 11. Built-in tools, such as web search | Not stated. OpenAI says to review the tools | Ask for the tool in your message |

### Which permission should I choose?

| Setting | Reads without asking? | Changes things without asking? | Our advice |
| --- | --- | --- | --- |
| Always ask | No | No | Use it for the first week |
| Allow read-only tools | Yes | No | Good for files and calendars |
| Allow low-risk tools | Yes, if low risk | Yes, if low risk | Only after you trust it |
| Allow all tools | Yes | Yes | Avoid it for email, money and customer records |

### What can a plugin hold?

| Inside the plugin | What it does | Example | Needs your login? |
| --- | --- | --- | --- |
| Skill | Instructions for one kind of job | A weekly report in your format | No |
| Connected app | Reads from or acts in another service | Find a file in Google Drive | Often |
| App template | A starting point an admin has to set up | A company system | Set by the admin |
| Extension | Extra screens, forms or file editing | A full-screen app in the sidebar | Depends |

### How do I make my own plugin?

You don't need code for a plugin made only of instructions. Install Plugin Creator, then paste this in a new chat.

```text
@plugin-creator Build a private plugin called [name].
The job: [one sentence, starting with a verb]
Use it when I ask for: [two or three phrases I really type]
Steps to follow: [paste your old GPT's instructions]
Files to use: [name each file and when to use it]
Apps to use: [app name, or none]
Always: [format, length, tone]
Never: [send, delete or change anything without asking me]
If a fact is missing: ask me. Don't guess.
Before you finish, show me the plan and three test requests.
```

### How do I remove one?

Open **Settings**, **Plugins**, select it, then **•••** and **Disconnect**. That stops future access. It doesn't delete what is already in your chats, so check the other service's settings too.

### Which plan do I need?

| What you want | Free and Go | Plus and Pro | Business |
| --- | --- | --- | --- |
| Browse the directory | Yes | Yes | Yes |
| Install a plugin | Depends on the plugin | Depends on the plugin | Depends on the plugin and your admin |
| Extra screens and forms (extensions) | No | Where supported | Where supported |
| Tasks started by an event, such as a new email | No | Yes | Yes, if your admin allows it |
| A single skill, outside a plugin | Not listed | Not listed | Yes |
| Share inside a workspace | No workspace | No workspace | Yes |

### When a plugin won't work

| What you see | What it means | Do this |
| --- | --- | --- |
| Not Found on an old GPT link | The GPT is retired and wasn't migrated | Ask the maker, or use the planner |
| Migrate to plugin is missing | The button is now for workspaces with a delay | In Enterprise, ask an admin. Otherwise rebuild |
| Disabled by admin | A workspace setting, or a plan or region limit | Ask your admin. On a personal account, check the plan and region |
| All permissions are required | You left a box unticked | Choose **Reconnect** and approve all, or connect fewer apps |
| Connected, but ChatGPT can't use it | It may not work with that chat or model | Start a new chat and ask for one file by name |
| It can read but not change things | The app or your admin may not allow that action | Check the plugin's description. Don't keep reconnecting |
| It can't find a file you know is there | Often the wrong account | Check which account is connected in **Settings**, **Plugins** |
| Your migrated plugin makes poor files | Scripts inside a plugin don't run in standard Chat | Ask for the file directly, without the script |

## Sources

- OpenAI: Custom GPT retirement and migration FAQ: https://help.openai.com/en/articles/20001519-custom-gpt-retirement-and-migration-faq
- OpenAI: GPTs in ChatGPT: https://help.openai.com/en/articles/8554407-gpts-in-chatgpt
- OpenAI: Plugins in ChatGPT: https://help.openai.com/en/articles/20001256-plugins-in-chatgpt
- OpenAI: Skills in ChatGPT: https://help.openai.com/en/articles/20001066-skills-in-chatgpt
- OpenAI: Connected apps in ChatGPT: https://help.openai.com/en/articles/11487775-connected-apps-in-chatgpt
- OpenAI: Connecting and managing app accounts: https://help.openai.com/en/articles/20001494-connecting-and-managing-app-accounts-in-chatgpt
- OpenAI: Managing app permissions: https://help.openai.com/en/articles/20001495-managing-app-permissions-in-chatgpt
- OpenAI: Troubleshooting plugins and apps: https://help.openai.com/en/articles/20001497-troubleshooting-plugins-and-apps-in-chatgpt
- OpenAI: Projects in ChatGPT: https://help.openai.com/en/articles/10169521-projects-in-chatgpt
- OpenAI: Scheduled tasks in ChatGPT: https://help.openai.com/en/articles/10291617-scheduled-tasks-in-chatgpt
- OpenAI Developer Community: a customer on losing GPTs they didn't make: https://community.openai.com/t/custom-gpt-retirement-what-migration-path-exists-for-paying-customers-who-relied-on-gpts-they-didn-t-create/1432913
- Prompty Lab: ChatGPT plugins, October 2026: https://promptylab.com/chatgpt-plugins/

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. Facts checked December 26, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/chatgpt/plugins-and-apps/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

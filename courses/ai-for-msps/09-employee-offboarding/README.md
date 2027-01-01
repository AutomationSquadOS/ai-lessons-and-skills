# Somebody leaves. Close every door

**Lesson page:** [automationsquad.ai/learn/ai-for-msps/employee-offboarding/](https://automationsquad.ai/learn/ai-for-msps/employee-offboarding/)  
**Course:** [AI for MSPs and IT support](../README.md), lesson 9

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to take a person off every system in the right order.

**Have ready:** a list of every app your people sign in to.

## "Block sign-in" can take a day

In Microsoft 365 it can take up to 24 hours to work. So Microsoft says: reset the password and sign them out of everything first. Then block. Order matters in the rest too. Delete the account before you move the files, and you'll be looking for the files.

- **Before:** HR says the day and the hour. List every login, shared ones too.
- **That hour:** new password, sign out everywhere, block, take away the second-step devices.
- **Same day:** change shared passwords they knew. Move files, calendar and mail to somebody.
- **This week:** laptop, badge, phone number, licenses you still pay for.
- **In 30 days:** look once more. Something's always left.

## Steps

1. **Get the hour from HR, in writing.** Not ten minutes early. That's how people find out.
2. **Open the [checklist](https://automationsquad.ai/learn-files/ai-for-msps/onboarding-offboarding.md).** New people on page one, leavers on page two.
3. **Send the request below.** With the job, not the name.
4. **Do it with two people.** One reads, one clicks.
5. **Keep the finished list.** It's your proof.

## Prompt: Fit the leaver list to this job

Give the job title. Leave out the name and the reason.

```text
Somebody is leaving. Help me find every door they could still open. I only give you the job.

Job: [title], for [years], at a [type of business]
Last day and hour: [fill in]
Apps our company uses: [list]
Shared logins this job would know: [Wi-Fi, social media, the bank viewer, the alarm]
Things they look after: [website, a shared calendar, a phone number, a yearly renewal]

1. List the doors in three groups: must close that hour, the same day, this week. Say why for the first group only
2. What might have their name or their phone on it that nobody thinks of? The website domain, an app store account, the code for the door, an automation that runs as them
3. What stops working if we switch them off? Who should own it first?
4. Three questions to ask them kindly before they go
5. A short note to the team. Only that they've left, and who to ask now. No reason

Rules: don't ask for the name or why they're leaving. Don't tell me exact menus. I'll use the maker's own steps. Mark what you're guessing.
```

## How to tell it worked

- Somebody tried the old login, and it failed.
- Every shared password they knew is new.
- The website's domain isn't in their name.

An example written by Automation Squad, not a real result:

```text
THAT HOUR
Mail and files, remote access, the admin login for the web shop.

NOBODY THINKS OF
The codes for the company's social accounts go to this person's own phone.
The monthly report runs under their login. It'll stop, and no one will notice until the 1st.

ASK THEM
"What would break if you went on a long vacation?"

TO THE TEAM
"Friday was our marketing lead's last day. Questions go to Jo now."
```

## If you get stuck

Don't know which apps they use? Look at the sign-in log, the browser's saved logins and the company card. The card never forgets.

## More, when you need it

### And when somebody starts?

Same list, other way around. Laptop and login ready the day before. Give them what the job needs, not a copy of a colleague's rights. Copies pile up.

### May we read their mailbox?

Ask HR or a lawyer first. Rules differ by state and country, and by what your staff handbook says. Forward new mail to a colleague with a clear automatic reply.

### How long do we keep the files?

Your rules and your lawyer decide. Move them before you delete the account or take the license away.

## Sources

- Microsoft Learn: block a former employee: https://learn.microsoft.com/en-us/microsoft-365/admin/add-users/remove-former-employee-step-1?view=o365-worldwide
- Bitwarden: IT leaver checklist: https://bitwarden.com/resources/it-offboarding-checklist/

This course was written with AI help, using Claude, which Anthropic makes. The facts come from CISA, NIST, Microsoft, Google, Nerdio, Kaseya and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, Fernhill IT is invented, and the prompts have not been run. It isn't legal or insurance advice.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from CISA, NIST, Microsoft, Google, Nerdio, Kaseya and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, Fernhill IT is invented, and the prompts have not been run. It isn't legal or insurance advice. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-msps/employee-offboarding/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

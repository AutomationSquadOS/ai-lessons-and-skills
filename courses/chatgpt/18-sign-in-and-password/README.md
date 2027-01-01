# Fix ChatGPT sign-in and change your password

**Lesson page:** [automationsquad.ai/learn/chatgpt/sign-in-and-password/](https://automationsquad.ai/learn/chatgpt/sign-in-and-password/)  
**Course:** [ChatGPT](../README.md), lesson 18

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to get back into ChatGPT, change your password and add a second check.

**Have ready:** the email address, phone number or Google, Microsoft or Apple account you first signed up with.

## Find your line

The fix depends on how you first signed up. If you used a Google, Microsoft or Apple button, there is no ChatGPT password, so a reset email never comes.

| What you want | Do this |
| --- | --- |
| Change a password you know | **Settings**, **Account**, then update your password |
| Reset one you forgot | Log out, choose **Log in**, type your email, then **Forgot password?** |
| You signed up with Google, Microsoft or Apple | Press that same button. Change that password on Google's, Microsoft's or Apple's site |
| Add a second check | **Settings**, **Security and login**, **Multi-factor authentication (MFA)** |
| You see an empty account | You're probably in a second account. Log out and try the other way of signing in |

## Steps

1. **Type the address yourself.** Go to chatgpt.com. Don't use a link from an email or an ad, because scammers copy sign-in pages.
2. **Open a private window.** It stops the browser from signing you in to the wrong account by itself.
3. **Choose Log in, then type your email or phone number.** Press **Continue**. If you get a password box, you have a password.
4. **Select Forgot password?.** Follow the email. Look in spam, and check that you typed the address you signed up with.
5. **Pick a long password you use nowhere else.** A password manager can make one and remember it. This password also opens your OpenAI API account.
6. **Turn on a second check.** An authenticator app or a passkey works. So does a text message.

## Prompt: A message to OpenAI Support

Use it only if the steps above didn't work. Never send a password or a code.

```text
I can't sign in to my ChatGPT account.
Email on the account: [your email]
How I first signed up: [email and password / Google / Microsoft / Apple / phone]
What I see: [the exact words on the screen]
What I tried: [password reset, private window, another device]
Plan: [Free / Go / Plus / Pro], billed through [OpenAI / Apple / Google Play]
Last time it worked: [date]
```

## How to tell it worked

- Your old chats are in the sidebar.
- **Settings** shows the plan you pay for.
- The next sign-in asks for your second check.

## If you get stuck

No reset email after ten minutes? You may have signed up with Google, Microsoft or Apple. Try each button with the same email address.

## More, when you need it

### I paid for Plus, but it says I'm on Free

You're likely in a different account. This happens a lot with Apple's **Hide My Email**, which gives OpenAI a private address in place of yours. Use **Continue with Apple** with the same Apple account. Then check your receipts to see [who bills you](https://automationsquad.ai/learn/chatgpt/cancel-subscription/).

### Can I switch from a Google login to a password?

OpenAI's help pages don't agree. One says you can add a password in **Settings**, **Account**. Another says an account made with a Google, Microsoft or Apple button can't switch to one. Look for the option in your own settings. The other way round works: with an email and password account, you can later use a social button that has the same email address.

### How do I change the email address?

Once a password is set, OpenAI says you can change the email on the same **Account** page.

### I lost the phone with my codes

At the code screen, choose another method, such as a passkey, a push message, a text or email. It only works if you set one up earlier, so turn on two methods today.

### MFA is on and I want to sign in another way

The second check belongs to the way you signed in when you set it up. Turn it off, sign in the new way, then turn it on again.

### I think someone else is in my account

- Change the password first, or the Google, Microsoft or Apple one if you use that button
- Turn on the second check
- Look through the chat list for chats you didn't write
- Look at connected apps and disconnect any you don't know
- If you use the OpenAI API, revoke your keys and make new ones

## Sources

- OpenAI: Change or reset your password: https://help.openai.com/en/articles/4936828-how-do-i-change-my-account-password
- OpenAI: Changing how you log in: https://help.openai.com/en/articles/4936824-can-i-change-how-i-log-into-my-account-authentication-method
- OpenAI: Multi-factor authentication: https://help.openai.com/en/articles/7967234-managing-multi-factor-authentication-mfa

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. Facts checked December 26, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/chatgpt/sign-in-and-password/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

# Get found and booked when people ask AI

**Lesson page:** [automationsquad.ai/learn/ai-for-hotels/get-booked/](https://automationsquad.ai/learn/ai-for-hotels/get-booked/)  
**Course:** [AI for hotels](../README.md), lesson 9

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to check what AI says about your hotel and fix what's wrong.

**Have ready:** your website, and your Google listing, open side by side.

## AI repeats what the web says about you

In August 2026 Google started letting people in the US book a hotel inside AI Mode. The first partners are big booking sites and chains. A small inn can't plug in directly. But people still ask "a quiet place near the lake with parking", and AI answers from your site, your Google listing and your reviews. If those disagree, you lose.

- **Same facts everywhere:** name, address, phone, times, pets, parking.
- **Plain text on your site,** not inside a picture or a PDF.
- **Your rates on Google.** Links to your own booking page can show there for free. Ask the company that runs your booking page if it sends them.
- **One true price.** Required fees are in it from the start.

## Steps

1. **Ask two AI apps about your hotel.** Parking, pets, late arrival. Write down what's wrong.
2. **Fix your [hotel facts](https://automationsquad.ai/learn-files/ai-for-hotels/hotel-facts.md) page first.** Then the site, Google and the booking sites.
3. **Send the request below.** It writes the answers your site is missing.
4. **Look at your price like a stranger.** Does the first number include the cleaning or resort fee?
5. **Ask the same questions again in a month.** Keep the list.

## Prompt: Check what the web says about my hotel

Use an app that can search the web.

```text
You're a traveler who has never heard of my hotel. Then you're my helper.

My hotel: [name], [town, state]
My site: [link]
The true facts:
[paste the hotel facts page]

PART 1. Search the web and answer these as if a friend had asked. Give the link for each answer, or say "couldn't find it":
- Is there parking, and what does it cost?
- Can I bring a dog?
- Can I arrive at 11 pm?
- What's close enough to walk to?
- What do people complain about?
- What's the total price for one night, with every required fee?

PART 2. Compare with my true facts. Make a table: what the web says, where, what's true, who has to fix it (me, Google, a booking site).

PART 3. Write the five answers missing from my site. Each one starts with a question a guest would type, then the answer in the first sentence, in under 50 words. Only my facts.

Don't promise me a place at the top of any search. Don't write reviews.
```

## How to tell it worked

- The same five facts match in four places.
- The price on your site is the price they pay, before tax.
- You have a list to check again next month.

An example written by Automation Squad, not a real result:

```text
WRONG ON THE WEB
A travel site says "no pets". True: dogs are fine, $20 a night. Fix: you, in that site's hotel login.

COULDN'T FIND
Late arrival. Your site doesn't say.

FOR YOUR SITE
"Can I check in late?"
Yes. The front door locks at 10 pm. Call 555-0142 and somebody will let you in, at any hour.

PRICE
Your page says $140. The last step says $155. The $15 "house fee" isn't a choice, so it belongs in the first number.
```

## If you get stuck

AI keeps saying something old? Find the page it came from. Fix that page. The chatbot catches up later.

## More, when you need it

### What does the US fee rule say?

Since May 12, 2025, hotels and short-term rentals have to show the total price, with every required fee in it, wherever they show a price. A cleaning fee people must pay counts. Taxes, shipping and things a guest can choose may be left out, but you have to say so before they pay. It covers any business, big or small.

### Can I use AI on my room photos?

Straightening and light are fine. Don't change the room. Airbnb may make you take down photos where AI hid damage or added something. Expedia bans AI pictures that mislead, and Google says not to add things that aren't real. A guest who finds no balcony leaves a review about it.

### Do I need special code for AI?

No. Google says its AI answers use the same signals as normal search. Clear text, a full listing and honest reviews do the work.

## Sources

- Google: booking travel in AI Mode, August 2026: https://blog.google/products-and-platforms/products/search/book-travel-ai-mode/
- Google: free booking links: https://support.google.com/hotelprices/answer/10533668?hl=en
- FTC: the rule on unfair or deceptive fees: https://www.ftc.gov/business-guidance/resources/rule-unfair-or-deceptive-fees-frequently-asked-questions
- Airbnb: ground rules for hosts: https://www.airbnb.com/help/article/2895
- OTALift: photo rules by booking site: https://otalift.com/labs/ai-enhanced-photos-ota-policies

This course was written with AI help, using Claude, which Anthropic makes. The facts come from CoStar, Google, Airbnb, the FTC, ADA.gov, the EPA, Mews, Alchemer and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, Larkstone Inn is invented, and the prompts have not been run. It isn't legal advice. Rules for hotels and short stays change from town to town, so check yours.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from CoStar, Google, Airbnb, the FTC, ADA.gov, the EPA, Mews, Alchemer and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, Larkstone Inn is invented, and the prompts have not been run. It isn't legal advice. Rules for hotels and short stays change from town to town, so check yours. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-hotels/get-booked/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

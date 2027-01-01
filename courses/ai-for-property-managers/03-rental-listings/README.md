# Rental ads that bring the right questions

**Lesson page:** [automationsquad.ai/learn/ai-for-property-managers/rental-listings/](https://automationsquad.ai/learn/ai-for-property-managers/rental-listings/)  
**Course:** [AI for property managers](../README.md), lesson 3

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to write an ad that answers the money questions first.

**Have ready:** rent, every fee, lease length, pet rule and the unit's facts.

## Put the full cost on top

Most messages about an ad ask what it left out: deposit, utilities, pets, parking, move-in date. Answer those in the first five lines and you'll show it to people who can really take it.

## Steps

1. **Walk the unit with a list.** Appliances, storage, light, noise, steps, parking.
2. **Send the request below.** Facts only.
3. **Check it for people words.** The checker is in [lesson 2](https://automationsquad.ai/learn/ai-for-property-managers/fair-housing-and-screening/#tool).
4. **Use real photos of this unit.** Not the model unit, and not AI ones.
5. **Take it down when it's rented.** It saves you a week of messages.

## Prompt: A rental ad that answers first

The unit, not the tenant. Leave out the exact address if you don't publish it.

```text
Write a rental ad. Under 250 words. Use only these facts.

Rent: [amount]. Deposit: [amount]. Other monthly fees: [list]. One-time fees: [list]
Utilities included: [list]. Not included: [list]
Lease: [length]. Move-in: [date]
Unit: [beds, baths, floor, steps, heating and cooling, laundry, parking, storage]
Pets: [rule and cost]
Best thing about it: [one true detail]
Worst thing about it: [one honest line]
How to apply and what it costs: [steps]

Order: total monthly cost, move-in date, unit, pets and parking, the honest line, how to see it.

Rules:
- Describe the unit, never the person who'd like it
- No "safe", "exclusive", "perfect for", "luxury" or "won't last"
- Say how to ask about an accommodation or accessible features: [contact]
- If a cost is missing, write [ASK]
```

## How to tell it worked

- Someone can work out their full monthly cost.
- The next ten messages ask when they can see it.
- The honest line matches what they'll find.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened. We left out the cat fee on purpose. It wrote [ASK].

```text
2-Bedroom, 1-Bath Apartment, $1,400 a month
- Rent: $1,350
- Parking: $35
- Trash: $15

Water is included. Gas, electric and internet are not. Security deposit: $1,350.

Available February 1, 2027. 12-month lease.

- Third floor, 34 steps, no elevator
- Gas heat and window AC
- Shared laundry in the basement
- No storage

Cats only. Monthly pet fee: [ASK].

The kitchen gets morning sun, but you can hear the bus on weekday mornings.

The application fee is $45 per adult. To request an accommodation or ask about accessible features, email leasing@example.com.
```

## If you get stuck

Nobody's writing? Check the rent against five similar ads yourself before you change the words.

## More, when you need it

### Answer "is it still available?"

Send the facts and let them choose a time.

```text
Write a reply to someone asking if a rental is still available. Use blanks.
Include: yes and the move-in date, total monthly cost, the pet rule, three showing times, how to apply and what it costs.
Under 90 words. Same reply for everyone. Don't ask about their job, family, age, health or where they're from.
```

### Do I have to list every fee?

Show them all. Colorado, Massachusetts, Virginia, Minnesota, California, Connecticut and Oregon have laws against hidden fees, and the details differ. The FTC made Greystar, the largest US landlord, show the total monthly price in its ads and pay $24 million. Check your own state's rule.

## Sources

- Arnold & Porter, February 2026: hidden fees in rental housing: https://www.arnoldporter.com/en/perspectives/advisories/2026/02/ftc-prioritizes-hidden-fees-in-housing-rental-markets-amidst-broader-state-scrutiny-of-junk-fees
- Federal rule on discriminatory housing ads, 24 CFR 100.75: https://www.ecfr.gov/current/title-24/subtitle-B/chapter-I/part-100/subpart-B/section-100.75

This course was written with AI help, using Claude, which Anthropic makes. The facts come from federal rules, the FTC, law firms, news reports and an industry survey, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't legal advice. Landlord rules differ by state and city.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from federal rules, the FTC, law firms, news reports and an industry survey, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't legal advice. Landlord rules differ by state and city. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-property-managers/rental-listings/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

# The run of show

**Lesson page:** [automationsquad.ai/learn/ai-for-events/run-of-show/](https://automationsquad.ai/learn/ai-for-events/run-of-show/)  
**Course:** [AI for events and venues](../README.md), lesson 8

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to run the day from one list that moves when things run late.

**Have ready:** the start time, the end time, and everything in between.

## A time, one thing, one name

An agenda is for guests. A run of show is for the people with headsets. Every line has an exact time, one thing that happens, and a person. Not "catering". A name. When two lines hand over to each other, write both names.

- **Start before the doors.** "Doors minus 30" is your real deadline.
- **Cue:** what makes it happen. "When the lights go down."
- **Plan B:** one line, for the three things most likely to fail.
- **Air:** ten minutes of nothing, twice.

## Steps

1. **Open the [run of show](https://automationsquad.ai/learn-files/ai-for-events/run-of-show.csv).** Type one start time and how long each thing takes. It fills in the rest.
2. **Work backward from the doors.** Sound check, food, signs, water for the speaker.
3. **Send the request below.** It looks for crashes, then makes a page for each person.
4. **Say it out loud with everybody.** Ten minutes, standing in the room.
5. **Give one person the watch.** Only they may change the times.

## Prompt: Find the crashes, then cut it up

Use jobs or initials, not full names.

```text
Here's my run of show. Help me break it on paper, before it breaks in the room.

Event: [type], [number] people, doors at [time], must end by [time]
[paste the sheet: start, minutes, what, who, cue, where]

PART 1. Look for:
- one person in two places
- two things that need the same door, microphone or screen
- a line with no name, or with a team instead of a person
- things that take longer than I think: getting people to sit down, lines at the bar, changing the stage
- anything after the doors that should happen before
Show the line, the problem and one fix.

PART 2. Ask me: what are the three things most likely to fail? For each, write one line: if this, then that, and who decides.

PART 3. Tell me what to cut if we're 15 minutes late at the halfway point. Show two choices.

PART 4. When I say OK, make a short page for each person with only their lines, the line just before, and who to call.

Don't change times in part 1. Show me first.
```

## How to tell it worked

- Every line has one person.
- You know what you'd cut when it runs late.
- Nobody is holding all the pages.

An example written by Automation Squad, not a real result:

```text
CRASHES
7:10: J. hands the speaker a microphone. 7:10: J. opens the side doors. Give the doors to R.

6:55 "everybody sits", 5 minutes. That's 180 people leaving a bar. Try 15.

IF THIS, THEN THAT
If the video won't play: the host tells the story instead. Decides: you.

15 MINUTES LATE?
A. Drop the second video.
B. Serve dessert during the speech.
```

## If you get stuck

Running late already? Don't make the speaker rush. Cut something whole. Nobody misses what they didn't know about.

## More, when you need it

### How much detail is too much?

Put detail where people hand over to each other: doors, food, stage changes, the end. One line is enough for "guests eat".

### Do I need a license to play music?

Often, yes, for a business event or anything open to the public. Songs are covered by several groups, like ASCAP, BMI and SESAC, so one license may not cover it all. Ask the venue first, because it may have them. A family wedding usually doesn't need one.

### It's online, or half online

Add a column for what people at home see. And one person who only watches the stream.

## Sources

- TickPick: run of show: https://www.tickpick.com/blog/organizer/event-run-of-show
- PCMA: music licenses for events: https://www.pcma.org/3-key-lessons-for-licensing-music-at-your-next-event/

This course was written with AI help, using Claude, which Anthropic makes. The facts come from The Knot, Cvent, Amadeus, PCMA, the ADA National Network, the NIAAA, Ohio's attorney general and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, Copperline Events is invented, and the prompts have not been run. It isn't legal, insurance or medical advice.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from The Knot, Cvent, Amadeus, PCMA, the ADA National Network, the NIAAA, Ohio's attorney general and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, Copperline Events is invented, and the prompts have not been run. It isn't legal, insurance or medical advice. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-events/run-of-show/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.

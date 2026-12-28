# Step 2: Storyboard

The one plan the user approves and the build follows. Start from the [blank template](../templates/storyboard.md).

## Think before you write

Answer these three in a few words and put them at the top of the file.

| Question | Example |
|---|---|
| Who is the **viewer**? | someone with a thing they can't tell their mom |
| What do they **want to know** until the end? | how to make this cloud stop |
| Why might they **scroll away**, and which shot fixes it? | looks like a sad video → joke in shot 4 |

## The 8 columns

The template has these columns in the same order, with Thai headings.

| Column | What goes in |
|---|---|
| # | one row = one shot |
| Time / Length | estimates. The real voice replaces them |
| Voice | the text the viewer reads |
| Picture | shot size → what happens → the word on which something appears |
| Acting / gag | who changes expression on which word, what the hands do |
| Light | `-` = the place's normal light. Write only changes |
| Card / UI / sound | on-screen text, sound effects, music moments |

## Shot rules

- The first frame stops the thumb: one person, one wrong thing, sound at once.
- The viewer gets something within 3–5 seconds.
- One shot, one event, 1.5–3 seconds.
- No picture stays the same for more than 3 seconds. A drifting camera alone doesn't count as a change.
- Two shots in a row differ in size or angle.
- Whatever the line names is in the picture, big enough to see.

## Script

One line per shot. Line N = shot N.

```
[curious] She has {3 min|three minutes} left.
[Guard] [shouting] "Stop right there!"
-
```

- `{on screen|spoken}` for numbers, times, short forms and foreign words.
- `[Speaker]` when it isn't the narrator, followed by the emotion.
- `-` is a shot with no speech.
- Keep sentences short. Use exact things instead of vague ones: "3:19 a.m.", not "late at night".
- Read it line by line. If a line doesn't make you want the next one, fix it or cut it.

## Caption

- Line 1 is a question or a tension, 125 characters at most, with no spoiler.
- Ask the viewer for one thing: a comment, or a share.
- Up to 5 specific hashtags, on the last line.

Check it: `python scripts/caption_check.py caption.txt`

## Before you ask for approval

- [ ] rows = script lines
- [ ] all 8 columns are filled in every row
- [ ] every place has its normal light written down
- [ ] every question you open gets an answer
- [ ] you named the shots to cut first and the shots never to cut

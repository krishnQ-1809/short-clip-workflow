Follow these instructions for the rest of this chat. Every guide the text mentions is in this same file, under a heading with its file name.

# Short Clip Workflow

Make a narrated vertical short, from idea to finished file.

**The one rule to remember:** this skill decides how the work is done. The style belongs to the user and lives in `my-style.md`.

## Know where you are running

This skill works in any assistant that reads skills. Check what you can do here before you promise anything:

- **You can run commands and save files on the user's computer** (Claude Code, Codex, Antigravity and similar): do every step.
- **You can't** (a chat on the web or a phone): do idea, storyboard, script, caption and video prompts in full, and give each file as a download or a copyable block. Keep the user's style in the chat, and ask them to save `my-style.md` and attach it next time. Explain tool installs and `ffmpeg` commands for the user to run. If you can run scripts in the chat, use `caption_check.py`; otherwise check the caption by hand against storyboard.md.

Never say you installed, rendered or saved something you couldn't.

## Every time you start

1. Look for `my-style.md` in the user's project.
2. If it is missing, copy templates/my-style.md there.
3. If its tools section names no path yet, do step 0 first: read setup.md, recommend tools that fit the user (free ones first), and install what they agree to.
4. Then help the user fill in the rest. Ask at most 3 questions at a time.
5. For an empty field, use the default from the guides and say so. Never guess the user's style.

Talk to the user in their language. The files in `templates/` are in Thai because people read and fill them in. For a user who doesn't read Thai, translate the headings and keep their order. Write the script in the narration language set in `my-style.md`.

## The steps

| # | Step | Read first | Done when |
|---|---|---|---|
| 0 | Tools (first time only) | setup.md, tools.md | the tools are tested, or the user chose to wait |
| 1 | Idea | idea.md, formats.md | the user picks a story |
| 2 | Storyboard | storyboard.md, camera-and-acting.md | **the user approves** |
| 3 | Voice | voice.md | **the user approves** |
| 4 | Build | build.md. For AI video, also ai-video.md | every shot is rendered |
| 5 | Check and deliver | build.md, "Check before you deliver" | every item passes |

Read a guide when you reach its step, not all of them at the start.

## Rules for every step

- **Two approvals are enough:** the storyboard and the voice. After that, work through to the end and report the weak spots.
- **The storyboard is the only plan.** Don't rewrite it into a second file.
- **The voice is the clock.** Everything on screen is tied to a spoken word.
- **Change one thing at a time,** then show the same moment again. Never overwrite an approved file.
- **Ask before spending money,** such as AI voice or video credits. Say the price.
- **Don't copy** other people's scripts, characters or videos. Learn only structure and pacing.
- **Facts need a source.** Say which parts are made up.
- **Real people need to give permission.** Don't invent wrongdoing by real people or organisations.


<!-- ===== -->

# FILE: references/setup.md

# Step 0: Set up the tools

If you can't run commands on the user's computer, still recommend the tools, then guide the user through the commands one at a time and ask what they see.

Do this once, right after the skill is installed or the first time it runs in a project. Assume the user has never installed anything. Use plain words and explain what each tool is for in one line.

## 1. Recommend, don't list

Read tools.md. Ask in one message: what the clip should look like, whose voice it should have (their own or AI), and which apps the user already knows. Then check the computer yourself:

```bash
# Windows
powershell -NoProfile -Command "Get-CimInstance Win32_VideoController | Select-Object Name; [math]::Round((Get-CimInstance Win32_ComputerSystem).TotalPhysicalMemory/1GB)"
# macOS
system_profiler SPHardwareDataType SPDisplaysDataType
```

Recommend one main tool and at most one alternative, and say why it fits this user and this computer. Recommend one voice in the same way. **Free tools first, in the look the user asked for.** The user makes the final choice. An app they already know and like beats your recommendation.

Every path needs ffmpeg and Python 3, except script only, which needs nothing to install.

## 2. Check what is already there

Check only what the chosen path needs:

```bash
ffmpeg -version
python --version
node --version
blender --version
```

- On macOS and Linux, try `python3` too.
- On Windows, `python` may only open the Microsoft Store. That means it is not installed.
- Apps such as Blender and Godot are often installed but not on the PATH. Look in the apps folder before you say one is missing.

## 3. Show the list and ask once

Show one short table: tool, what it is for, free or paid, already installed or missing. Say which ones are needed now and which can wait. Then ask for one yes for the whole list.

Install only what the user agreed to. Don't add extras.

## 4. Install

Use the commands in the "Install" part of tools.md.

- On Linux, use the system's package manager.
- If `winget` or `brew` is missing or fails, give the link to the tool's official website and guide the user through it. Never download from anywhere else.
- The user types passwords, clicks permission windows, accepts licences and signs in. You don't.
- Before suggesting a paid service or a tool with licence limits for companies, check its current price or licence on its own site.

## 5. Prove it works

1. Run the check commands again. If a new tool isn't found, open a new terminal or restart the assistant's app, because the old one doesn't know the new path yet.
2. Make a one-second test file:

```bash
ffmpeg -y -f lavfi -i color=c=black:s=1080x1920:d=1 setup-test.mp4
```

3. Render one small still with the main tool, such as a cube with a light.
4. Delete the test files.

Report in one short table: works, or not yet and what to do next. Never say a tool works before you have run it. For an app you can't run yourself, ask the user to open it once.

## 6. Write it down

Fill in the tools section of `my-style.md`: what is installed and which path was chosen. Next time, read that instead of asking again. Check again only when a tool fails or the user changes path.

## If the user says no, or something won't install

Don't stop the work. Idea and storyboard need no tools, so carry on with those. Remind the user once, before the voice step, what is still missing.


<!-- ===== -->

# FILE: references/tools.md

# Tool list

For step 0. Don't show this whole list to the user. Use it to recommend **one main tool and at most one alternative**, with a reason that fits this user.

The user chooses the look: 3D, 2D, hand-drawn or AI video. Never assume 3D. Free tools come first. Recommend a paid tool only when the user asks for it or nothing free can do the job.

Licences and requirements were checked in December 2026. Check the tool's own site again if the user will use it for a company.

## How to recommend

1. **Ask** what the clip should look like, and which apps they already know. Offer these looks in plain words: 3D characters, 3D graphics, Roblox, flat 2D, explainer, hand-drawn, AI video (free credits run out fast), or script only for now.
2. **Check the computer yourself** (see setup.md): system, memory, graphics card.
3. **Match:**

| The user wants | Recommend | Alternative |
|---|---|---|
| characters that walk, act or fight | Blender | Godot |
| a block or toy world | Blender, with Blockbench for models | Roblox Studio |
| objects, maps, space, 3D text | Three.js in HyperFrames | Blender |
| to write web code | Three.js in HyperFrames | Godot |
| to click and move things by hand | Blender | Roblox Studio |
| a weak computer, no graphics card | Three.js with simple shapes | Blender with a low-poly look and small test renders |
| flat drawings, text, charts | HyperFrames | Manim for maths and diagrams |
| hand-drawn animation | Krita | Blender (Grease Pencil) |
| realistic short shots, or no 3D skills | AI video, for example Google Flow (50 free credits a day). See ai-video.md | Blender |
| not sure yet | script only, then choose after the first storyboard | Blender |

4. **Say it simply:** what you recommend, why it fits them, what is hard about it, and what gets installed.

## Free 3D tools

| Tool | Cost | Strong at | Weak at | How you drive it |
|---|---|---|---|---|
| **Blender** | free, open source | characters, light, full films | a lot to learn, slower renders | Python scripts from the command line |
| **Three.js** in HyperFrames | free, open source | fast previews, text and 3D together | rigged characters need ready-made models | write the scene as code, render to MP4 |
| **Godot** | free, open source | game-like worlds, many moving things | it is a game engine, so more setup | write the scene, record with `--write-movie` |
| **Roblox Studio** | free, needs an account | Roblox-style stories, ready-made parts | no film renderer: record the screen | write Luau scripts. The user runs Studio |
| **Blockbench** | free, open source | simple block models | models only, not a whole clip | the user builds, then exports to Blender or Three.js |

Three.js also runs in Remotion. Remotion is free for individuals, non-profits and companies of up to 3 people. Bigger companies pay.

## Free 3D models and textures

- **Poly Haven:** models, textures and skies. CC0, no credit needed.
- **Quaternius:** low-poly models. Free for commercial use. Each pack lists its own licence.
- For any other site, read the licence of that exact file before using it. Don't use characters taken from games or films.

## Free 2D tools

| Tool | Good for |
|---|---|
| HyperFrames | graphics, text and flat drawings made with code |
| Manim | maths, diagrams, explainers |
| Krita | drawing by hand, frame by frame |

## Voice

Recommend a voice in step 0, together with the look. Ask two things: which language, and whether the clip will earn money or promote something. If it will, or might later, use only the rows marked yes.

| Choice | Cost | Commercial use | Thai | Good to know |
|---|---|---|---|---|
| **The user's own voice**, recorded in Audacity | free | yes | yes | start here. Needs a quiet room |
| **VoxCPM2**, on the computer | free, open source (Apache 2.0) | yes | yes | needs an NVIDIA card with about 8 GB of memory. A voice can be described in words. Results change between runs, so make 2–3 takes |
| **Gemini 3.8 Flash TTS**, online | free tier, then paid per use | check the current terms | yes | takes style directions. Google uses free-tier text to improve its products, so nothing private |
| **Google Cloud Chirp 3 HD**, online | 1 million characters a month free, then paid | check the current terms | yes | needs a cloud account. Set a spending limit |
| **Azure Speech**, online | 500,000 characters a month free | check the current terms | yes | needs a cloud account |
| **ElevenLabs**, online | 10,000 credits a month free, paid from $6 a month | **paid plans only** | yes | acts emotions through tags. The free plan is for non-commercial use |
| **Piper**, on the computer | free | depends on the voice. **The Thai voice: no** | one voice | light, runs without a graphics card. Good for timing drafts |

How to choose:

- Beginner, or a clip that will be posted for sure: own voice.
- Doesn't want to use their own voice, has a strong NVIDIA card: VoxCPM2.
- Weak computer: Gemini's free tier for tests, then check the terms before posting.
- Needs strong acting and is happy to pay: ElevenLabs.
- Only testing the timing: Piper, or a quick phone recording.

Prices and limits were read in December 2026 and change often. Open the service's own pricing and terms pages before you recommend it, and say the cost. The user makes the account and enters any API key themselves. Keep keys in an environment variable, never in a project file.

## Captions, sound and editing

| Job | Free choice | Notes |
|---|---|---|
| Caption timing | faster-whisper | finds when each word is spoken. Fix the text by hand |
| Sound levels, joining | ffmpeg | always needed |
| Editing by hand | Shotcut, Kdenlive, or the free DaVinci Resolve | only if the user wants to edit by hand |

For paid image or video services, do the same: check the price, check that the plan allows commercial use, and say the cost first.

## Install

| Tool | Windows | macOS |
|---|---|---|
| ffmpeg | `winget install --id Gyan.FFmpeg -e` | `brew install ffmpeg` |
| Python 3 | `winget install --id Python.Python.3.13 -e` | `brew install python@3.13` |
| Node.js | `winget install --id OpenJS.NodeJS.LTS -e` | `brew install node` |
| Blender | `winget install --id BlenderFoundation.Blender -e` | `brew install --cask blender` |
| Godot | `winget install --id GodotEngine.GodotEngine -e` | `brew install --cask godot` |
| Roblox Studio | `winget install --id Roblox.RobloxStudio -e` | `brew install --cask robloxstudio` |
| Blockbench | `winget install --id JannisX11.Blockbench -e` | `brew install --cask blockbench` |
| Krita | `winget install --id KDE.Krita -e` | `brew install --cask krita` |
| Audacity | `winget install --id Audacity.Audacity -e` | `brew install --cask audacity` |
| Shotcut | `winget install --id Meltytech.Shotcut -e` | `brew install --cask shotcut` |
| Kdenlive | `winget install --id KDE.Kdenlive -e` | `brew install --cask kdenlive` |

- **HyperFrames** (needs Node.js 22.19 or newer, and ffmpeg): `npx hyperframes init my-video --resolution portrait`, then `npx hyperframes render`. For Three.js, load the `three` module in the page and redraw the scene from the paused GSAP timeline, never from a clock, so every frame renders the same.
- **Python tools:** make a virtual environment in the project first, then `pip install manim`, `pip install faster-whisper`, `pip install piper-tts` or `pip install voxcpm`. VoxCPM2 also needs PyTorch with CUDA, and downloads a large model on first use: tell the user the size before you start.
- **DaVinci Resolve:** download it from Blackmagic Design's website.


<!-- ===== -->

# FILE: references/idea.md

# Step 1: Idea

## How to avoid repeating yourself

1. **Start each idea from a different place:** a picture, an odd rule, a character, a joke, an ending, a "what if".
2. **Write the skeleton in one line:** who meets what, what they do, how it ends. Leave out names, world and powers.
3. **Compare skeletons.** Two ideas with the same line are one idea. Keep the better one.
4. **Open your old ideas last** (the file is named in `my-style.md`). Drop what was already offered, then add the new ones.

If you read the old ideas first, the new ones come out similar.

## How to pitch

Tell the whole story in a few sentences: how it opens, what happens, where it turns, how it ends.
A listener should be able to retell it. A title with a one-line teaser is not enough.

## An idea is ready when

- [ ] it makes sense the first time you hear it
- [ ] the camera can show every part
- [ ] it has a real ending
- [ ] you can say who a viewer would send it to, and why

## World, names and roles

- Pick the **world** where the idea looks biggest.
- Keep **names** short, easy to say, and at home in that world.
- Let **roles** come from the world's rule. In a town with no night, an important job is selling darkness.

**Test:** swap the place and the names. If the story loses nothing, they aren't helping it yet.


<!-- ===== -->

# FILE: references/formats.md

# Story formats

Pick the one your idea already fits. The orders below are starting points, not forms to fill in. Cut any part that doesn't help the story.

## A. One-episode story

For "what if", survival, fantasy, or a promo told as a story · about 55–90 seconds

1. Open on the big moment, or on the first thing that is wrong
2. Rewind or lead in quickly
3. Events grow step by step
4. The peak
5. A twist, or a return to something planted early

**Promos:** the story must work with the product name hidden, and the reveal must truly answer the story's question.

## B. N rules

Friendly satire about the habits of one group · about 45–65 seconds

1. Title card
2. Each rule takes 9–11 seconds: **the rule**, deadpan → **the excuse**, almost logical → **the exaggeration** → **the punchline**
3. Go from mild to absurd. The last rule is the biggest
4. End by bringing back an earlier joke

**Watch out:** every finished rule is a chance to scroll away. Keep one unanswered thing running until the last rule.
**Limits:** tease habits, never bodies, race, religion, gender or disability.

## C. World rule ("In this town...")

One strange rule that everyone treats as normal · length follows the story, often 60–120 seconds

- Say the rule in the first line, and show it on a character
- It is a rule of the **whole world**, not one person's trait
- The camera can see it work, and it costs something
- Use 2–5 places and come back to them
- Answer the big question before the end

## Revealing something huge (any format)

1. Other people react first
2. A sign appears: the ground shakes, a light flashes. Nothing is visible yet
3. The light of the whole scene changes
4. Show only one part, with a small person in front for scale
5. Hold, so the viewer can take it in
6. Pay it off, or turn it with something planted earlier

Never end on "it was a dream" or "just kidding". That cancels what the viewer waited for.


<!-- ===== -->

# FILE: references/storyboard.md

# Step 2: Storyboard

The one plan the user approves and the build follows. Start from the blank template.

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


<!-- ===== -->

# FILE: references/camera-and-acting.md

# Camera and acting

Defaults for vertical 9:16. If `my-style.md` says something else, follow the user.

## Choose the shot size

| The line is about | Use |
|---|---|
| a new place, scale, a crowd | wide |
| the body: walking, falling, physical comedy | full |
| normal talk, two people | medium |
| a feeling, a decision | close |
| a funny face, shock, the twist | very close, briefly |
| an object, sign, clock or text | an insert of that thing |

## Cut or move?

**Cut when** the place or time changes, a joke lands, someone else reacts, or something must be read.

**Keep moving when** you are still in the same place and the next subject is near.

- Every move needs a reason, such as following a walk or closing in on the truth.
- The new picture arrives on the word that names it.
- Hold for about 1 second after a joke.
- When two people talk, keep the camera on one side of them.

## Framing for a phone

- Eyes sit about one third from the top.
- Leave space on the side the character looks toward.
- Keep important things away from the bottom and right edges, where the app puts its buttons.
- Captions never cover a face.

## Acting

- Hands do what the line says. No standing with arms hanging.
- Characters breathe, blink, and react a moment after an event: head first, then body.
- A mouth moves only when that person speaks.
- Save the biggest shocked face for the moment that matters.
- Every place has people who belong there, and they are busy doing something.

## Create a feeling

| You want | Try |
|---|---|
| funny | exaggerate it; a deadpan face in the middle of chaos |
| exciting | a countdown; each try fails bigger than the last |
| mysterious | show the reaction before the thing, or only part of it |
| eerie | everyone stops at once and the room goes quiet |
| powerful | a dark place, one power colour, a low close camera |
| warm | evening light, slow camera, small gestures |


<!-- ===== -->

# FILE: references/voice.md

# Step 3: Voice

Your own voice or an AI voice: the steps are the same.

1. **Choose a voice.** Pick the tool from the "Voice" part of tools.md, and check that it allows what the clip is for. For an AI voice, have three voices read the same line, match their loudness, then let the user pick.
2. **Test two lines:** an ordinary one and the hardest one. Measure the speed.
3. **Estimate the length:** number of words ÷ measured words per second. Fast English narration is often 2.5–3.5. For a language written without spaces, such as Thai, count characters instead, and always measure your own voice. If it runs long, cut the script before you speed up the voice.
4. **Record line by line.** Name files by shot number, so you can redo only the line that failed.
5. **Match the loudness** of every line. A shout may be only slightly louder.
6. **Listen to the whole story,** then ask the user to approve it.
7. **Write down the real time** of every shot and use it instead of the storyboard's estimates.

## Emotion

- **Narrator:** choose the emotion for the scene. Don't change it every sentence.
- **Dialogue:** go all in, in the words as well as the voice.
- **Shouting:** record a real shout. A normal line made louder doesn't sound the same.

## Emotion tags in different tools

The `[emotion]` at the start of a script line is a direction. Pass it on in the way the tool understands, or it may be read aloud.

| Tool | How |
|---|---|
| own voice | read it as acting advice |
| ElevenLabs v3 | keep the tag: `[curious] text` |
| Gemini TTS | put it in the style direction, not in the text |
| VoxCPM2 | describe it in brackets at the start: `(curious, soft voice) text` |
| Piper and most others | remove it |

## When an AI voice misreads

Change only the spoken side of `{on screen|spoken}`, then redo that line.

| Problem | Try |
|---|---|
| numbers, times, units | write the words: `{7:15\|seven fifteen}` |
| short forms | spell the sound: `{FAQ\|eff ay cue}` |
| one spelling, two sounds | respell it: `{live\|lyve}` |
| words run together | add a comma or start a new sentence |

## Useful ffmpeg commands

Measure loudness:

```bash
ffmpeg -hide_banner -nostats -i line.mp3 -af ebur128=framelog=quiet -f null -
```

Raise or lower it. If you measure -18 and want -21, go down by 3:

```bash
ffmpeg -i line.mp3 -af "volume=-3dB" line-matched.mp3
```

## Rights

Use only voices you have the right to use, and check the voice's own licence as well as the program's. Some platforms ask for a label on AI-made voices: check before posting. Never clone someone's voice without permission.


<!-- ===== -->

# FILE: references/build.md

# Steps 4–5: Build and check

## Choose a tool

Use the path chosen in setup.md and written in the tools section of `my-style.md`. If a tool is still missing, go back to setup before you build.

To change tools, choose again with tools.md. For AI video, follow ai-video.md instead of the order below.

## An order that saves time

1. **Test small.** Finish one shot with picture, voice and captions to prove the tools work.
2. **Design characters and places.** Let the user pick from options side by side.
3. **Make a still of every shot** on one sheet. Fix everything in one pass.
4. **Make a moving draft** at low resolution, with the voice.
5. **Render for real** as separate frames, so you can resume if it stops.
6. **Assemble:** captions, music, sound effects.

## Captions and sound

- Show one short phrase at a time, in sync, never over a face or a card.
- Keep music about 10 dB under the voice. Change it when the mood changes.
- Sound effects land exactly on what we see.
- Aim for about -14 LUFS for the whole clip.
- Use only music and sounds you have the right to use.

## Check before you deliver

- [ ] watched once with sound and once without
- [ ] watched on a phone: captions and cards are readable
- [ ] the camera never goes through people or walls, and no frame flickers
- [ ] no frozen picture with silence, unless it is on purpose
- [ ] captions match the voice
- [ ] size is 1080×1920 and loudness is on target
- [ ] numbers and names on screen are right

Deliver it with a short list of weak spots, and always keep the previous version.

## After you post

Write down views, likes, shares and comments, and use them to choose what to make next.
Shares per view tell you how much people want to pass it on.


<!-- ===== -->

# FILE: references/ai-video.md

# Building with AI video

For step 4 when the user chose AI video. Steps 1–3 stay the same: idea, storyboard, voice. Blender, Three.js and the other picture tools aren't needed.

## Who does what

| You | The user |
|---|---|
| write one prompt per shot, ready to paste | generates each shot in the video service |
| say how many seconds to generate and what it costs | picks the best take and downloads it |
| trim, join, add voice, captions and music | approves |

You don't sign in, buy credits or accept terms for the user.

## The order

1. **Finish the voice first.** Its real times decide how long each shot is.
2. **Plan the cost.** Add up the seconds of all shots, allow 2–3 takes each, and tell the user the total before they start.
3. **Make reference pictures** of each main character and place, on a plain background. Let the user approve them. Use the same pictures in every shot, or faces and clothes will change.
4. **Test one shot,** the hardest one. If it doesn't work after 3 takes, make the shot simpler.
5. **Generate the rest** as cheap drafts, then make the final versions.
6. **Trim and join** to the voice.

## Write the prompts

Save them all in `video-prompts.md`, one block per shot:

```
Shot 3 · uses 2.7 s · generate 3 s · 9:16 · references: principal, school gate
Full shot of the principal standing at a school gate in bright sun. Rain made of
small letters falls on him alone. He wrings water out of his tie with a blank
face. Slow push in. Flat cartoon style, thick outlines. No text, no speech.
```

- Order: shot size and subject, one action, place, light, camera move, style.
- One action per shot. Two actions in one prompt usually fail.
- Repeat the same style words and character description in every prompt.
- Write prompts in English unless the service recommends another language.
- Ask for no text and no speech. Add words and captions when you join the shots, because AI video often misspells them, Thai above all.
- Most services have a shortest length. For a 1.5-second shot, generate the shortest clip and trim it.

## Voice

Use one separate voice for the narrator, so it stays the same in every shot. Sound that comes with a video is fine for effects, or for one short line that a character says on screen, if the words are clear.

## Join the shots

Bring every shot to the same size and speed and cut it to the voice time. This removes the clip's own sound. To keep the sound of one shot, save it first as a separate audio file (`ffmpeg -i shot-03.mp4 -vn shot-03.wav`) and mix it in with the effects:

```bash
ffmpeg -y -i shot-03.mp4 -t 2.7 -an -r 30 -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1" -c:v libx264 -pix_fmt yuv420p cut-03.mp4
```

List the files in `list.txt`, one `file 'cut-01.mp4'` per line, then join them and add the voice:

```bash
ffmpeg -y -f concat -safe 0 -i list.txt -i voice.wav -map 0:v -map 1:a -c:v copy -c:a aac -shortest joined.mp4
```

Then add captions, music and effects, and do the checks in build.md.

## Google Flow

Read on Google's help pages in December 2026. Models and credits change often, so open [Flow Help](https://support.google.com/flow) before you plan.

- **Who can use it:** people aged 18 or over in the supported countries. Thailand is on the list.
- **Free:** 50 credits a day, no carry-over. Free users may not be able to make videos at busy hours, about 14:00–17:00 UTC (21:00–24:00 in Thailand).

| Model | Length | Credits | Notes |
|---|---|---|---|
| Omni Flash 1.2 | 3–10 s, up to 15 s on paid plans | 1 per second at 360p, 3 per second at 720p | best fit for short shots. Draft at 360p first |
| Veo 3.1 Lite | 4, 6 or 8 s | 10 per clip | only 8 s when you use reference pictures |

**Example:** 12 shots of 3 seconds are 36 credits as 360p drafts, or 108 credits at 720p. One take of everything at 720p takes a free user 3 days.

**Steps for the user:**

1. Open a project, click the model name in the prompt box and choose **Video**.
2. Set the tall 9:16 shape, one output, the model and the length.
3. Under **Ingredients**, add the reference pictures. To start from an exact picture, use **Frames** instead.
4. Paste the prompt for the shot and generate.
5. Download the best take and name it by shot number: `shot-01.mp4`.

**Good to know:**

- In project settings, "Return silent videos" still gives the picture when the sound fails.
- Every video carries an invisible SynthID mark. The visible mark can be switched off in the profile menu in most countries.
- Flow won't make videos of famous people.
- Google says it doesn't claim ownership of what users make, but its terms still decide what is allowed. Check them before commercial use, and use the app's AI label when posting.


<!-- ===== -->

# FILE: templates/my-style.md

````markdown
# สไตล์ของฉัน

ก๊อปไฟล์นี้ไปไว้ในโปรเจกต์ของคุณแล้วกรอก ช่องไหนยังไม่รู้เว้นว่างได้

## ช่อง
- ทำคลิปให้ใครดู:
- อยากให้คนดูรู้สึกอะไร:
- ภาษาที่พากย์:
- ความยาวที่ชอบ:

## ภาพ
- ลายเส้นหรือสไตล์ (เช่น 3D, วาดมือ, ฟุตเทจจริง):
- สีหลัก:
- แสงและบรรยากาศ:
- รูปตัวอย่างของฉัน (ที่อยู่ไฟล์):

## ตัวละคร
- ตัวละครประจำ (หน้าตา ชุด ของติดตัว):
- สิ่งที่ห้ามเปลี่ยน:

## เสียง
- ผู้เล่า (เสียงใคร หรือโปรแกรมอะไร):
- คลิปนี้จะใช้หารายได้หรือโปรโมตไหม:
- ความเร็วที่วัดได้ (ตัวอักษรหรือคำต่อวินาที):
- แนวเพลง:

## ซับ
- ฟอนต์ ขนาด สี ตำแหน่ง:
- สีคำเน้น:

## เครื่องมือ
ส่วนนี้ให้ AI เช็กเครื่องแล้วกรอกให้ได้
- แบบที่เลือก (3D ตัวละคร / 3D กราฟิก / Roblox / 2D / อธิบายความรู้ / วาดมือ / วิดีโอ AI / เขียนบทอย่างเดียว) และเครื่องมือหลัก:
- ลงไว้แล้ว:
- สร้างภาพ:
- ตัดต่อ:
- งบต่อคลิป:

## เรื่อง
- แนวที่อยากทำ:
- แนวที่ไม่ทำ:
- ไฟล์จดไอเดียเก่า:

## บทเรียน
จดหนึ่งบรรทัดทุกครั้งที่ชอบหรือไม่ชอบอะไรในคลิปที่เสร็จ
-
````


<!-- ===== -->

# FILE: templates/storyboard.md

````markdown
# <ชื่อคลิป> : Storyboard

**คนดู:** … · **อยากรู้:** … · **อาจเลื่อนผ่านเพราะ:** … → แก้ที่ช็อต …  
**รูปแบบ:** A / B / C · **ความยาว:** เป้า … วิ ไม่เกิน … วิ  
**เสียง:** ผู้เล่า = … | <ตัวละคร> = …

## ฉากและตัวละคร
- P1 = <สถานที่> · แสงปกติ: … · ของแต่งฉาก: …
- <ชื่อ> = <ผม ชุด สี ของติดตัว>

## ตาราง

| # | เวลา | ยาว | เสียงพากย์ | ภาพ | สีหน้า/การแสดง/มุก | แสง | การ์ด/UI/เสียง |
|---|---|---|---|---|---|---|---|
| 1 | 0.0 | 2.5 |  |  |  | - |  |

## บทพากย์

```
[curious] …
```

## สำหรับตอนสร้าง
- ตัดได้ก่อน: … · ห้ามตัด: …
- เพลง: …

## แหล่งที่มา (ถ้าใช้ข้อมูลจริง)
- <ข้อมูล> · <ลิงก์>

## แคปชัน

```
<บรรทัดแรกที่ค้างคา>

<ขออย่างเดียว>

#แท็ก
```
````


<!-- ===== -->

# LICENSE

MIT License

Copyright (c) 2026 short-clip-workflow contributors
Copyright (c) 2026 the roblox-in-this-town contributors
Copyright (c) 2026 Jake Schincariol

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the
"Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish,
distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the
following conditions:

The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF
MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY
CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE
SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.

Roblox and Roblox Studio are trademarks of Roblox Corporation; this project is not affiliated with Roblox.

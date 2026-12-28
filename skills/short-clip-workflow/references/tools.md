# Tool list

For step 0. Don't show this whole list to the user. Use it to recommend **one main tool and at most one alternative**, with a reason that fits this user.

The user chooses the look: 3D, 2D, hand-drawn or AI video. Never assume 3D. Free tools come first. Recommend a paid tool only when the user asks for it or nothing free can do the job.

Licences and requirements were checked in December 2026. Check the tool's own site again if the user will use it for a company.

## How to recommend

1. **Ask** what the clip should look like, and which apps they already know. Offer these looks in plain words: 3D characters, 3D graphics, Roblox, flat 2D, explainer, hand-drawn, AI video (free credits run out fast), or script only for now.
2. **Check the computer yourself** (see [setup.md](setup.md)): system, memory, graphics card.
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
| realistic short shots, or no 3D skills | AI video, for example Google Flow (50 free credits a day). See [ai-video.md](ai-video.md) | Blender |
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

# Step 0: Set up the tools

Do this once, right after the skill is installed or the first time it runs in a project. Assume the user has never installed anything. Use plain words and explain what each tool is for in one line.

## 1. Ask how they want to make the pictures

One question. If they don't know, recommend the first row.

| Path | Tools | Good for | What you can do for them |
|---|---|---|---|
| **Easy** (recommended for beginners) | CapCut, ffmpeg, Python | photos, drawings or phone footage | script, voice files, caption file, shot list. The user edits in CapCut |
| **3D** | Blender, ffmpeg, Python | block or cartoon worlds | build and render scenes with Python scripts |
| **Drawn with code** | Node.js, ffmpeg, Python, then HyperFrames or Remotion | graphics, text, flat drawings | build and render everything |
| **AI video** | a paid service the user chooses, ffmpeg, Python | realistic insert shots | write the prompts. Ask before each paid run |
| **Script only** | nothing | trying the workflow first | idea, script, storyboard, caption |

If the user already has an app they like, build the list around it.

## 2. Check what is already there

Check only the tools on the chosen path:

```bash
ffmpeg -version
python --version
node --version
blender --version
```

- On macOS and Linux, try `python3` too.
- On Windows, `python` may only open the Microsoft Store. That means it is not installed.
- Blender and CapCut are often installed but not on the PATH. Look in the apps folder before you say they are missing.

## 3. Show the list and ask once

Show one short table: tool, what it is for, free or paid, already installed or missing. Say which ones are needed now and which can wait. Then ask for one yes for the whole list.

Install only what the user agreed to. Don't add extras.

## 4. Install

| Tool | Windows | macOS |
|---|---|---|
| ffmpeg | `winget install --id Gyan.FFmpeg -e` | `brew install ffmpeg` |
| Python 3 | `winget install --id Python.Python.3.13 -e` | `brew install python@3.13` |
| Node.js | `winget install --id OpenJS.NodeJS.LTS -e` | `brew install node` |
| Blender | `winget install --id BlenderFoundation.Blender -e` | `brew install --cask blender` |
| CapCut | `winget install --id ByteDance.CapCut -e` | `brew install --cask capcut` |

- On Linux, use the system's package manager.
- If `winget` or `brew` is missing or fails, give the link to the tool's official website and guide the user through it. Never download from anywhere else.
- The user types passwords, clicks permission windows, accepts licences and signs in. You don't.
- Before suggesting a paid service or a tool with licence limits for companies, check its current price or licence on its own site.

## 5. Prove it works

1. Run the check commands again. If a new tool isn't found, open a new terminal or restart Claude Code, because the old one doesn't know the new path yet.
2. Make a one-second test file:

```bash
ffmpeg -y -f lavfi -i color=c=black:s=1080x1920:d=1 setup-test.mp4
```

3. For Blender or a code tool, render one small still.
4. Delete the test files.

Report in one short table: works, or not yet and what to do next. Never say a tool works before you have run it. For an app you can't run yourself, such as CapCut, ask the user to open it once.

## 6. Write it down

Fill in the tools section of `my-style.md`: what is installed and which path was chosen. Next time, read that instead of asking again. Check again only when a tool fails or the user changes path.

## If the user says no, or something won't install

Don't stop the work. Idea and storyboard need no tools, so carry on with those. Remind the user once, before the voice step, what is still missing.

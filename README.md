# Short Clip Workflow

Workflow ทำคลิปสั้นแนวตั้งแบบเล่าเรื่องด้วย AI ตั้งแต่คิดไอเดียจนได้ไฟล์จบ
ใช้กับสไตล์ภาพและเครื่องมือตัดต่อแบบไหนก็ได้

> **English:** An agent skill for planning and making narrated vertical shorts. Works in Claude Code, Codex, Antigravity, Claude, ChatGPT and Gemini. The skill files are in English; this page, the lessons, the example and the templates are in Thai. Bring your own style and tools.

## ภาพรวม

```mermaid
flowchart LR
  A[1 ไอเดีย] --> B[2 Storyboard]
  B -->|อนุมัติ| C[3 เสียง]
  C -->|อนุมัติ| D[4 สร้างภาพ]
  D --> E[5 ตรวจและส่ง]
```

คุณตัดสินใจแค่ตอนเลือกเรื่อง อนุมัติ Storyboard และอนุมัติเสียง ที่เหลือ AI ทำต่อจนจบ

## เริ่มใช้

**1. ติดตั้งสกิล**

เลือกตามโปรแกรมที่ใช้

| โปรแกรม | ทำได้ถึงไหน | ติดตั้ง |
|---|---|---|
| **Claude Code, Codex, Antigravity** | ครบทุกขั้น รวมถึงลงเครื่องมือและเรนเดอร์ | [ส่งข้อความเดียว](#claude-code-codex-antigravity) |
| **Claude, Gemini, ChatGPT** (แชต) | ไอเดีย Storyboard บท แคปชัน และ prompt วิดีโอ | [อัปโหลดไฟล์](#claude-gemini-chatgpt) |

### Claude Code, Codex, Antigravity

เปิดโปรแกรมในโฟลเดอร์เปล่าสำหรับทำคลิป แล้วส่งข้อความนี้

```text
ติดตั้งสกิลจาก https://github.com/krishnQ-1809/short-clip-workflow
แล้วแนะนำเครื่องมือที่ต้องลงก่อนเริ่ม
```

<details>
<summary>หรือติดตั้งเอง</summary>

ดาวน์โหลด repo นี้ (ปุ่ม **Code → Download ZIP**) แล้วก๊อปโฟลเดอร์ `skills/short-clip-workflow` ไปไว้ที่

| โปรแกรม | Windows | macOS, Linux |
|---|---|---|
| Claude Code | `C:\Users\<ชื่อผู้ใช้>\.claude\skills\` | `~/.claude/skills/` |
| Codex, Antigravity | `C:\Users\<ชื่อผู้ใช้>\.agents\skills\` | `~/.agents/skills/` |

ถ้า Antigravity ไม่เจอ ให้ใช้ `.gemini/config/skills/` ในโฟลเดอร์ผู้ใช้แทน
ถ้าสกิลไม่ขึ้น ให้ปิดแล้วเปิดโปรแกรมใหม่

</details>

### Claude, Gemini, ChatGPT

| แอป | ไฟล์ | วิธีใส่ |
|---|---|---|
| **Claude** | [short-clip-workflow.zip](downloads/short-clip-workflow.zip) | เปิด Code execution ใน Settings → Capabilities แล้วไปที่ Plugins → Add → Upload plugin (บางบัญชีอยู่ที่ Customize → Skills) |
| **Gemini** | [short-clip-workflow-gemini.zip](downloads/short-clip-workflow-gemini.zip) | หน้า Skills → Create → Upload |
| **ChatGPT** | [short-clip-workflow.zip](downloads/short-clip-workflow.zip) | Plugins → แท็บ Skills → Add → Upload from your computer |
| **ไม่มีเมนู Skills** | [short-clip-workflow-chat.md](downloads/short-clip-workflow-chat.md) | แนบไฟล์ในแชตใหม่ แล้วพิมพ์ "ทำตามไฟล์นี้" |

กดชื่อไฟล์ แล้วกดปุ่มดาวน์โหลดมุมขวาบน
ChatGPT ระบุว่าเมนูนี้มีในแพ็กเกจ Business, Enterprise, Healthcare และ Edu บัญชีส่วนตัวอาจไม่มี ให้ใช้ไฟล์แถวสุดท้าย

**2. เตรียมเครื่องมือ**

ไม่ต้องเลือกเอง AI จะถามว่าอยากได้คลิปแบบไหน ดูสเปกเครื่อง แล้วแนะนำตัวที่เหมาะพร้อมเหตุผล และลงให้หลังจากคุณตกลงเท่านั้น

| แนวคลิป | เหมาะกับ | เครื่องมือ | ราคา |
|---|---|---|---|
| **3D ตัวละคร** | เดิน แสดง ต่อสู้ โลกบล็อกหรือการ์ตูน | Blender, Godot | ฟรี |
| **3D กราฟิก** | ของหมุน แผนที่ อวกาศ ตัวหนังสือ 3D | Three.js กับ HyperFrames | ฟรี |
| **แนว Roblox** | เรื่องในโลก Roblox | Roblox Studio | ฟรี |
| **2D วาดด้วยโค้ด** | ภาพแบน กราฟิก ตัวหนังสือ | HyperFrames | ฟรี |
| **อธิบายความรู้** | คณิต แผนภาพ กราฟ | Manim | ฟรี |
| **วาดมือ** | การ์ตูนวาดทีละเฟรม | Krita | ฟรี |
| **วิดีโอ AI** | ช็อตสั้นแบบสมจริง | Google Flow หรือบริการอื่น | ฟรีจำกัดต่อวัน |
| **เขียนบทอย่างเดียว** | ยังไม่แน่ใจ อยากลองก่อน | ไม่ต้องลงอะไร | - |

<details>
<summary>ใช้กับ Google Flow ยังไง</summary>

1. ทำไอเดีย Storyboard และเสียงกับ AI ตามปกติ
2. AI เขียน prompt ให้ทีละช็อต พร้อมบอกความยาวและเครดิตที่ต้องใช้
3. คุณเอา prompt ไปวางใน Flow เลือกแนวตั้ง 9:16 แล้วโหลดช็อตที่ชอบ ตั้งชื่อ `shot-01.mp4`, `shot-02.mp4`
4. เอาไฟล์มาไว้ในโฟลเดอร์งาน แล้ว AI ตัด ต่อ ใส่เสียงและซับให้ (แอปแชตทำขั้นนี้ให้ไม่ได้ ต้องต่อเอง)

แบบฟรีได้ 50 เครดิตต่อวัน คลิป 12 ช็อต ช็อตละ 3 วินาที แบบ 720p ใช้ราว 108 เครดิต หรือประมาณ 3 วัน ลองแบบ 360p ก่อนจะประหยัดกว่า
ต้องอายุ 18 ปีขึ้นไป (ข้อมูลเดือนธันวาคม 2026)

</details>

AI จะแนะนำเสียงพากย์ให้ด้วย

| เสียง | ราคา | ใช้หารายได้ได้ไหม | เหมาะกับ |
|---|---|---|---|
| **อัดเสียงตัวเอง** (Audacity) | ฟรี | ได้ | มือใหม่ และคลิปที่จะโพสต์จริง |
| **VoxCPM2** (ลงในเครื่อง) | ฟรี | ได้ | คนที่มีการ์ดจอ NVIDIA ราว 8 GB |
| **Gemini TTS** (ออนไลน์) | มีโควตาฟรี | เช็กเงื่อนไขก่อน | เครื่องไม่แรง อยากลองเสียง AI |
| **Google Cloud, Azure** (ออนไลน์) | มีโควตาฟรีรายเดือน | เช็กเงื่อนไขก่อน | คนที่ใช้บริการคลาวด์เป็น |
| **ElevenLabs** (ออนไลน์) | ฟรีจำกัด หรือเริ่ม $6 ต่อเดือน | เฉพาะแบบเสียเงิน | เสียงที่ต้องแสดงอารมณ์ |
| **Piper** (ลงในเครื่อง) | ฟรี | เสียงไทยใช้ไม่ได้ | ลองจับเวลา ฝึกทำ |

ทุกตัวพูดไทยได้ ราคาเช็กเมื่อธันวาคม 2026 ให้ดูหน้าเว็บของแต่ละเจ้าอีกครั้งก่อนใช้

เครื่องมือซับและตัดต่อก็มี ดูทั้งหมดที่ [tools.md](skills/short-clip-workflow/references/tools.md) (อังกฤษ)

**3. ตั้งสไตล์ของคุณ**

```text
ใช้ short-clip-workflow ช่วยตั้งไฟล์ my-style.md ให้หน่อย
```

**4. ทำคลิปแรก**

```text
เสนอไอเดียคลิป 3 เรื่อง
```

เลือกเรื่องที่ชอบ แล้วทำตามไปทีละขั้น

## ต้องมีอะไรบ้าง

- โปรแกรม AI หนึ่งตัวจากตารางข้างบน
- เสียงพากย์ของตัวเองหรือเสียง AI
- เครื่องมือทำภาพที่เลือกในขั้น 2

## ในนี้มีอะไร

| ไฟล์ | ใช้ทำอะไร |
|---|---|
| [LEARN.md](LEARN.md) | แบบฝึก 6 บท สำหรับเรียนหรือสอน |
| [ตัวอย่าง Storyboard](examples/rain-of-unsaid-words.md) | คลิป 30 วินาทีที่เขียนครบทุกช่อง |
| [SKILL.md](skills/short-clip-workflow/SKILL.md) | ขั้นตอนหลักที่ AI อ่าน (อังกฤษ) |
| [references/](skills/short-clip-workflow/references/) | คู่มือแต่ละขั้นที่ AI อ่าน (อังกฤษ) |
| [downloads/](downloads/) | ไฟล์สำหรับอัปโหลดในแอปแชต |
| [my-style.md](skills/short-clip-workflow/templates/my-style.md) | แบบฟอร์มสไตล์ของคุณ |

## ปรับเป็นของตัวเอง

- **สไตล์** แก้ใน `my-style.md` ไม่ต้องแตะสกิล
- **ขั้นตอน** แก้ใน `SKILL.md`
- ตัวเลขในคู่มือเป็นค่าเริ่มต้น ถ้าคลิปของคุณบอกอีกอย่าง ให้เชื่อคลิปของคุณ

## For AI agents

If a user asked you to install this skill:

1. Copy the folder `skills/short-clip-workflow` into the user's personal skills folder. If a folder with that name is already there, ask before replacing it.

   | You are | Folder |
   |---|---|
   | Claude Code | `~/.claude/skills/` |
   | Codex | `~/.agents/skills/` |
   | Antigravity | `~/.agents/skills/`, or `~/.gemini/config/skills/` if it isn't found there |
   | another agent | your own skills folder, or `.agents/skills/` in the project |

2. Read the installed `SKILL.md`, then start with `references/setup.md`: ask how they want to make pictures, check their computer, and recommend the tools before any clip work.
3. If the skill doesn't show up, tell the user to restart the app.

If you changed anything in `skills/`, run `python downloads/build.py` before you commit.

## ลิขสิทธิ์

[MIT](LICENSE) นำไปใช้ แก้ และสอนต่อได้ โดยเก็บไฟล์ลิขสิทธิ์ไว้ด้วย
บางส่วนดัดแปลงจากงานของคนอื่น ดูที่ [THIRD_PARTY.md](THIRD_PARTY.md)

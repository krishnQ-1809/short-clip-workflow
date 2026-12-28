# Short Clip Workflow

Workflow ทำคลิปสั้นแนวตั้งแบบเล่าเรื่องด้วย Claude Code ตั้งแต่คิดไอเดียจนได้ไฟล์จบ
ใช้กับสไตล์ภาพและเครื่องมือตัดต่อแบบไหนก็ได้

> **English:** A Claude Code skill for planning and making narrated vertical shorts. The skill files are in English; this page, the lessons, the example and the templates are in Thai. Bring your own style and tools.

## ภาพรวม

```mermaid
flowchart LR
  A[1 ไอเดีย] --> B[2 Storyboard]
  B -->|อนุมัติ| C[3 เสียง]
  C -->|อนุมัติ| D[4 สร้างภาพ]
  D --> E[5 ตรวจและส่ง]
```

คุณตัดสินใจแค่ตอนเลือกเรื่อง อนุมัติ Storyboard และอนุมัติเสียง ที่เหลือ Claude ทำต่อจนจบ

## เริ่มใช้

**1. ติดตั้งสกิล**

เปิด [Claude Code](https://claude.com/claude-code) ในโฟลเดอร์เปล่าสำหรับทำคลิป แล้วส่งข้อความนี้

```text
ติดตั้งสกิลจาก https://github.com/krishnQ-1809/short-clip-workflow แล้วแนะนำเครื่องมือที่ต้องลงก่อนเริ่ม
```

<details>
<summary>หรือติดตั้งเอง</summary>

ดาวน์โหลด repo นี้ (ปุ่ม **Code → Download ZIP**) แล้วก๊อปโฟลเดอร์ `skills/short-clip-workflow` ไปไว้ที่

| ระบบ | ที่อยู่ |
|---|---|
| Windows | `C:\Users\<ชื่อผู้ใช้>\.claude\skills\` |
| macOS, Linux | `~/.claude/skills/` |

</details>

**2. เตรียมเครื่องมือ**

ไม่ต้องเลือกเอง Claude จะถามว่าอยากได้คลิปแบบไหน ดูสเปกเครื่อง แล้วแนะนำตัวที่เหมาะพร้อมเหตุผล และลงให้หลังจากคุณตกลงเท่านั้น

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

1. ทำไอเดีย Storyboard และเสียงกับ Claude ตามปกติ
2. Claude เขียน prompt ให้ทีละช็อต พร้อมบอกความยาวและเครดิตที่ต้องใช้
3. คุณเอา prompt ไปวางใน Flow เลือกแนวตั้ง 9:16 แล้วโหลดช็อตที่ชอบ ตั้งชื่อ `shot-01.mp4`, `shot-02.mp4`
4. เอาไฟล์มาไว้ในโฟลเดอร์งาน แล้ว Claude ตัด ต่อ ใส่เสียงและซับให้

แบบฟรีได้ 50 เครดิตต่อวัน คลิป 12 ช็อต ช็อตละ 3 วินาที แบบ 720p ใช้ราว 108 เครดิต หรือประมาณ 3 วัน ลองแบบ 360p ก่อนจะประหยัดกว่า
ต้องอายุ 18 ปีขึ้นไป (ข้อมูลเดือนธันวาคม 2026)

</details>

Claude จะแนะนำเสียงพากย์ให้ด้วย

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

- [Claude Code](https://claude.com/claude-code)
- เสียงพากย์ของตัวเองหรือเสียง AI
- เครื่องมือทำภาพที่เลือกในขั้น 2

## ในนี้มีอะไร

| ไฟล์ | ใช้ทำอะไร |
|---|---|
| [LEARN.md](LEARN.md) | แบบฝึก 6 บท สำหรับเรียนหรือสอน |
| [ตัวอย่าง Storyboard](examples/rain-of-unsaid-words.md) | คลิป 30 วินาทีที่เขียนครบทุกช่อง |
| [SKILL.md](skills/short-clip-workflow/SKILL.md) | ขั้นตอนหลักที่ Claude อ่าน (อังกฤษ) |
| [references/](skills/short-clip-workflow/references/) | คู่มือแต่ละขั้นที่ Claude อ่าน (อังกฤษ) |
| [my-style.md](skills/short-clip-workflow/templates/my-style.md) | แบบฟอร์มสไตล์ของคุณ |

## ปรับเป็นของตัวเอง

- **สไตล์** แก้ใน `my-style.md` ไม่ต้องแตะสกิล
- **ขั้นตอน** แก้ใน `SKILL.md`
- ตัวเลขในคู่มือเป็นค่าเริ่มต้น ถ้าคลิปของคุณบอกอีกอย่าง ให้เชื่อคลิปของคุณ

## For Claude

If a user asked you to install this skill:

1. Copy `skills/short-clip-workflow` into the user's personal skills folder. If a folder with that name is already there, ask before replacing it.
2. Read the installed `SKILL.md`, then start with `references/setup.md`: ask how they want to make pictures, check their computer, and recommend the tools before any clip work.
3. If the skill doesn't show up, tell the user to run `/reload-skills` or restart Claude Code.

## ลิขสิทธิ์

[MIT](LICENSE) นำไปใช้ แก้ และสอนต่อได้ โดยเก็บไฟล์ลิขสิทธิ์ไว้ด้วย
บางส่วนดัดแปลงจากงานของคนอื่น ดูที่ [THIRD_PARTY.md](THIRD_PARTY.md)

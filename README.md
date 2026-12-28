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

**1. ติดตั้ง**

ดาวน์โหลด repo นี้ (ปุ่ม **Code → Download ZIP**) แล้วก๊อปโฟลเดอร์ `skills/short-clip-workflow` ไปไว้ที่

| ระบบ | ที่อยู่ |
|---|---|
| Windows | `C:\Users\<ชื่อผู้ใช้>\.claude\skills\` |
| macOS, Linux | `~/.claude/skills/` |

**2. ตั้งสไตล์ของคุณ**

เปิด Claude Code ในโฟลเดอร์งาน แล้วพิมพ์

```text
ใช้ short-clip-workflow ช่วยตั้งไฟล์ my-style.md ให้หน่อย
```

**3. ทำคลิปแรก**

```text
เสนอไอเดียคลิป 3 เรื่อง
```

เลือกเรื่องที่ชอบ แล้วทำตามไปทีละขั้น

## ต้องมีอะไรบ้าง

- [Claude Code](https://claude.com/claude-code)
- โปรแกรมทำภาพหรือตัดต่อที่คุณถนัด
- เสียงพากย์ของตัวเองหรือเสียง AI
- `ffmpeg` สำหรับปรับเสียง และ Python 3 สำหรับตรวจแคปชัน

ถ้าอยากได้แค่บทกับ Storyboard ใช้ Claude Code อย่างเดียวก็พอ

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

## ลิขสิทธิ์

[MIT](LICENSE) นำไปใช้ แก้ และสอนต่อได้ โดยเก็บไฟล์ลิขสิทธิ์ไว้ด้วย
บางส่วนดัดแปลงจากงานของคนอื่น ดูที่ [THIRD_PARTY.md](THIRD_PARTY.md)

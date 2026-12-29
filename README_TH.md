# 3D Asset Checker

**เครื่องมือสำหรับตรวจสอบคุณภาพ 3D Assets ภายใน Blender**

3D Asset Checker เป็น Add-on ที่พัฒนาด้วยภาษา Python โดยใช้ Blender Python API (`bpy`) มีวัตถุประสงค์เพื่อช่วยตรวจสอบปัญหาเบื้องต้นของ 3D Objects ที่เลือกภายใน Blender เช่น การตั้งชื่อ Object, การกำหนด Material, ค่า Scale และจำนวน Polygon พร้อมแสดงรายงานผลการตรวจสอบผ่าน Interface ภายใน Blender

## ความสามารถหลัก (Features)

### 1. ตรวจสอบชื่อ Object (Object Name Validation)
- ตรวจสอบว่า Object ยังคงใช้ชื่อเริ่มต้นของ Blender หรือไม่
- แจ้งเตือนเมื่อพบ Object ที่ยังไม่ได้เปลี่ยนชื่อ

### 2. ตรวจสอบ Material (Material Validation)
- ตรวจสอบว่า Mesh Object มีการกำหนด Material หรือไม่
- แจ้งเตือนเมื่อพบ Object ที่ไม่มี Material Slot

### 3. ตรวจสอบ Scale (Scale Validation)
- ตรวจสอบว่า Mesh Object มีค่า Scale แตกต่างจากค่าเริ่มต้นหรือไม่
- แจ้งเตือนเมื่อพบ Object ที่มีค่า Scale ไม่เท่ากับ (1, 1, 1)
- มีฟังก์ชัน Apply Scale สำหรับ Apply Scale ให้กับ Mesh Objects ที่เลือก

### 4. ตรวจนับ Polygon (Polygon Counter)
- นับจำนวน Polygon ของแต่ละ Mesh Object
- คำนวณจำนวน Polygon รวมของ Objects ที่เลือก

### 5. รายงานผลการตรวจสอบ (Asset Report)
- แสดงจำนวนปัญหาที่ตรวจพบทั้งหมด (Total Issues)
- แสดงจำนวน Polygon รวม (Total Polygons)
- แสดงจำนวน Object ที่ตรวจสอบ (Total Objects)
- แสดงรายการปัญหาแยกตามชื่อ Object

## วิธีติดตั้ง (Installation)

1. ดาวน์โหลดหรือ Clone Repository นี้
2. เปิดโปรแกรม Blender
3. ไปที่ Edit → Preferences → Add-ons
4. เลือก Install from Disk
5. เลือกไฟล์ `3D_Asset_Checker.py`
6. เปิดใช้งาน Add-on

## วิธีใช้งาน (How to Use)

1. เปิดหน้า 3D Viewport ภายใน Blender
2. กดปุ่ม `N` เพื่อเปิด Sidebar
3. เลือกแท็บ Asset Checker
4. เลือก Objects ที่ต้องการตรวจสอบ
5. กดปุ่ม Check Asset เพื่อเริ่มการตรวจสอบ
6. ตรวจสอบผลลัพธ์ที่แสดงบน Panel
7. หากพบปัญหาเกี่ยวกับ Scale สามารถใช้ปุ่ม Asset Scale เพื่อ Apply Scale ให้กับ Mesh Objects ที่เลือก

## เทคโนโลยีที่ใช้ (Technical Details)

| รายการ | เทคโนโลยี |
|---|---|
| ภาษาโปรแกรม | Python |
| โปรแกรม | Blender |
| API | Blender Python API (`bpy`) |
| ส่วนติดต่อผู้ใช้ | Blender Operator และ Panel |
| เวอร์ชัน | 1.0 |

## โครงสร้างโปรเจกต์ (Project Structure)

```text
3D-Asset-Checker/
├── 3D_Asset_Checker.py
├── README.md
└── screenshots/
```

## สิ่งที่ได้เรียนรู้ (What I Learned)

- การพัฒนา Add-on ด้วย Blender Python API
- การสร้าง Custom Operator และ Panel
- การตรวจสอบข้อมูลของ 3D Objects ด้วย Python
- การจัดการ Selected Objects และ Active Object
- การใช้ Python เพื่อควบคุม Object Transformation
- การจัดเก็บและแสดงผลข้อมูลจากการตรวจสอบ

## ข้อมูลโปรเจกต์ (Project Information)

- **ผู้พัฒนา:** Park
- **เวอร์ชัน:** 1.0
- **Blender Compatibility:** Blender 4.0+
- **สถานะ:** พัฒนาเสร็จสิ้น (Completed)
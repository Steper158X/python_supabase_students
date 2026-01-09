from config import supabase

print("=== อัปเดตข้อมูลนักศึกษา ===")

student_id = input("รหัสนักศึกษาที่ต้องการแก้ไข: ")
name = input("ชื่อใหม่: ")
gpa = input("GPA ใหม่: ")

data = {
    "name": name,
    "gpa": float(gpa)
}

result = supabase.table("student").update(data).eq("id", student_id).execute()
print("อัปเดตข้อมูลสำเร็จ!")
print(result.data)

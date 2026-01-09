from config import supabase

print("=== เพิ่มข้อมูลนักศึกษา ===")

student_id = input("รหัสนักศึกษา (8 หลัก): ")
name = input("ชื่อนักศึกษา: ")
gpa = input("เกรดเฉลี่ย: ")

data = {
    "id": student_id,
    "name": name,
    "gpa": float(gpa)
}

result = supabase.table("student").insert(data).execute()
print("เพิ่มข้อมูลสำเร็จ!")
print(result.data)

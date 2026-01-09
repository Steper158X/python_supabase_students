from config import supabase

print("=== ดูข้อมูลนักศึกษา ===")

result = supabase.table("student").select("*").execute()

for student in result.data:
    print(f"รหัส: {student['id']} | ชื่อ: {student['name']} | GPA: {student['gpa']}")

from config import supabase

print("=== ลบข้อมูลนักศึกษา ===")

student_id = input("รหัสนักศึกษาที่ต้องการลบ: ")

result = supabase.table("student").delete().eq("id", student_id).execute()
print("ลบข้อมูลสำเร็จ!")
print(result.data)

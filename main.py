from config import supabase

print("=== ระบบจัดการนักศึกษา ===")
print("1. เพิ่มนักศึกษา")
print("2. ดูนักศึกษาทั้งหมด")
print("3. แก้ไขนักศึกษา")
print("4. ลบนักศึกษา")

choice = input("เลือกเมนู: ")

if choice == "1":
    student_id = input("รหัสนักศึกษา: ")
    name = input("ชื่อ: ")
    gpa = input("GPA: ")
    data = {"id": student_id, "name": name, "gpa": float(gpa)}
    result = supabase.table("student").insert(data).execute()
    print("เพิ่มสำเร็จ!", result.data)

elif choice == "2":
    result = supabase.table("student").select("*").execute()
    for s in result.data:
        print(f"{s['id']} - {s['name']} - GPA: {s['gpa']}")

elif choice == "3":
    student_id = input("รหัสที่ต้องการแก้: ")
    name = input("ชื่อใหม่: ")
    gpa = input("GPA ใหม่: ")
    data = {"name": name, "gpa": float(gpa)}
    result = supabase.table("student").update(data).eq("id", student_id).execute()
    print("แก้ไขสำเร็จ!", result.data)

elif choice == "4":
    student_id = input("รหัสที่ต้องการลบ: ")
    result = supabase.table("student").delete().eq("id", student_id).execute()
    print("ลบสำเร็จ!", result.data)

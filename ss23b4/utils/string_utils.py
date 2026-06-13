def normalize_student_names(records):
    """
    Chuẩn hóa họ tên sinh viên: Xóa khoảng trắng thừa, viết hoa chữ cái đầu.
    """
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    print("\n--- CHUẨN HÓA TÊN SINH VIÊN ---")
    for student in records:
        # Tách từ và nối lại để xóa toàn bộ khoảng trắng thừa
        words = student["name"].split()
        clean_name = " ".join(words).title()
        student["name"] = clean_name
        print(f"{student['student_id']}: {student['name']}")
        
    print(">> Đã chuẩn hóa toàn bộ tên sinh viên.")
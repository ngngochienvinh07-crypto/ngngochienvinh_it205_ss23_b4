from datetime import datetime
import colorama
from colorama import Fore, Style

# Import hàm phụ trợ từ module score_utils (Sử dụng từ package kế bên)
from utils.score_utils import calculate_average

# Khởi tạo thư viện third-party colorama
colorama.init(autoreset=True)

def classify_student(average):
    """Phân loại học lực dựa trên điểm trung bình"""
    if average >= 8.0:
        return "Giỏi"
    elif 6.5 <= average < 8.0:
        return "Khá"
    elif 5.0 <= average < 6.5:
        return "Trung bình"
    else:
        return "Yếu"

def display_student_scores(records):
    """Chức năng 1: Hiển thị danh sách sinh viên kèm điểm trung bình"""
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return
        
    print("\n--- DANH SÁCH ĐIỂM SINH VIÊN ---")
    for idx, student in enumerate(records, 1):
        avg = calculate_average(student["scores"])
        classification = classify_student(avg)
        # Format hiển thị căn lề cho đẹp mắt giống đề bài
        print(f"{idx}. [{student['student_id']}] {student['name']:<15} | Điểm: {student['scores']} | ĐTB: {avg:.2f} - {classification}")
    print("-" * 33)

def export_learning_report(records):
    """Chức năng 4: Xuất thống kê báo cáo học tập ra file và hiển thị màu"""
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    total_students = len(records)
    passed_students = 0
    failed_students = 0

    for student in records:
        avg = calculate_average(student["scores"])
        if avg >= 5.0:
            passed_students += 1
        else:
            failed_students += 1

    # Ghi dữ liệu vào file learning_report.txt
    with open("learning_report.txt", "w", encoding="utf-8") as file:
        file.write("===== BÁO CÁO HỌC TẬP RIKKEI ACADEMY =====\n")
        file.write(f"Thời gian tạo báo cáo: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        file.write(f"Tổng số sinh viên: {total_students}\n")
        file.write(f"Số sinh viên đạt yêu cầu: {passed_students}\n")
        file.write(f"Số sinh viên cần cải thiện: {failed_students}\n")
        file.write("==========================================\n")

    # Hiển thị kết quả lên terminal
    print("\n--- XUẤT BÁO CÁO HỌC TẬP ---")
    print(f"Tổng số sinh viên: {total_students}")
    print(f"Số sinh viên đạt yêu cầu: {passed_students}")
    print(f"Số sinh viên cần cải thiện: {failed_students}")
    
    # Sử dụng third-party module colorama để in chữ màu XANH LÁ
    print(Fore.GREEN + ">> Đã xuất báo cáo ra file learning_report.txt" + Style.RESET_ALL)
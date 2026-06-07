grade_book = [
    {"id": "SV01", "name": "Nguyễn Văn A", "info": (8.5, 7.0)},
    {"id": "SV02", "name": "Trần Thị B", "info": (6.0, 9.0)}
]

def find_student_by_id(book, student_id):
    for i in range(len(book)):
        if book[i]["id"] == student_id:
            return i
    return -1

def display_grades(book):
    print("\n--- BẢNG ĐIỂM HỌC SINH ---")
    if len(book) == 0:
        print("Hệ thống chưa có dữ liệu học sinh.")
        return
        
    print(f"{'Mã SV':<6} | {'Tên Học Sinh':<20} | {'Điểm Toán':<9} | {'Điểm Anh':<8} | ĐTB")
    print("-" * 65)
    for student in book:
        math_score, english_score = student["info"]
        dtb = (math_score + english_score) / 2
        print(f"{student['id']:<6} | {student['name']:<20} | {math_score:<9.1f} | {english_score:<8.1f} | {dtb:.2f}")
    print("-" * 65)

def add_student(book):
    print("\n--- THÊM HỒ SƠ HỌC SINH MỚI ---")
    while True:
        raw_id = input("Nhập mã học sinh mới: ").strip()
        clean_id = raw_id.upper()
        
        if not clean_id:
            print("Lỗi: Mã học sinh không được để trống!")
            continue
            
        if find_student_by_id(book, clean_id) != -1:
            print(f"Lỗi: Mã học sinh {clean_id} đã tồn tại! Vui lòng nhập mã khác.")
            return
        break

    name = input("Nhập tên học sinh: ").strip()
    
    while True:
        try:
            math_score = float(input("Nhập điểm Toán (0-10): "))
            if 0.0 <= math_score <= 10.0:
                break
            print("Lỗi: Điểm số phải nằm trong khoảng từ 0 đến 10.")
        except ValueError:
            print("Lỗi: Định dạng điểm không hợp lệ. Vui lòng nhập số.")

    while True:
        try:
            english_score = float(input("Nhập điểm Anh (0-10): "))
            if 0.0 <= english_score <= 10.0:
                break
            print("Lỗi: Điểm số phải nằm trong khoảng từ 0 đến 10.")
        except ValueError:
            print("Lỗi: Định dạng điểm không hợp lệ. Vui lòng nhập số.")

    new_student = {
        "id": clean_id,
        "name": name,
        "info": (math_score, english_score)
    }
    book.append(new_student)
    print(f"Thành công: Đã thêm học sinh {clean_id} vào hệ thống!")

def update_scores(book):
    print("\n--- CẬP NHẬT ĐIỂM SỐ ---")
    raw_id = input("Nhập mã học sinh cần cập nhật: ").strip()
    clean_id = raw_id.upper()
    
    idx = find_student_by_id(book, clean_id)
    if idx == -1:
        print(f"Lỗi: Không tìm thấy học sinh mang mã {clean_id} trong hệ thống!")
        return

    while True:
        try:
            new_math = float(input("Nhập điểm Toán mới: "))
            if 0.0 <= new_math <= 10.0:
                break
            print("Lỗi: Điểm số phải nằm trong khoảng từ 0 đến 10.")
        except ValueError:
            print("Lỗi: Vui lòng nhập số thực hợp lệ.")

    while True:
        try:
            new_english = float(input("Nhập điểm Anh mới: "))
            if 0.0 <= new_english <= 10.0:
                break
            print("Lỗi: Điểm số phải nằm trong khoảng từ 0 đến 10.")
        except ValueError:
            print("Lỗi: Vui lòng nhập số thực hợp lệ.")

    book[idx]["info"] = (new_math, new_english)
    print(f"Thành công: Đã cập nhật điểm cho học sinh {clean_id}!")

def delete_student(book):
    print("\n--- XÓA HỒ SƠ HỌC SINH ---")
    raw_id = input("Nhập mã học sinh cần xóa: ").strip()
    clean_id = raw_id.upper()
    
    idx = find_student_by_id(book, clean_id)
    if idx == -1:
        print(f"Lỗi: Không tìm thấy học sinh mang mã {clean_id} để xóa!")
        return
        
    book.pop(idx)
    print(f"Thành công: Đã xóa hồ sơ học sinh {clean_id} khỏi hệ thống!")

def main():
    while True:
        print("\n=== HỆ THỐNG QUẢN LÝ ĐIỂM SỐ ===")
        print("1. Xem bảng điểm học sinh")
        print("2. Thêm hồ sơ học sinh mới")
        print("3. Cập nhật điểm số")
        print("4. Xóa hồ sơ học sinh")
        print("5. Thoát chương trình")
        print("================================")
        
        choice = input("Chọn chức năng (1-5): ").strip()
        
        if choice == "1":
            display_grades(grade_book)
        elif choice == "2":
            add_student(grade_book)
        elif choice == "3":
            update_scores(grade_book)
        elif choice == "4":
            delete_student(grade_book)
        elif choice == "5":
            print("Cảm ơn bạn đã sử dụng hệ thống. Hẹn gặp lại!")
            break
        else:
            print("Lựa chọn không hợp lệ. Vui lòng nhập lại số từ 1 đến 5!")

if __name__ == "__main__":
    main()
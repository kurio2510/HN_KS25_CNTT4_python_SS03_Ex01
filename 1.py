# Code cũ
print (" --- PHẦN MỀM TÍNH TỔNG QUỸ LƯƠNG --- ")
# Vòng lặp chạy 3 Lần dể nhập Lương cho 3 nhân viên
for employee_number in range(1, 4):
# Khởi tạo chiếc hộp dựng tổng tiền
    total_budget = 0
    print ("Đang xử lý nhân viên số", employee_number)
    # Nhập mức Lương
    salary = int(input(" Nhập mức Lương (VNĐ): "))
    # Thực hiện thao tác cộng dồn tiền vào chiếc hộp
    total_budget = total_budget + salary
# Sau khi nhập xong cả 3 người, in tổng tiền ra màn hình
print ("KẾT QUẢ: TỔNG NGÂN SÁCH CẦN CHUẨN BỊ LÀ: ", total_budget, "VND")

# (1) Phân tích lỗi
# Lỗi nằm ở chỗ:
# for employee_number in range(1, 4):
#     total_budget = 0

# Biến total_budget bị gán lại bằng 0 mỗi lần lặp nên không cộng dồn được, chỉ giữ giá trị lần nhập cuối.
# Đây là lỗi logic:
# Khởi tạo biến tích lũy bên trong vòng lặp.

# (2) Code sửa đúng
print("=== PHẦN MỀM TÍNH TỔNG QUỸ LƯƠNG ===")
# Khởi tạo tổng trước vòng lặp
total_budget = 0
# Nhập lương 3 nhân viên
for employee_number in range(1, 4):
    print(f"Đang xử lý nhân viên số {employee_number}")
    salary = int(input("Nhập mức lương (VND): "))
    # Cộng dồn
    total_budget += salary
# In kết quả
print("KẾT QUẢ: TỔNG NGÂN SÁCH CẦN CHUẨN BỊ LÀ: ", total_budget, "VND")
print("— PHẦN MỀM TÍNH TỔNG QUỸ LƯƠNG —")

total_budget = 0

# lỗi là để total_budget = 0 trong vòng lặp for

for employee_number in range(1, 4):
    print(f"Đang xử lý nhân viên số {employee_number}")
    
    # Nhập mức lương từ bàn phím và chuyển thành kiểu số nguyên
    salary = int(input("Nhập mức lương (VNĐ): "))
    
    # Thực hiện thao tác cộng dồn liên tục vào tổng ngân sách
    total_budget = total_budget + salary

# Sau khi hoàn thành vòng lặp, in kết quả tổng hợp ra màn hình
print(f"—> KẾT QUẢ: TỔNG NGÂN SÁCH CẦN CHUẨN BỊ LÀ: {total_budget} VNĐ")
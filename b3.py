#   - I (str): 
#     + employee_id: Mã nhân viên.
#     + full_name: Họ và tên.
#     + department: Phòng ban công tác.
#   - O: 
#     + In "Phiếu Hồ sơ Điện tử" nếu hợp lệ.
#     + In lỗi "Dữ liệu không hợp lệ..." nếu dính bẫy khoảng trắng/trống.

#   - Use "for i in range(1, 4)" chạy đúng 3 lần cho 3 nhân sự.
#   - Dùng .strip() bỏ khoảng trắng thừa.
#     dùng if - else để chặn lại, báo lỗi và không in.

for i in range(1, 4):
    print(f"\n[TIẾP NHẬN NHÂN SỰ MỚI #{i}]")
    employee_id = input("Mã nhân viên: ")
    full_name = input("Họ và tên nhân viên: ")
    department = input("Phòng ban công tác: ")
    clean_id = employee_id.strip()
    clean_name = full_name.strip()
    if clean_id == "" or clean_name == "":
        print("\n[CẢNH BÁO] Dữ liệu tên hoặc mã không hợp lệ! Hủy bỏ tạo hồ sơ cho nhân viên")
    else:
        print("---------- PHIẾU HỒ SƠ NHÂN SỰ ĐIỆN TỬ ----------")
        print(f" * Mã nhân viên    : {clean_id}")
        print(f" * Họ và tên       : {clean_name}")
        print(f" * Phòng ban       : {department.strip()}")
        print("[Hệ thống]: Khởi tạo hồ sơ thành công!")
print("\n[HOÀN TẤT]: Đã duyệt xong danh sách 3 nhân sự mới!")
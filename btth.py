raw_input = "   nGuyen vaN aN  ;  2004   "
new_input = raw_input.split(';')
names = new_input[0].strip()
years = new_input[1].strip()
while True:
    print('===== HỆ THỐNG XỬ LÝ THÀNH VIÊN =====')
    print('1. Hiển thị chuỗi dữ liệu gốc')
    print('2. Chuẩn hóa Họ tên và tính Tuổi')
    print('3. Tạo Mã ID và Email tự động')
    print('4. Thoát chương trình')
    print('=====================================')
    choice = int(input('Nhập lựa chọn của bạn (1-4):'))
    if choice == 1:
        print(f'Chuỗi dữ liệu gốc hiện tại: {raw_input}')
        continue
    elif choice == 2:
        print('KẾT QUẢ CHUẨN HÓA DỮ LIỆU')
        print(f'Họ và tên: {names.title()}')
        print(f'Tuổi hiện tại: {2026 - int(years)} tuổi')
        continue
    elif choice == 3:
        print('=====================================')
        print('          THẺ THÀNH VIÊN MỚI         ')
        print('=====================================')
        print(f'Họ và tên: {names.title()}')
        print(f'Mã ID: AN{years[2:]}')
        print(f'Email: {''.join(['n','v','an'])}@company.com')
        continue
    elif choice == 4:
        print('Chương trình đã dừng!')
        break
    else:
        print('Lựa chọn không hợp lệ, vui lòng nhập lại!')
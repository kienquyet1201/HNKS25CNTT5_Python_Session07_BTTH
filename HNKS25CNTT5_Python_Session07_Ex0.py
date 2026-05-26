raw_input = "   nGuyen vaN aN  ;  2004   "

while True:
    print("\n===== HỆ THỐNG XỬ LÝ THÀNH VIÊN =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa Họ tên và tính Tuổi")
    print("3. Tạo Mã ID và Email tự động")
    print("4. Thoát chương trình")
    print("=====================================")
    
    choice = input("Nhập lựa chọn của bạn (1-4): ").strip()
    
    if choice not in ['1', '2', '3', '4']:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue
        
    if choice == '1':
        print(f"\nChuỗi dữ liệu gốc: '{raw_input}'")
        
    elif choice == '2':
        parts = raw_input.split(';')
        full_name = parts[0].strip().title()
        birth_year = int(parts[1].strip())
        age = 2026 - birth_year
        
        print(f"\nHọ và tên: {full_name}")
        print(f"Tuổi: {age} tuổi (Tính đến năm 2026)")
        
    elif choice == '3':
        parts = raw_input.split(';')
        full_name = parts[0].strip().title()
        year_str = parts[1].strip()
        
        name_parts = full_name.split()
        ho = name_parts[0]
        ten_chinh = name_parts[-1]
        ten_dem = " ".join(name_parts[1:-1])
        
        # Tạo Email và Mã ID
        email_prefix = f"{ho[0]}{ten_dem[0] if ten_dem else ''}{ten_chinh}".lower()
        email = f"{email_prefix}@company.com"
        user_id = f"{ten_chinh.upper()}{year_str[-2:]}"
        
        print("\n" + "*" * 36)
        print(f"*{'THẺ THÀNH VIÊN CLB':^34}*")
        print("*" * 36)
        print(f"* ID: {user_id:<27}*")
        print(f"* Họ tên: {full_name:<23}*")
        print(f"* Email: {email:<24}*")
        print("*" * 36)
        
    elif choice == '4':
        print("\nChương trình kết thúc. Tạm biệt!")
        break
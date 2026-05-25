CURRENT_YEAR = 2026

raw_input = "  nGuyen vaN aN  ;  2004  "


def show_menu():
    print("\n" + "=" * 38)
    print("===== HỆ THỐNG XỬ LÝ THÀNH VIÊN =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa Họ tên và tính Tuổi")
    print("3. Tạo Mã ID và Email tự động")
    print("4. Thoát chương trình")
    print("=" * 38)


def feature_1():
    print("Chuỗi dữ liệu gốc hiện tại:")
    print(f"'{raw_input}'")


def feature_2():
    parts = raw_input.split(";")
    name = parts[0].strip().title()
    birth_year = int(parts[1].strip())
    age = CURRENT_YEAR - birth_year

    print("\n[KẾT QUẢ CHUẨN HÓA DỮ LIỆU]:")
    print(f"- Họ và tên: {name}")
    print(f"- Tuổi hiện tại: {age} tuổi")


def feature_3():
    parts = raw_input.split(";")
    name = parts[0].strip().title()
    birth_year = parts[1].strip()

    name_parts = name.split()
    last_name = name_parts[0]      
    middle_name = name_parts[1]     
    first_name = name_parts[-1]     

    email_prefix = (last_name[0] + middle_name[0] + first_name).lower()
    email = f"{email_prefix}@company.com"

    member_id = first_name.upper() + birth_year[-2:]

    width = 36
    print("\n" + " " * 12 + "THẺ THÀNH VIÊN MỚI")
    print("-" * width)
    print(f"{'Họ và tên':<12}: {name}")
    print(f"{'Mã ID':<12}: {member_id}")
    print(f"{'Email':<12}: {email}")
    print("-" * width)


def feature_4():
    print("Chương trình đã dừng!")


while True:
    show_menu()
    choice = input("Nhập lựa chọn của bạn (1-4): ")

    if choice == "1":
        feature_1()
    elif choice == "2":
        feature_2()
    elif choice == "3":
        feature_3()
    elif choice == "4":
        feature_4()
        break
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
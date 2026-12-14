"""Chương trình menu dòng lệnh kiểm tra mẫu in Sapo."""

from mau_in import make_templates, check_template, is_balanced, add_template


def show_menu():
    """In menu chính."""
    print()
    print("===== SAPO - MẪU IN HÓA ĐƠN =====")
    print("1. Xem các mẫu in")
    print("2. Thêm mẫu in")
    print("3. Kiểm tra một mẫu")
    print("4. Thoát")


def show_templates(templates):
    """Hiển thị toàn bộ mẫu in."""
    for index, template in enumerate(templates, start=1):
        print(f"{index}. {template}")


def add_template_menu(templates):
    """Nhập và thêm một mẫu in."""
    text = input("Mẫu in mới: ")
    try:
        added = add_template(templates, text)
        print(f"Đã thêm mẫu {len(templates)}.")
    except ValueError as error:
        print(f"Lỗi: {error}")


def check_template_menu():
    """Menu phụ kiểm tra một mẫu in."""
    print("1. Chỉ báo đúng/sai  2. Chi tiết lỗi")

    choice = input("Chọn cách kiểm tra: ")
    if choice not in ("1", "2"):
        print("Lựa chọn không hợp lệ.")
        return

    text = input("Mẫu in: ")
    error = check_template(text)

    if choice == "1":
        print("Hợp lệ" if error is None else "Không hợp lệ")
    else:
        print("Hợp lệ" if error is None else error)


def main():
    """Vòng lặp menu chính."""
    templates = make_templates()

    while True:
        show_menu()

        try:
            choice = input("Chọn chức năng (1-4): ")

            if choice == "1":
                show_templates(templates)
            elif choice == "2":
                add_template_menu(templates)
            elif choice == "3":
                check_template_menu()
            elif choice == "4":
                print("Đã lưu các mẫu in. Tạm biệt!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")

        except (EOFError, KeyboardInterrupt):
            print("\nĐã lưu các mẫu in. Tạm biệt!")
            break


if __name__ == "__main__":
    main()

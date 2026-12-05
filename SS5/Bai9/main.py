"""Chương trình menu dòng lệnh thưởng chuỗi ngày mua Bách Hóa Xanh. Chạy: python main.py"""
from chuoi_ngay import make_days, make_big_days, to_text, report_fast, add_day, benchmark, slow_fails

SIZES = (200, 400, 800)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== BÁCH HÓA XANH - THƯỞNG CHUỖI NGÀY MUA =====")
    print("1. Xem các ngày mua gần nhất")
    print("2. Ghi ngày mua")
    print("3. Báo cáo chuỗi và điểm thưởng")
    print("4. Đo bản cũ và bản mới")
    print("5. Thoát")


def handle_view_recent(days):
    """Chức năng 1: Xem k ngày mua gần nhất (mới nhất trước)."""
    raw_k = input("Số ngày cần xem: ").strip()
    try:
        k = int(raw_k)
        if k <= 0:
            raise ValueError
    except ValueError:
        print("Lỗi: Số ngày phải là số nguyên dương")
        return

    if not days:
        print("Chưa có lịch sử mua hàng.")
        return

    recent_days = [to_text(d) for d in reversed(days[-k:])]
    print(", ".join(recent_days))


def handle_add_day(days):
    """Chức năng 2: Ghi ngày mua mới vào lịch sử."""
    date_input = input("Ngày mua (YYYY-MM-DD): ")
    try:
        ordinal_day = add_day(days, date_input)
        _, current_streak, _ = report_fast(days)
        print(f"Đã ghi {to_text(ordinal_day)}. Chuỗi hiện tại: {current_streak} ngày.")
    except ValueError as error:
        print(f"Lỗi: {error}")


def handle_report(days):
    """Chức năng 3: In báo cáo chuỗi dài nhất, chuỗi hiện tại và điểm thưởng."""
    longest, current, points = report_fast(days)
    print(f"Chuỗi dài nhất: {longest} ngày | Chuỗi hiện tại: {current} ngày | Điểm thưởng: {points}")


def handle_benchmark():
    """Chức năng 4: Đo thời gian thực thi của bản cũ và bản mới."""
    rows = benchmark(SIZES)
    print("n | bản cũ (ms) | bản mới (ms)")
    for n, slow_ms, fast_ms in rows:
        print(f"{n} | {slow_ms:.2f} | {fast_ms:.3f}")
    status = "gặp RecursionError" if slow_fails(3000) else "không gặp RecursionError"
    print(f"Bản cũ với 3000 ngày: {status}")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    days = make_days()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            handle_view_recent(days)
        elif choice == "2":
            handle_add_day(days)
        elif choice == "3":
            handle_report(days)
        elif choice == "4":
            handle_benchmark()
        elif choice == "5":
            print("Cảm ơn quý khách. Hẹn gặp lại!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
"""Chương trình menu dòng lệnh theo dõi giá cổ phiếu SSI. Chạy: python main.py"""
from gia_co_phieu import make_prices, money, add_price, recent_average, best_trade, benchmark

SIZES = (50000, 100000, 200000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== SSI IBOARD - THEO DÕI GIÁ FPT =====")
    print("1. Thêm giá phiên mới")
    print("2. Xem k phiên gần nhất")
    print("3. Thời điểm mua bán tốt nhất trong quá khứ")
    print("4. Đo hiệu năng")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    prices = make_prices()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            price_text = input("Giá đóng cửa (đồng): ")
            try:
                total_sessions = add_price(prices, price_text)
                print(f"Đã thêm phiên {total_sessions}.")
            except ValueError as err:
                print(f"Lỗi: {err}")

        elif choice == "2":
            k_text = input("Số phiên: ").strip()
            if not k_text.isdigit() or int(k_text) <= 0:
                print("Lỗi: Số phiên phải là số nguyên dương")
            else:
                k = int(k_text)
                recent, avg_price = recent_average(prices, k)
                if not recent:
                    print("Chưa có dữ liệu giá.")
                else:
                    formatted_list = ", ".join(money(p) for p in recent)
                    print(formatted_list)
                    print(f"Trung bình {len(recent)} phiên: {money(avg_price)}")

        elif choice == "3":
            trade = best_trade(prices)
            if trade is None:
                print("Không có cách mua bán nào có lãi.")
            else:
                buy_session, sell_session, profit = trade
                print(f"Mua phiên {buy_session}, bán phiên {sell_session}: lãi {money(profit)} mỗi cổ phiếu.")

        elif choice == "4":
            rows = benchmark(SIZES)
            print("n | best_trade (ms) | getsizeof list giá (byte)")
            prev_ms = None
            for n, ms, mem_bytes in rows:
                if prev_ms is None:
                    ms_str = f"{ms:.2f}"
                else:
                    ratio = ms / prev_ms
                    ms_str = f"{ms:.2f} (x{ratio:.1f})"
                print(f"{n} | {ms_str} | {mem_bytes}")
                prev_ms = ms

        elif choice == "5":
            print("Lưu ý: số liệu chỉ để học, không phải khuyến nghị đầu tư. Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
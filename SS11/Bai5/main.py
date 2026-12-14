"""Chương trình menu dòng lệnh hàng đợi thanh toán MoMo. Chạy: python main.py"""
from thanh_toan import make_queue, money, submit, process, bench_drain, memory_report

SIZES = (20000, 40000, 80000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== MOMO - HÀNG ĐỢI THANH TOÁN =====")
    print("1. Xem hàng đợi")
    print("2. Gửi yêu cầu")
    print("3. Xử lý yêu cầu")
    print("4. Đo ba cách cài hàng đợi")
    print("5. Thoát")


def handle_view(queue):
    """In danh sách các yêu cầu đang chờ và tổng số lượng."""
    for req_id, phone, amount in queue.requests:
        print(f"{req_id} | {phone} | {money(amount)}")
    print(f"Đang chờ: {len(queue.requests)} yêu cầu")


def handle_submit(queue):
    """Nhận thông tin từ bàn phím và gửi yêu cầu mới vào hàng đợi."""
    phone_text = input("Số điện thoại: ")
    amount_text = input("Số tiền: ")
    req_id, _, amount = submit(queue, phone_text, amount_text)
    print(f"Đã nhận {req_id}: {money(amount)}.")


def handle_process(queue):
    """Nhận số lượng k và xử lý tối đa k yêu cầu đầu hàng đợi."""
    k_text = input("Số yêu cầu cần xử lý: ")
    processed = process(queue, k_text)
    for req_id, _, amount in processed:
        print(f"Đã xử lý {req_id}: {money(amount)}")


def handle_benchmark():
    """Chạy đo hiệu năng thời gian và bộ nhớ cho 3 cấu trúc hàng đợi."""
    rows = bench_drain(SIZES)
    print("n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)")
    for n, ms_list, ms_linked, ms_deque in rows:
        print(f"{n} | {ms_list:.1f} | {ms_linked:.1f} | {ms_deque:.1f}")

    target_n = SIZES[-1]
    list_mem, deque_mem = memory_report(target_n)
    print(f"{target_n} phần tử: list {list_mem} byte, deque {deque_mem} byte")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    queue = make_queue()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            handle_view(queue)
        elif choice == "2":
            try:
                handle_submit(queue)
            except ValueError as err:
                print(f"Lỗi: {err}")
        elif choice == "3":
            try:
                handle_process(queue)
            except ValueError as err:
                print(f"Lỗi: {err}")
        elif choice == "4":
            handle_benchmark()
        elif choice == "5":
            print("MoMo cảm ơn bạn!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
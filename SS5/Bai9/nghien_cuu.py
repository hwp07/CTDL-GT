"""Nghiên cứu mở rộng: Đệ quy đuôi (Tail Recursion) và giới hạn ngăn xếp trong CPython."""
import sys
import timeit
from chuoi_ngay import make_big_days, report_fast


def current_streak_tail(days, index=None, acc=1):
    """Tính chuỗi hiện tại kết thúc ở ngày cuối bằng đệ quy đuôi với tham số tích lũy acc."""
    if not days:
        return 0
    if index is None:
        index = len(days) - 1
    if index == 0 or days[index] - days[index - 1] != 1:
        return acc
    return current_streak_tail(days, index - 1, acc + 1)


def main():
    print(f"Giới hạn đệ quy mặc định (sys.getrecursionlimit()): {sys.getrecursionlimit()}")

    # Tạo 5.000 ngày liên tiếp để kiểm tra đệ quy đuôi
    consecutive_days = list(range(1, 5001))
    print("\n1. Thử nghiệm đệ quy đuôi với 5.000 ngày liên tiếp:")
    try:
        result = current_streak_tail(consecutive_days)
        print(f"Kết quả đệ quy đuôi: {result}")
    except RecursionError as error:
        print(f"Đệ quy đuôi vẫn gặp lỗi: {type(error).__name__} ({error})")

    # Đối chiếu với report_fast (vòng lặp)
    print("\n2. Đối chiếu với report_fast trên 5.000 ngày liên tiếp và 100.000 ngày giả lập:")
    _, current_5k, _ = report_fast(consecutive_days)
    t_5k = timeit.timeit(lambda: report_fast(consecutive_days), number=100) / 100 * 1000
    print(f"report_fast (5.000 ngày liên tiếp) -> chuỗi hiện tại: {current_5k} ngày, thời gian: {t_5k:.4f} ms")

    big_days = make_big_days(100000)
    longest_100k, current_100k, points_100k = report_fast(big_days)
    t_100k = timeit.timeit(lambda: report_fast(big_days), number=10) / 10 * 1000
    print(
        f"report_fast (100.000 ngày) -> dài nhất: {longest_100k}, hiện tại: {current_100k}, "
        f"điểm: {points_100k}, thời gian: {t_100k:.4f} ms"
    )


if __name__ == "__main__":
    main()
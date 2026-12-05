"""Nghiệp vụ thưởng chuỗi ngày mua hàng của khách thân thiết Bách Hóa Xanh.

Lịch sử là list các ngày mua (số nguyên: số thứ tự ngày, date.toordinal()), tăng dần, không trùng.
Một "chuỗi" là các ngày mua liên tiếp nhau (ngày sau = ngày trước + 1). Mỗi ngày mua được điểm bằng độ dài chuỗi
tính đến ngày đó, tối đa 7 điểm.
"""
import timeit
from datetime import date

SAMPLE_DAYS = [date(2026, 11, d).toordinal() for d in (1, 2, 3, 5, 6, 10, 11, 12, 13)]


def make_days():
    """Có sẵn. Trả về bản sao lịch sử mẫu."""
    return SAMPLE_DAYS[:]


def make_big_days(n):
    """Có sẵn. Lịch sử giả lập n ngày mua."""
    start = date(2020, 1, 1).toordinal()
    return [start + k + k // 9 for k in range(n)]


def to_text(day):
    """Có sẵn. Số thứ tự ngày -> "2026-11-13"."""
    return date.fromordinal(day).isoformat()


def _streak_end(days):
    """Hàm phụ trợ cho report_slow: tính độ dài chuỗi kết thúc ở ngày cuối cùng."""
    if not days:
        return 0
    streak = 1
    idx = len(days) - 1
    while idx > 0 and days[idx] - days[idx - 1] == 1:
        streak += 1
        idx -= 1
    return streak


def report_slow(days):
    """Có sẵn. Bản cũ đang chạy, KHÔNG sửa. Trả về (chuỗi dài nhất, chuỗi hiện tại kết thúc ở ngày cuối, tổng điểm);
    lịch sử rỗng trả (0, 0, 0)."""
    if not days:
        return 0, 0, 0
    longest, _, points = report_slow(days[:-1])
    current = _streak_end(days)
    return max(longest, current), current, points + min(current, 7)


def report_fast(days):
    """Cùng kết quả với report_slow; một lượt duyệt; 100.000 ngày trong 1 giây, không RecursionError.
    Không gọi report_slow, không đổi giới hạn đệ quy, không làm đổi days."""
    if not days:
        return 0, 0, 0

    longest = 1
    current = 1
    points = 1
    prev_day = days[0]

    for day in days[1:]:
        if day - prev_day == 1:
            current += 1
        else:
            current = 1

        if current > longest:
            longest = current

        points += current if current < 7 else 7
        prev_day = day

    return longest, current, points


def add_day(days, text):
    """Ghi ngày mua "YYYY-MM-DD" vào cuối lịch sử, trả về số thứ tự ngày. Lỗi (lịch sử giữ nguyên):
    "Ngày phải có dạng YYYY-MM-DD", "Ngày mua phải sau ngày mua gần nhất (<YYYY-MM-DD>)"."""
    cleaned = text.strip()
    parts = cleaned.split("-")
    if len(parts) != 3 or len(parts[0]) != 4 or len(parts[1]) != 2 or len(parts[2]) != 2:
        raise ValueError("Ngày phải có dạng YYYY-MM-DD")
    if not (parts[0].isdigit() and parts[1].isdigit() and parts[2].isdigit()):
        raise ValueError("Ngày phải có dạng YYYY-MM-DD")

    try:
        parsed_date = date(int(parts[0]), int(parts[1]), int(parts[2]))
    except ValueError:
        raise ValueError("Ngày phải có dạng YYYY-MM-DD")

    ordinal_day = parsed_date.toordinal()
    if days and ordinal_day <= days[-1]:
        latest_text = to_text(days[-1])
        raise ValueError(f"Ngày mua phải sau ngày mua gần nhất ({latest_text})")

    days.append(ordinal_day)
    return ordinal_day


def benchmark(sizes, number=3):
    """Với từng n trong sizes, trên make_big_days(n): đo bằng timeit một lần report_slow và report_fast (ms).
    Trả về list bộ (n, ms bản cũ, ms bản mới)."""
    results = []
    for n in sizes:
        sample = make_big_days(n)
        slow_ms = (timeit.timeit(lambda: report_slow(sample), number=number) / number) * 1000
        fast_ms = (timeit.timeit(lambda: report_fast(sample), number=number) / number) * 1000
        results.append((n, slow_ms, fast_ms))
    return results


def slow_fails(n):
    """True nếu report_slow trên make_big_days(n) gặp RecursionError."""
    sample = make_big_days(n)
    try:
        report_slow(sample)
        return False
    except RecursionError:
        return True
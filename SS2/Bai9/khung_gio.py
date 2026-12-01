
def parse_hour(text):
    # Kiểm tra kiểu dữ liệu trước khi xử lý chuỗi.
    if not isinstance(text, str):
        return None

    text = text.strip()

    # Kiểm tra định dạng HH:MM trước khi chuyển sang int.
    if len(text) != 5 or text[2] != ":":
        return None

    if not (text[:2].isdigit() and text[3:].isdigit()):
        return None

    hour = int(text[:2])
    minute = int(text[3:])

    # Kiểm tra giới hạn giờ và phút.
    if 0 <= hour <= 23 and 0 <= minute <= 59:
        return hour

    return None


def count_by_hour(times):
    # Chỉ sử dụng 24 ô cố định, không lưu từng đơn.
    # Vì số ô không phụ thuộc n nên bộ nhớ phụ là O(1).
    counts = [0] * 24
    invalid = 0

    # Duyệt danh sách đúng một lần.
    for text in times:
        hour = parse_hour(text)

        if hour is None:
            invalid += 1
        else:
            counts[hour] += 1

    return counts, invalid


def peak_hour_message(times):
    counts, invalid = count_by_hour(times)

    # Kiểm tra không có đơn hợp lệ.
    if sum(counts) == 0:
        return f"Chưa có đơn hàng hợp lệ. Bỏ qua {invalid} dòng lỗi."

    # Khởi tạo giờ cao điểm tại giờ 0.
    peak = 0

    # Duyệt 23 ô còn lại.
    # Dùng > thay vì >= để giữ giờ sớm hơn khi hòa.
    for hour in range(1, 24):
        if counts[hour] > counts[peak]:
            peak = hour

    return (
        f"Giờ cao điểm: {peak:02d}:00 - {peak:02d}:59 "
        f"({counts[peak]} đơn). Bỏ qua {invalid} dòng lỗi."
    )


# =========================
# KỊCH BẢN CHẠY THỬ
# =========================

times = [
    "20:15", " 09:05 ", "20:47", "13:30",
    "24:10", "21:02", "07:60", "9:05", "20:30"
]

print(
    'parse_hour(" 09:05 "):',
    parse_hour(" 09:05 "),
    '| parse_hour("24:10"):',
    parse_hour("24:10")
)

counts, invalid = count_by_hour(times)

print("Số đơn lúc 20 giờ:", counts[20], "| số dòng lỗi:", invalid)
print(peak_hour_message(times))

# Kiểm tra trường hợp hòa: ưu tiên giờ sớm hơn.
print(peak_hour_message(["13:10", "08:00", "13:55", "08:30"]))

# Kiểm tra giờ 0 có định dạng hai chữ số.
print(peak_hour_message(["00:10", "00:59", "12:00"]))

# Kiểm tra toàn dữ liệu lỗi.
print(peak_hour_message(["24:10", "07:60"]))

# Kiểm tra danh sách rỗng.
print(peak_hour_message([]))

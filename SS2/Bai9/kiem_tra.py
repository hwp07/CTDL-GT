
from khung_gio import parse_hour, count_by_hour, peak_hour_message


# Mục 1: Kiểm tra parse_hour.
assert parse_hour("20:15") == 20
assert parse_hour(" 09:05 ") == 9
assert parse_hour("00:59") == 0
assert parse_hour("23:59") == 23

# Mục 2: Kiểm tra chuỗi sai định dạng.
assert parse_hour("24:10") is None
assert parse_hour("07:60") is None
assert parse_hour("9:05") is None
assert parse_hour("ab:cd") is None
assert parse_hour("") is None
assert parse_hour(None) is None

# Mục 3: Kiểm tra đếm 24 ô.
times = [
    "20:15", " 09:05 ", "20:47", "13:30",
    "24:10", "21:02", "07:60", "9:05", "20:30"
]

counts, invalid = count_by_hour(times)

assert len(counts) == 24
assert counts[20] == 3
assert counts[9] == 1
assert counts[13] == 1
assert counts[21] == 1
assert invalid == 3

# Mục 4: Kiểm tra giờ cao điểm.
assert peak_hour_message(times) == (
    "Giờ cao điểm: 20:00 - 20:59 (3 đơn). "
    "Bỏ qua 3 dòng lỗi."
)

# Mục 5: Kiểm tra hòa và định dạng.
assert peak_hour_message(
    ["13:10", "08:00", "13:55", "08:30"]
) == (
    "Giờ cao điểm: 08:00 - 08:59 (2 đơn). "
    "Bỏ qua 0 dòng lỗi."
)

assert peak_hour_message(
    ["00:10", "00:59", "12:00"]
) == (
    "Giờ cao điểm: 00:00 - 00:59 (2 đơn). "
    "Bỏ qua 0 dòng lỗi."
)

# Mục 6: Kiểm tra toàn lỗi và danh sách rỗng.
assert peak_hour_message(["24:10", "07:60"]) == (
    "Chưa có đơn hàng hợp lệ. Bỏ qua 2 dòng lỗi."
)

assert peak_hour_message([]) == (
    "Chưa có đơn hàng hợp lệ. Bỏ qua 0 dòng lỗi."
)

print("Đạt cả 6 mục kiểm tra.")

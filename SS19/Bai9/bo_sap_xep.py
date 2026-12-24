"""Bộ sắp xếp kết quả tìm chuyến của FUTA: Merge sort ổn định tự viết."""

CRITERIA = {"giá tăng": 2, "giờ sớm": 1, "đánh giá cao": 3}


def normalize(text):
    """Có sẵn. Bỏ khoảng trắng hai đầu, đổi sang chữ thường."""
    return text.strip().lower()


def _merge(left, right):
    """Trộn hai list cặp (khóa, phần tử) đã xếp tăng; giữ ổn định."""
    merged = []
    i = 0
    j = 0
    while i < len(left) and j < len(right):
        # Dùng <= để khi khóa bằng nhau luôn lấy phần tử bên trái (xuất hiện trước) -> ổn định
        if left[i][0] <= right[j][0]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    if i < len(left):
        merged.extend(left[i:])
    if j < len(right):
        merged.extend(right[j:])
    return merged


def _merge_sort_pairs(pairs):
    """Merge sort đệ quy trên list các cặp (khóa, phần tử)."""
    n = len(pairs)
    if n <= 1:
        return list(pairs)
    mid = n // 2
    left = _merge_sort_pairs(pairs[:mid])
    right = _merge_sort_pairs(pairs[mid:])
    return _merge(left, right)


def merge_sort_by(items, key):
    """Trả list mới gồm các phần tử của items xếp tăng theo key(phần tử); ổn định; không sửa items."""
    pairs = [(key(item), item) for item in items]
    sorted_pairs = _merge_sort_pairs(pairs)
    return [item for _, item in sorted_pairs]


def sort_trips(trips, criterion):
    """Xếp list chuyến (mã, giờ, giá, đánh giá) theo tiêu chí; trả list mới hoặc chuỗi thông báo lỗi."""
    norm = normalize(criterion)
    if norm not in CRITERIA:
        return f"Tiêu chí không hợp lệ: {norm}"
    col = CRITERIA[norm]
    if norm == "đánh giá cao":
        # Đổi dấu điểm đánh giá để xếp giảm mà vẫn giữ nguyên tính ổn định của merge_sort_by
        return merge_sort_by(trips, lambda trip: -trip[col])
    return merge_sort_by(trips, lambda trip: trip[col])


def summary(trips, criterion):
    """Dòng hiển thị: "giá tăng: FT101, FT103, ..." hoặc thông báo lỗi; list rỗng in "Không có chuyến"."""
    norm = normalize(criterion)
    if not trips:
        if norm not in CRITERIA:
            return f"Tiêu chí không hợp lệ: {norm}"
        return "Không có chuyến"
    ranked = sort_trips(trips, criterion)
    if isinstance(ranked, str):
        return ranked
    codes = ", ".join(trip[0] for trip in ranked)
    return f"{norm}: {codes}"


if __name__ == "__main__":
    trips = [("FT105", "13:00", 290, 4.6), ("FT101", "05:30", 250, 4.8), ("FT108", "06:30", 290, 4.9),
             ("FT103", "09:15", 250, 4.6), ("FT102", "07:00", 310, 4.8), ("FT110", "10:00", 275, 4.6)]
    for criterion in ("giá tăng", "  Giờ Sớm ", "đánh giá cao", "mới nhất"):
        print(summary(trips, criterion))
    print(summary([], "giá tăng"))
    print("List gốc:", ", ".join(t[0] for t in trips))

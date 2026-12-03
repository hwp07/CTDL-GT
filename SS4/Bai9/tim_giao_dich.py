"""Tra cứu giao dịch theo mã cho tổng đài chăm sóc khách hàng ví MoMo."""

def normalize(code):
    """Có sẵn. Chuẩn hóa mã giao dịch: bỏ khoảng trắng hai đầu, đổi sang chữ in hoa."""
    return code.strip().upper()


def find_transaction(codes, target, index=0):
    """Vị trí đầu tiên từ index có mã bằng target sau chuẩn hóa; không có thì -1."""
    # Trường hợp cơ sở: đã xét hết danh sách.
    if index >= len(codes):
        return -1

    # Kiểm tra giao dịch tại vị trí hiện tại.
    if normalize(codes[index]) == normalize(target):
        return index

    # Phần ghép: nếu vị trí hiện tại không khớp, tìm ở phần còn lại.
    return find_transaction(codes, target, index + 1)


def count_matches(codes, target, index=0):
    """Đếm số giao dịch từ index có mã bằng target sau khi chuẩn hóa."""
    # Trường hợp cơ sở: không còn phần tử để kiểm tra.
    if index >= len(codes):
        return 0

    # Kết quả tại vị trí hiện tại: 1 nếu khớp, ngược lại là 0.
    current_match = 1 if normalize(codes[index]) == normalize(target) else 0

    # Phần ghép: cộng kết quả hiện tại với số lần xuất hiện ở phần còn lại.
    return current_match + count_matches(codes, target, index + 1)


def search_message(codes, target):
    """Tạo thông báo tra cứu cho nhân viên tổng đài."""
    normalized_target = normalize(target)

    if normalized_target == "":
        return "Mã giao dịch trống, vui lòng nhập lại."

    position = find_transaction(codes, normalized_target)

    if position == -1:
        return f"Không tìm thấy giao dịch {normalized_target}."

    total_matches = count_matches(codes, normalized_target)

    if total_matches > 1:
        return (
            f"Tìm thấy {normalized_target} ở dòng {position + 1} "
            f"(mã xuất hiện {total_matches} lần, cần kiểm tra trùng)."
        )

    return f"Tìm thấy {normalized_target} ở dòng {position + 1}."


if __name__ == "__main__":
    codes = ["MM2401", " mm2402", "MM2403 ", "MM2402", "MM2405"]
    print(search_message(codes, "MM2403"))
    print(search_message(codes, "mm2405 "))
    print(search_message(codes, "MM2402"))
    print(search_message(codes, "MM9999"))
    print(search_message([], "MM2401"))
    print(search_message(codes, "   "))

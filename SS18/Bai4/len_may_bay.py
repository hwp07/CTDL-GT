"""Thứ tự lên máy bay của Vietjet Air: theo nhóm ưu tiên, rồi hàng ghế từ cuối máy bay lên."""

GROUPS = ["Hỗ trợ đặc biệt", "SkyBoss", "Thường"]


def make_passengers():
    """Có sẵn. Dữ liệu mẫu: list hành khách [mã vé, nhóm, ghế] theo thứ tự check-in."""
    return [["VJ1001", "Thường", "12C"], ["VJ1002", "SkyBoss", "2A"], ["VJ1003", "Thường", "31F"],
            ["VJ1004", "Hỗ trợ đặc biệt", "18B"], ["VJ1005", "Thường", "31A"], ["VJ1006", "SkyBoss", "1C"]]


def parse_seat(text):
    """Ghế dạng <hàng 1-40><chữ A-F>, ví dụ 31F; trả (hàng, chữ); sai thì ValueError."""
    cleaned = text.strip().upper()
    if len(cleaned) < 2:
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")
    row_str = cleaned[:-1]
    letter = cleaned[-1]
    if not row_str.isdigit() or letter not in ("A", "B", "C", "D", "E", "F"):
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")
    row = int(row_str)
    if not (1 <= row <= 40):
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")
    return (row, letter)


def group_rank(name):
    """Hạng của nhóm (0, 1, 2), không phân biệt hoa thường; sai thì ValueError."""
    cleaned = name.strip().lower()
    for rank, group_name in enumerate(GROUPS):
        if group_name.lower() == cleaned:
            return rank
    raise ValueError("Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường")


def check_in(passengers, ticket, group, seat):
    """Thêm hành khách; trả mã vé đã viết hoa."""
    norm_ticket = ticket.strip().upper()
    if len(norm_ticket) != 6 or not norm_ticket.startswith("VJ") or not norm_ticket[2:].isdigit():
        raise ValueError("Mã vé phải có dạng VJ và 4 chữ số")
    for passenger in passengers:
        if passenger[0] == norm_ticket:
            raise ValueError(f"Hành khách đã check-in: {norm_ticket}")
    rank = group_rank(group)
    norm_group = GROUPS[rank]
    row, letter = parse_seat(seat)
    norm_seat = f"{row}{letter}"
    for passenger in passengers:
        if passenger[2] == norm_seat:
            raise ValueError(f"Ghế {norm_seat} đã có người")
    passengers.append([norm_ticket, norm_group, norm_seat])
    return norm_ticket


def _boarding_key(passenger):
    """Khóa so sánh: (hạng nhóm tăng dần, -hàng để hàng lớn trước, chữ ghế tăng dần)."""
    rank = group_rank(passenger[1])
    row, letter = parse_seat(passenger[2])
    return (rank, -row, letter)


def boarding_order(passengers):
    """List MỚI theo thứ tự lên máy bay; Insertion sort, không sửa passengers."""
    result = [passenger[:] for passenger in passengers]
    for i in range(1, len(result)):
        current = result[i]
        current_key = _boarding_key(current)
        j = i - 1
        while j >= 0 and _boarding_key(result[j]) > current_key:
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = current
    return result


def board(passengers, k_text):
    """Mời k khách đầu theo thứ tự lên máy bay (k từ 1 đến số khách đang chờ); xóa họ khỏi danh sách; trả list mã vé."""
    total = len(passengers)
    cleaned = str(k_text).strip()
    if not cleaned.isdigit():
        raise ValueError(f"Số khách phải từ 1 đến {total}")
    k = int(cleaned)
    if not (1 <= k <= total):
        raise ValueError(f"Số khách phải từ 1 đến {total}")
    ordered = boarding_order(passengers)
    invited_tickets = [passenger[0] for passenger in ordered[:k]]
    invited_set = set(invited_tickets)
    passengers[:] = [passenger for passenger in passengers if passenger[0] not in invited_set]
    return invited_tickets

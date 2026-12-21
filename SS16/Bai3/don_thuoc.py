"""Gom đơn thuốc theo khách cho Nhà thuốc An Khang."""


def make_book():
    """Có sẵn. Sổ đơn mẫu: 3 đơn của 2 khách."""
    book = {"orders": {}, "by_phone": {}, "next": 1}
    for phone, items in (("0912345678", "PARA x2, VITC x1"), ("0987654321", "AMOX x1"), ("0912345678", "VITC x3")):
        add_order(book, phone, items)
    return book


def parse_items(text):
    """Đổi chuỗi thuốc thành list (mã thuốc, số lượng), đồng thời kiểm tra dữ liệu."""
    import re

    result = []
    seen = set()

    for part in text.split(","):
        line = part.strip()
        match = re.fullmatch(r"([A-Za-z0-9]{2,8})\s*[xX]([0-9]+)", line)
        if match is None:
            raise ValueError(f"Dòng thuốc sai dạng: {line}")

        medicine = match.group(1).upper()
        quantity = int(match.group(2))

        if not 1 <= quantity <= 10:
            raise ValueError(f"Dòng thuốc sai dạng: {line}")

        if medicine in seen:
            raise ValueError(f"Thuốc lặp trong đơn: {medicine}")

        seen.add(medicine)
        result.append((medicine, quantity))

    return result


def add_order(book, phone_text, items_text):
    """Kiểm tra dữ liệu rồi mới tạo đơn và cập nhật hai dict."""
    phone = "".join(phone_text.split())
    if len(phone) != 10 or not phone.isdigit() or not phone.startswith("0"):
        raise ValueError("Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0")

    items = parse_items(items_text)

    order_id = f"DT{book['next']:04d}"
    book["orders"][order_id] = {"phone": phone, "items": items}
    book["by_phone"].setdefault(phone, []).append(order_id)
    book["next"] += 1

    return order_id


def orders_of(book, phone_text):
    """Trả danh sách mã đơn của khách theo thứ tự tạo, không duyệt toàn bộ đơn."""
    phone = "".join(phone_text.split())
    order_ids = book["by_phone"].get(phone)

    if not order_ids:
        raise ValueError(f"Khách {phone} chưa có đơn")

    return list(order_ids)


def top_medicine(book, phone_text):
    """Tìm thuốc có tổng số lượng lớn nhất; hòa thì giữ thuốc xuất hiện trước."""
    phone = "".join(phone_text.split())
    order_ids = book["by_phone"].get(phone)

    if not order_ids:
        raise ValueError(f"Khách {phone} chưa có đơn")

    totals = {}
    for order_id in order_ids:
        for medicine, quantity in book["orders"][order_id]["items"]:
            totals[medicine] = totals.get(medicine, 0) + quantity

    # Dict giữ thứ tự chèn, nên max giữ thuốc xuất hiện trước khi bằng điểm.
    return max(totals.items(), key=lambda item: item[1])


def cancel_order(book, order_text):
    """Hủy đơn và trả về số điện thoại của khách sở hữu đơn."""
    order_id = order_text.strip().upper()
    order = book["orders"].get(order_id)

    if order is None:
        raise ValueError(f"Không có đơn {order_id}")

    phone = order["phone"]
    del book["orders"][order_id]
    book["by_phone"][phone].remove(order_id)

    if not book["by_phone"][phone]:
        del book["by_phone"][phone]

    return phone

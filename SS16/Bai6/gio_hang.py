"""Giỏ hàng Hasaki: gộp sản phẩm trùng, giữ thứ tự thêm, đo bộ nhớ list, set, dict."""
import re
import sys

_LINE_PATTERN = re.compile(r"^\s*([A-Za-z0-9]{4,10})\s+x(\d+)\s*$")
MAX_PER_ITEM = 50


def parse_line(text):
    """(SKU in hoa, số lượng) từ chuỗi "SKU xSỐ"; SKU 4 đến 10 chữ cái hoặc chữ số, số lượng 1 đến 50."""
    raw = text.strip() if isinstance(text, str) else ""
    match = _LINE_PATTERN.match(text) if isinstance(text, str) else None
    if not match:
        raise ValueError(f"Dòng sản phẩm sai dạng: {raw}")

    sku = match.group(1).upper()
    qty = int(match.group(2))
    if qty < 1 or qty > MAX_PER_ITEM:
        raise ValueError(f"Dòng sản phẩm sai dạng: {raw}")

    return sku, qty


def add_item(cart, text):
    """Thêm vào giỏ (dict SKU -> số lượng, giữ thứ tự thêm lần đầu); trả (SKU, số lượng mới)."""
    sku, qty = parse_line(text)
    new_qty = cart.get(sku, 0) + qty
    if new_qty > MAX_PER_ITEM:
        raise ValueError(f"Mỗi sản phẩm tối đa 50 cái: {sku}")

    cart[sku] = new_qty
    return sku, new_qty


def remove_item(cart, sku_text):
    """Bỏ sản phẩm khỏi giỏ; trả số lượng đã bỏ."""
    sku = (sku_text or "").strip().upper()
    if sku not in cart:
        raise ValueError(f"Giỏ không có {sku}")

    return cart.pop(sku)


def merge_lines(cart, pasted):
    """Gộp nhiều dòng cách nhau dấu chấm phẩy vào giỏ; kiểm tra hết trước khi thêm (lỗi thì giỏ không đổi). Trả số dòng."""
    parts = [part.strip() for part in (pasted or "").split(";")]
    if not parts or any(part == "" for part in parts):
        bad = next((p for p in parts if p == ""), "")
        raise ValueError(f"Dòng sản phẩm sai dạng: {bad}")

    # Kiểm tra toàn bộ và cộng dồn tạm thời trước khi đụng vào cart thật
    pending = dict(cart)
    for part in parts:
        sku, qty = parse_line(part)
        new_qty = pending.get(sku, 0) + qty
        if new_qty > MAX_PER_ITEM:
            raise ValueError(f"Mỗi sản phẩm tối đa 50 cái: {sku}")
        pending[sku] = new_qty

    cart.clear()
    cart.update(pending)
    return len(parts)


def memory_report(sizes):
    """Mỗi n: (n, byte list, byte set, byte dict) của riêng vùng chứa với n SKU khác nhau (sys.getsizeof)."""
    rows = []
    for n in sizes:
        skus = [f"HS{i:06d}" for i in range(n)]
        sku_set = set(skus)
        sku_dict = {sku: 1 for sku in skus}
        rows.append((
            n,
            sys.getsizeof(skus),
            sys.getsizeof(sku_set),
            sys.getsizeof(sku_dict),
        ))
    return rows
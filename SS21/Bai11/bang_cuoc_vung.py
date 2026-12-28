"""Tính cước theo vùng và khối lượng cho GHN: mỗi vùng một bảng ngưỡng, tra mức bằng bisect."""
from bisect import bisect_left

TABLES = {
    "nội thành": ([500, 1000, 2000, 5000], [22000, 27000, 33000, 45000, 60000]),
    "ngoại thành": ([500, 1000, 3000], [30000, 35000, 42000, 65000]),
    "liên tỉnh": ([500, 1000, 2000, 3000, 5000], [32000, 37000, 45000, 52000, 68000, 90000]),
}


def normalize(text):
    """Có sẵn. Bỏ khoảng trắng hai đầu, đổi sang chữ thường."""
    return text.strip().lower()


def table_error(limits, fees):
    """None nếu bảng hợp lệ (ngưỡng dương, tăng ngặt; số mức cước = số ngưỡng + 1), ngược lại chuỗi lý do."""
    # Kiểm tra số lượng mức cước trước theo đúng thứ tự yêu cầu nghiệp vụ.
    if len(fees) != len(limits) + 1:
        return "số mức cước phải nhiều hơn số ngưỡng một"
    prev_limit = 0
    for limit in limits:
        if limit <= 0 or limit <= prev_limit:
            return "ngưỡng phải dương và tăng dần"
        prev_limit = limit
    return None


def _resolve_quote(zone, weight, tables, error_cache=None):
    """Kiểm tra vùng, khối lượng, bảng cước và trả về (vùng_chuẩn, cước_hoặc_lỗi, có_lỗi)."""
    norm_zone = normalize(zone)
    if norm_zone not in tables:
        return norm_zone, f"Vùng không hợp lệ: {norm_zone}", True
    if weight <= 0:
        return norm_zone, f"Khối lượng không hợp lệ: {weight}", True

    limits, fees = tables[norm_zone]
    # Kiểm tra bảng cước; nếu có error_cache thì mỗi vùng chỉ kiểm tra một lần.
    if error_cache is not None and norm_zone in error_cache:
        err = error_cache[norm_zone]
    else:
        err = table_error(limits, fees)
        if error_cache is not None:
            error_cache[norm_zone] = err
    if err is not None:
        return norm_zone, f"Bảng cước lỗi ({norm_zone}): {err}", True

    # Dùng bisect_left vì quy tắc "đến ngưỡng" gồm cả ngưỡng: weight == limits[i] cho chỉ số i (mức fees[i]).
    idx = bisect_left(limits, weight)
    return norm_zone, fees[idx], False


def quote(zone, weight, tables):
    """Cước (đồng) của một kiện theo vùng và khối lượng (gam); dữ liệu sai trả chuỗi thông báo."""
    _, result, _ = _resolve_quote(zone, weight, tables)
    return result


def quote_many(orders, tables):
    """Dòng cước của từng đơn (mã, vùng, gam) và dòng tổng; đơn lỗi in lý do, không cộng vào tổng."""
    lines = []
    total_fee = 0
    error_cache = {}
    for order_id, zone, weight in orders:
        norm_zone, result, is_error = _resolve_quote(zone, weight, tables, error_cache)
        if is_error:
            lines.append(f"{order_id} | lỗi: {result}")
        else:
            total_fee += result
            lines.append(f"{order_id} | {norm_zone} | {weight} g | {result}")
    lines.append(f"Tổng cước: {total_fee}")
    return lines


if __name__ == "__main__":
    orders = [("GH101", "Nội thành", 500), ("GH102", " ngoại thành ", 3000), ("GH103", "liên tỉnh", 3001),
              ("GH104", "LIÊN TỈNH", 120), ("GH105", "hải đảo", 800), ("GH106", "nội thành", 0)]
    for line in quote_many(orders, TABLES):
        print(line)
    broken = {"nội thành": ([500, 500, 2000], [22000, 27000, 33000, 45000])}
    print(quote("nội thành", 700, broken))
    print(quote("nội thành", 700, {"nội thành": ([500, 1000], [22000, 27000])}))

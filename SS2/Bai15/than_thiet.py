import time


def loyal_customers_ai(buyers, min_orders):
    """Hàm gốc do AI viết (giữ lại để đối chiếu kiểm thử)."""
    result = []
    for b in buyers:
        if buyers.count(b) > min_orders and b not in result:
            result.append(b)
    return result


def loyal_customers(buyers, min_orders):
    """Trả về list mã khách có từ min_orders đơn trở lên, xếp tăng dần theo mã.
    Phiên bản sửa lỗi từ mã AI: giữ cách đếm bằng count(), không sửa list đầu vào.
    """
    if min_orders <= 0:
        return []

    # Chuẩn hóa sang danh sách mới để không làm biến đổi list đầu vào
    normalized = [b.strip().upper() for b in buyers]

    result = []
    for b in normalized:
        if normalized.count(b) >= min_orders and b not in result:
            result.append(b)

    result.sort()
    return result


def loyal_customers_fast(buyers, min_orders):
    """Giải pháp tối ưu O(n log n) không dùng set, dict hay collections.
    Sắp xếp trước để gom nhóm mã khách liền kề, sau đó đếm tuyến tính 1 lần.
    """
    if not buyers or min_orders <= 0:
        return []

    # Tạo bản sao đã chuẩn hóa và sắp xếp tăng dần (không chạm vào buyers gốc)
    sorted_buyers = sorted(b.strip().upper() for b in buyers)

    result = []
    current_customer = sorted_buyers[0]
    count = 1

    for i in range(1, len(sorted_buyers)):
        if sorted_buyers[i] == current_customer:
            count += 1
        else:
            if count >= min_orders:
                result.append(current_customer)
            current_customer = sorted_buyers[i]
            count = 1

    # Kiểm tra nhóm khách hàng cuối cùng
    if count >= min_orders:
        result.append(current_customer)

    return result


if __name__ == "__main__":
    test_cases = [
        ("TC1 - Đúng bằng ngưỡng min_orders", ["KH01", "KH02", "KH01"], 2, ["KH01"]),
        ("TC2 - Viết thường và thừa khoảng trắng", ["KH03", "KH01", "kh03 ", "KH02", " kh01", "KH03"], 2, ["KH01", "KH03"]),
        ("TC3 - Thứ tự đặt không tăng dần", ["KH09", "KH02", "KH09", "KH02"], 2, ["KH02", "KH09"]),
        ("TC4 - Kết hợp cả 3 lỗi nghiệp vụ", [" kh05", "KH01 ", "KH05", "kh01"], 2, ["KH01", "KH05"]),
        ("TC5 - Tất cả khách đều đủ ngưỡng", ["KH02", "KH01"], 1, ["KH01", "KH02"]),
        ("TC6 - Không có khách nào đủ ngưỡng", ["KH01", "KH02", "KH03"], 2, []),
        ("TC7 - Danh sách đơn rỗng", [], 2, []),
    ]

    print("=== KIỂM THỬ CÁC BỘ DỮ LIỆU ===")
    for name, data, k, expected in test_cases:
        original_copy = list(data)
        out_ai = loyal_customers_ai(data, k)
        out_fix = loyal_customers(data, k)
        out_fast = loyal_customers_fast(data, k)
        assert data == original_copy, f"Lỗi: Hàm đã làm thay đổi list đầu vào ở {name}"
        print(f"{name}:")
        print(f"  Kỳ vọng   : {expected}")
        print(f"  Mã AI gốc : {out_ai} -> {'ĐÚNG' if out_ai == expected else 'SAI'}")
        print(f"  Sửa count : {out_fix} -> {'ĐÚNG' if out_fix == expected else 'SAI'}")
        print(f"  Bản Fast  : {out_fast} -> {'ĐÚNG' if out_fast == expected else 'SAI'}")

    print("\n=== ĐO HIỆU NĂNG 50.000 ĐƠN (25.000 KHÁCH) ===")
    large_buyers = [f"KH{i % 25000:05d}" for i in range(50000)]

    t0 = time.perf_counter()
    res_ai = loyal_customers_ai(large_buyers, 2)
    t_ai = time.perf_counter() - t0
    print(f"1. Mã AI gốc (loyal_customers_ai)   : {t_ai:.2f} giây (Tìm thấy {len(res_ai)} khách)")

    t0 = time.perf_counter()
    res_fix = loyal_customers(large_buyers, 2)
    t_fix = time.perf_counter() - t0
    print(f"2. Bản sửa count (loyal_customers)  : {t_fix:.2f} giây (Tìm thấy {len(res_fix)} khách)")

    t0 = time.perf_counter()
    res_fast = loyal_customers_fast(large_buyers, 2)
    t_fast = time.perf_counter() - t0
    print(f"3. Bản tối ưu (loyal_customers_fast): {t_fast:.4f} giây (Tìm thấy {len(res_fast)} khách)")
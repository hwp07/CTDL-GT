def total_pages(n_orders, size):
    # Số trang làm tròn lên; size giả định là số nguyên dương.
    return (n_orders + size - 1) // size


def get_page(orders, page, size):
    # Chỉ tạo list kết quả của trang; orders xếp từ cũ đến mới.
    n_orders = len(orders)
    if page < 1 or page > total_pages(n_orders, size):
        return []

    end = n_orders - (page - 1) * size
    start = max(0, end - size)

    result = []
    for i in range(end - 1, start - 1, -1):
        result.append(orders[i])
    return result


orders = ["DH8001", "DH8002", "DH8003", "DH8004", "DH8005", "DH8006", "DH8007"]
print("Số trang (3 đơn mỗi trang):", total_pages(len(orders), 3))
print("Trang 1:", get_page(orders, 1, 3))
print("Trang 2:", get_page(orders, 2, 3))
print("Trang 3:", get_page(orders, 3, 3))
print("Trang 0:", get_page(orders, 0, 3))
print("Trang 4:", get_page(orders, 4, 3))
print("Số trang của 6 đơn:", total_pages(6, 3), "| của 0 đơn:", total_pages(0, 3))

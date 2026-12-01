from tra_cuu import find_order


def run_tests():
    orders = [
        {"code": "A", "status": "Đang giao"},
        {"code": "B", "status": "Đã giao"},
    ]
    assert find_order(orders, "B") == (1, 2)
    assert find_order(orders, "A") == (0, 1)
    assert find_order(orders, "X") == (None, 2)

    week = [
        {"code": "DH0901", "status": "Đã giao"},
        {"code": "DH0902", "status": "Đã hủy"},
        {"code": "DH0903", "status": "Đang giao"},
    ]
    assert find_order(week, "DH0902") == (None, 3)
    assert find_order(week, "DH0903") == (2, 3)

    assert find_order([], "A") == (None, 0)

    print("Đạt cả 5 mục kiểm tra.")

if __name__ == "__main__":
    run_tests()

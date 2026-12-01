from phan_trang import total_pages, get_page

def run_tests():
    orders = ["DH8001", "DH8002", "DH8003", "DH8004", "DH8005", "DH8006", "DH8007"]
    assert total_pages(6, 3) == 2
    assert total_pages(7, 3) == 3
    assert total_pages(0, 3) == 0
    assert get_page(orders, 1, 3) == ["DH8007", "DH8006", "DH8005"]
    assert get_page(orders, 2, 3) == ["DH8004", "DH8003", "DH8002"]
    assert get_page(orders, 3, 3) == ["DH8001"]
    assert get_page(orders, 0, 3) == []
    assert get_page(orders, 4, 3) == []
    print("Đạt cả 5 mục kiểm tra.")

if __name__ == "__main__":
    run_tests()

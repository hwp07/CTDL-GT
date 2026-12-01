
from giam_gia import (
    discounted_price,
    apply_discount_in_place,
    discounted_copy,
    total_after_discount
)


# Mục 1: Kiểm tra công thức, làm tròn và giá sàn.
assert discounted_price(259000, 15) == 220000
assert discounted_price(99000, 15) == 84000
assert discounted_price(1500, 15) == 1000
assert discounted_price(1000, 90) == 1000

# Mục 2: Kiểm tra percent không hợp lệ.
for percent in [0, 91, 95, -5]:
    try:
        discounted_price(259000, percent)
        assert False, "Phải phát sinh ValueError"
    except ValueError as error:
        assert str(error) == "Phần trăm giảm phải từ 1 đến 90."

# Mục 3: Kiểm tra discounted_copy.
prices = [259000, 99000, 1490000, 1500]
original = prices.copy()

preview = discounted_copy(prices, 15)

assert preview == [220000, 84000, 1266000, 1000]
assert prices == original
assert preview is not prices

# Mục 4: Kiểm tra apply_discount_in_place.
result = apply_discount_in_place(prices, 15)

assert result is None
assert prices == [220000, 84000, 1266000, 1000]

# Kiểm tra percent sai không làm thay đổi list.
prices_test = [259000, 99000]
original_test = prices_test.copy()

try:
    apply_discount_in_place(prices_test, 95)
    assert False, "Phải phát sinh ValueError"
except ValueError:
    assert prices_test == original_test

# Mục 5: Kiểm tra tổng tiền và gian hàng trống.
prices_total = [259000, 99000, 1490000, 1500]

assert total_after_discount(prices_total, 15) == 1571000
assert prices_total == [259000, 99000, 1490000, 1500]

empty_prices = []

assert discounted_copy(empty_prices, 15) == []
assert total_after_discount(empty_prices, 15) == 0
assert apply_discount_in_place(empty_prices, 15) is None
assert empty_prices == []

print("Đạt cả 5 mục kiểm tra.")

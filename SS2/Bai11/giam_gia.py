
def discounted_price(price, percent):
    # Kiểm tra phần trăm giảm giá.
    if not 1 <= percent <= 90:
        raise ValueError("Phần trăm giảm phải từ 1 đến 90.")

    # Tính giá sau giảm bằng phép toán số nguyên.
    raw_price = price * (100 - percent) // 100

    # Làm tròn xuống đến nghìn đồng.
    new_price = (raw_price // 1000) * 1000

    # Đảm bảo giá không thấp hơn 1.000 đồng.
    return max(new_price, 1000)


def apply_discount_in_place(prices, percent):
    # Kiểm tra trước khi sửa list để tránh thay đổi dữ liệu
    # nếu percent không hợp lệ.
    if not 1 <= percent <= 90:
        raise ValueError("Phần trăm giảm phải từ 1 đến 90.")

    # Sửa trực tiếp các phần tử của list, không tạo list mới.
    for i in range(len(prices)):
        prices[i] = discounted_price(prices[i], percent)

    # Không trả về list, mặc định trả về None.


def discounted_copy(prices, percent):
    # Tạo list mới, giữ nguyên list giá gốc.
    result = []

    for price in prices:
        result.append(discounted_price(price, percent))

    return result


def total_after_discount(prices, percent):
    # Chỉ giữ một biến tổng, không tạo list mới.
    total = 0

    for price in prices:
        total += discounted_price(price, percent)

    return total


# =========================
# KỊCH BẢN CHẠY THỬ
# =========================

prices = [259000, 99000, 1490000, 1500]

print("Giá 259.000đ giảm 15%:", discounted_price(259000, 15))

preview = discounted_copy(prices, 15)
print("Xem trước:", preview, "| giá gốc:", prices)

print("Tổng nếu mua mỗi món một cái:", total_after_discount(prices, 15))

result = apply_discount_in_place(prices, 15)
print("Áp dụng tại chỗ trả về:", result)
print("Giá sau khi áp dụng:", prices)

empty_prices = []
apply_discount_in_place(empty_prices, 15)
print("Gian hàng trống:", empty_prices, total_after_discount(empty_prices, 15))

try:
    discounted_price(259000, 95)
except ValueError as error:
    print("Giảm 95%:", error)


# PHAN_TICH.md

## 1. Phân tích Input/Output

### 1.1. discounted_price(price, percent)

- Input:
  - price: số nguyên biểu diễn giá sản phẩm.
  - percent: số nguyên biểu diễn phần trăm giảm giá.
- Output: số nguyên biểu diễn giá sau giảm.

Quy tắc:
- percent phải từ 1 đến 90.
- Giá được giảm theo phần trăm.
- Làm tròn xuống đến nghìn đồng.
- Giá sau giảm không được thấp hơn 1.000 đồng.

Nếu percent sai, phát sinh ValueError với thông báo:
"Phần trăm giảm phải từ 1 đến 90."

### 1.2. apply_discount_in_place(prices, percent)

- Input:
  - prices: list số nguyên.
  - percent: phần trăm giảm giá.
- Output: None.

Hàm sửa trực tiếp các phần tử trong list prices.
Không tạo list mới.

Nếu percent sai, phát sinh ValueError trước khi sửa dữ liệu.
Danh sách rỗng vẫn xử lý bình thường.

### 1.3. discounted_copy(prices, percent)

- Input:
  - prices: list số nguyên.
  - percent: phần trăm giảm giá.
- Output: list mới chứa giá sau giảm.

List kết quả có thứ tự giống list ban đầu.
List prices không bị thay đổi.

Nếu prices rỗng, trả về list rỗng.

### 1.4. total_after_discount(prices, percent)

- Input:
  - prices: list số nguyên.
  - percent: phần trăm giảm giá.
- Output: số nguyên là tổng giá sau giảm.

Hàm chỉ dùng biến total để tích lũy tổng.
Không tạo list mới.

Nếu prices rỗng, trả về 0.

---

## 2. Thiết kế công thức làm tròn

Giá sau giảm trước khi làm tròn:

price * (100 - percent) // 100

Để làm tròn xuống đến nghìn đồng, sử dụng:

(price_after_discount // 1000) * 1000

Sau đó đảm bảo giá sàn:

max(price_after_discount_rounded, 1000)

Trong chương trình, có thể kết hợp thành:

```python
raw_price = price * (100 - percent) // 100
new_price = (raw_price // 1000) * 1000
return max(new_price, 1000)
```

Chỉ sử dụng phép tính số nguyên, không sử dụng float.

### Kiểm tra với mức giảm 15%

| Giá gốc | Giá sau giảm trước làm tròn | Giá cuối |
|---|---:|---:|
| 259.000 | 220.150 | 220.000 |
| 99.000 | 84.150 | 84.000 |
| 1.500 | 1.275 | 1.000 |

Giá 1.500 đồng sau giảm là 1.275 đồng.
Khi làm tròn xuống đến nghìn đồng, kết quả là 1.000 đồng,
đáp ứng giá sàn.

---

## 3. Thiết kế bộ nhớ

### 3.1. apply_discount_in_place

Ban đầu:

```text
prices ────────> [259000, 99000, 1490000, 1500]
```

Sau khi gọi:

```python
apply_discount_in_place(prices, 15)
```

Bộ nhớ:

```text
prices ────────> [220000, 84000, 1266000, 1000]
```

Chỉ có một list.
Các phần tử được thay đổi trực tiếp.
Không tạo list mới.

### 3.2. discounted_copy

Ban đầu:

```text
prices ────────> [259000, 99000, 1490000, 1500]
```

Sau khi gọi:

```python
preview = discounted_copy(prices, 15)
```

Bộ nhớ:

```text
prices ────────> [259000, 99000, 1490000, 1500]

preview ───────> [220000, 84000, 1266000, 1000]
```

Có hai list độc lập.
List prices giữ nguyên.
List preview chứa giá mới.

### 3.3. total_after_discount

Ban đầu:

```text
prices ────────> [259000, 99000, 1490000, 1500]
```

Sau khi gọi:

```python
total = total_after_discount(prices, 15)
```

Bộ nhớ:

```text
prices ────────> [259000, 99000, 1490000, 1500]

total = 1571000
```

Không tạo list mới.
Chỉ sử dụng biến tổng để tích lũy kết quả.

---

## 4. Kiểm tra percent và tính an toàn

Hàm discounted_price kiểm tra percent ở đầu hàm.

Trong discounted_copy với 200.000 sản phẩm,
discounted_price được gọi 200.000 lần.
Do đó việc kiểm tra percent bên trong hàm cũng chạy
200.000 lần.

Việc kiểm tra này không làm thay đổi Big-O.
Mỗi lần kiểm tra đều là O(1), nên tổng thời gian
vẫn là O(n).

Trong apply_discount_in_place, percent được kiểm tra
trước vòng lặp.

Nếu percent sai, ValueError được phát sinh trước khi
bất kỳ phần tử nào bị sửa.
Do đó list không bị giảm giá một phần.

---

## 5. Độ phức tạp

Gọi n là số sản phẩm.

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| discounted_price | O(1) | O(1) |
| apply_discount_in_place | O(n) | O(1) |
| discounted_copy | O(n) | O(n) |
| total_after_discount | O(n) | O(1) |

### Với 200.000 sản phẩm

discounted_copy tạo một list mới chứa 200.000 phần tử
giá sau giảm.

apply_discount_in_place không tạo list mới.
Nó ghi đè trực tiếp lên list giá gốc.

total_after_discount không tạo list mới.
Nó chỉ lưu một biến tổng.

### Vì sao màn hình áp dụng không dùng discounted_copy?

Nếu sử dụng discounted_copy rồi gán đè:

```python
prices = discounted_copy(prices, 15)
```

Chương trình sẽ tạo thêm một list chứa 200.000 phần tử
trước khi thay thế tham chiếu prices.

Cách này tiêu tốn O(n) bộ nhớ phụ.

Màn hình áp dụng cần thay đổi trực tiếp dữ liệu,
do đó sử dụng apply_discount_in_place để tiết kiệm bộ nhớ.

---

## 6. Kết luận

- discounted_price: xử lý quy tắc giảm giá tại một nơi.
- apply_discount_in_place: sửa trực tiếp list, bộ nhớ phụ O(1).
- discounted_copy: tạo list mới để xem trước, bộ nhớ phụ O(n).
- total_after_discount: tích lũy tổng, bộ nhớ phụ O(1).

Ba cách xử lý list phù hợp với ba mục đích khác nhau:
xem trước, áp dụng và tính tổng.

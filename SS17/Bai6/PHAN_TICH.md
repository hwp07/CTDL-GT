# PHÂN TÍCH LỖI: DẢI GIÁ TỐT

## 1. Chạy tay k = 3

List ban đầu:

`[259, 99, 149, 389, 129, 99, 459, 75, 199]`

Selection sort tìm phần tử nhỏ nhất trong phần chưa được sắp xếp rồi đổi nó về vị trí `i`.

| Lượt | `min_index` (chỉ số tính từ 0) | List sau lượt |
|---|---:|---|
| 1 (`i = 0`) | 7 | `[75, 99, 149, 389, 129, 99, 459, 259, 199]` |
| 2 (`i = 1`) | 5 | `[75, 99, 99, 389, 129, 149, 459, 259, 199]` |
| 3 (`i = 2`) | 2 | `[75, 99, 99, 389, 129, 149, 459, 259, 199]` |

Sau 3 lượt, ba phần tử đầu là ba giá nhỏ nhất theo thứ tự tăng dần: `[75, 99, 99]`.

Kết quả lấy ra đúng nhưng trang shop vẫn lỗi vì Selection sort đã đổi trực tiếp thứ tự các phần tử trong list `prices`. Trang shop dùng chính list này để hiển thị thứ tự đăng bán, nên dữ liệu ban đầu bị xáo trộn.

## 2. Lỗi đổi list gốc

Dòng gây thay đổi list gốc là:

`prices[i], prices[min_index] = prices[min_index], prices[i]`

Đây là phép hoán đổi tại chỗ trên chính list được truyền vào hàm.

Cách sửa: tạo một bản sao trước khi sắp xếp, ví dụ `result = prices.copy()`. Sau đó thực hiện Selection sort trên `result` và trả về `result[:so_luot]`. Như vậy list gốc `prices` không bị thay đổi.

## 3. Lỗi với k âm

Với `k = -2`, biểu thức `range(k)` tương đương `range(-2)`, nên vòng lặp chạy **0 lượt**.

Tuy nhiên, câu lệnh `return prices[:k]` trở thành `return prices[:-2]`. Với list 9 phần tử, lát cắt này trả về 7 phần tử đầu, tức là bỏ 2 phần tử cuối, chứ không trả về list rỗng.

Với `k = 0`, `range(0)` cũng chạy 0 lượt và `prices[:0]` trả về `[]`. Vì vậy trường hợp `k = 0` tình cờ cho kết quả đúng, còn k âm thì không.

Cách sửa là giới hạn số lượt bằng `so_luot = min(max(k, 0), len(result))`, sau đó dùng `so_luot` cho cả vòng lặp và lát cắt kết quả.

## 4. Lỗi khi k lớn hơn số món

Với list `[120, 80, 95, 60]` có 4 phần tử và `k = 10`:

- Các lượt hợp lệ chỉ có `i = 0, 1, 2, 3`.
- Khi `i = 4` (lượt thứ 5), chương trình đặt `min_index = 4`.
- Vòng lặp trong không chạy vì không còn phần tử nào.
- Lệnh hoán đổi truy cập `prices[4]`, trong khi chỉ số hợp lệ là `0` đến `3`, nên phát sinh `IndexError: list index out of range`.

Cần giới hạn số lượt không vượt quá số phần tử: `so_luot = min(max(k, 0), len(result))`. Với ví dụ này, `so_luot = 4`, nên chỉ chạy 4 lượt.

## 5. Số phép so sánh của k lượt

Ở lượt `i`, vòng lặp trong thực hiện `n - i - 1` phép so sánh. Tổng số phép so sánh khi chạy k lượt (với `0 <= k <= n`) là:

`(n - 1) + (n - 2) + ... + (n - k)`

Có thể viết thành:

`k * (2 * n - k - 1) / 2`

Với `n = 2.000`, `k = 5`:

- Lượt 1: 1.999 phép so sánh.
- Lượt 2: 1.998 phép so sánh.
- Lượt 3: 1.997 phép so sánh.
- Lượt 4: 1.996 phép so sánh.
- Lượt 5: 1.995 phép so sánh.
- Tổng: `1.999 + 1.998 + 1.997 + 1.996 + 1.995 = 9.985` phép so sánh.

Nếu Selection sort toàn bộ 2.000 phần tử, số phép so sánh là:

`1.999 + 1.998 + ... + 1 = 2.000 * 1.999 / 2 = 1.999.000`

Vì vậy chạy 5 lượt chỉ cần 9.985 phép so sánh, ít hơn rất nhiều so với 1.999.000 phép so sánh để Selection sort toàn bộ list.

## 6. Khi nào chạy k lượt

Nên chạy k lượt Selection sort khi chỉ cần lấy một số lượng nhỏ `k` phần tử nhỏ nhất từ list có `n` phần tử, đặc biệt khi `k` nhỏ hơn nhiều so với `n`. Không cần sắp xếp những phần tử còn lại vì chúng không được dùng trong kết quả.

Nếu `k = n`, chạy k lượt chính là sắp xếp toàn bộ list. Nếu `k` gần bằng `n`, lợi thế về số phép so sánh giảm dần. Hai cách có cùng số lượt và số phép so sánh khi `k = n`; nếu so với một thuật toán sắp xếp toàn bộ khác thì chi phí cụ thể còn phụ thuộc thuật toán đó.

## 7. Bộ nhớ phụ

Hàm tạo bản sao `result = prices.copy()`, nên cần bộ nhớ phụ **O(n)** cho bản sao list. Phần Selection sort chỉ dùng thêm một số biến đơn lẻ như `i`, `j`, `min_index`, nên phần bộ nhớ phụ ngoài bản sao là **O(1)**.

Có thể tránh sao chép toàn bộ list bằng cách lưu các chỉ số hoặc các cặp (giá, vị trí) của k phần tử nhỏ nhất trong một cấu trúc phụ, hoặc dùng một cấu trúc heap kích thước k. Khi đó cần thiết kế để không hoán đổi trực tiếp các phần tử trong list gốc. Đây là ý tưởng khác, không còn là cách cài đặt Selection sort trên bản sao như bài yêu cầu.

## 8. Bộ dữ liệu thử

| Dữ liệu đầu vào | k | Kết quả mong đợi | Kết quả sau khi sửa |
|---|---:|---|---|
| `[]` | 3 | `[]` | `[]` |
| `[3, 1, 2]` | 0 | `[]` | `[]` |
| `[3, 1, 2]` | -2 | `[]` | `[]` |
| `[120, 80, 95, 60]` | 10 | `[60, 80, 95, 120]` | `[60, 80, 95, 120]` |
| `[5, 2, 2, 1, 2]` | 3 | `[1, 2, 2]` | `[1, 2, 2]` |

Ngoài các trường hợp trên, tệp `test_gia_tot.py` còn kiểm tra list gốc không bị thay đổi và so sánh kết quả với kết quả tham chiếu trên 300 bộ dữ liệu ngẫu nhiên.

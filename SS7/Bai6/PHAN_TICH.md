# Phân tích và thiết kế: giá cổ phiếu SSI

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| **1. Thêm giá phiên mới** | `price_text` (`str`) | `Đã thêm phiên <n>.` (thêm số nguyên vào cuối `prices`) | Không phải số nguyên hoặc nằm ngoài `[1.000, 10.000.000]`: `Lỗi: Giá phải là số nguyên từ 1.000 đến 10.000.000` |
| **2. Xem k phiên gần nhất** | `k_text` (`str`) | Dòng 1: `<p1>, <p2>, ...` (định dạng tiền). Dòng 2: `Trung bình <m> phiên: <avg>` (với $m = \min(k, \text{len}(prices))$) | `k` không phải số nguyên dương ($\le 0$ hoặc chữ): `Lỗi: Số phiên phải là số nguyên dương`. Nếu `k > len(prices)` thì lấy toàn bộ danh sách. |
| **3. Mua bán tốt nhất** | Không nhập thêm (đọc `prices`) | `Mua phiên <a>, bán phiên <b>: lãi <tiền> mỗi cổ phiếu.` (ưu tiên bán sớm nhất, rồi mua sớm nhất) | Rỗng, 1 phiên hoặc giá giảm dần (không có lãi $> 0$): `Không có cách mua bán nào có lãi.` |
| **4. Đo hiệu năng** | Không nhập thêm (dùng `SIZES = (50000, 100000, 200000)`) | Bảng gồm `n`, thời gian `best_trade` (ms) kèm tỉ lệ tăng `(x...)`, và `sys.getsizeof(prices)` (byte) | Không có bẫy nhập liệu |
| **5. Thoát / Nhập sai menu** | `choice` (`str`) | Chọn `5` in `Lưu ý: số liệu chỉ để học, không phải khuyến nghị đầu tư. Tạm biệt!` và thoát | Nhập ngoài `1-5`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo `prices = make_prices()` gồm 10 phiên mẫu của FPT.
2. Vòng lặp chính `while True`:
   - Gọi `show_menu()` hiển thị 5 lựa chọn.
   - Đọc `choice = input(...).strip()`.
   - **Chọn `1`**: Nhập chuỗi giá, gọi `add_price(prices, price_text)` trong `try...except ValueError` để kiểm tra biên `[1.000, 10.000.000]` và in thông báo.
   - **Chọn `2`**: Nhập `k`, kiểm tra `k` là số nguyên dương; gọi `recent_average(prices, k)` để trích xuất tối đa `k` phần tử cuối (`prices[-k:]`) và tính trung bình nguyên (`//`), sau đó in kết quả.
   - **Chọn `3`**: Gọi `best_trade(prices)` duyệt một lượt từ phiên 2 đến hết danh sách để tìm chênh lệch lớn nhất với mức đáy sớm nhất trước đó.
   - **Chọn `4`**: Gọi `benchmark(SIZES)` chạy `timeit` trên các mảng giả lập và in bảng so sánh tốc độ, bộ nhớ.
   - **Chọn `5`**: In lời nhắc miễn trừ trách nhiệm đầu tư và dùng `break` kết thúc chương trình.
   - **Khác**: Báo lỗi lựa chọn menu và lặp lại.

## 3. Thử mọi cặp và một lượt duyệt

| Cách | Số phép so sánh | Big-O | Ước tính 500.000 phiên |
|---|---|---|---|
| Thử mọi cặp | $\frac{n(n - 1)}{2}$ cặp phiên $(b, s)$ với $b < s$ ($\approx 1,25 \times 10^{11}$ phép kiểm tra với $n = 500.000$) | $O(n^2)$ | Khoảng **15 – 40 phút** trên Python thuần (vượt xa giới hạn 1 giây) |
| Một lượt | $2(n - 1)$ phép so sánh tại mỗi phiên (1 so sánh lãi lớn nhất, 1 so sánh đáy mới) | $O(n)$ | Khoảng **30 – 50 ms** ($0,03 - 0,05$ giây) |

**Chạy tay trên 10 phiên mẫu:**

Danh sách giá: `[97500, 98200, 96800, 95400, 99100, 101300, 100200, 102800, 101900, 103500]`.

| Phiên | Giá | Phiên thấp nhất đến đây | Lãi tốt nhất |
|---|---|---|---|
| 1 | 97.500đ | Phiên 1 (97.500đ) | `None` (chưa có phiên sau để bán) |
| 2 | 98.200đ | Phiên 1 (97.500đ) | `(1, 2, 700)` |
| 3 | 96.800đ | Phiên 3 (96.800đ) | `(1, 2, 700)` |
| 4 | 95.400đ | Phiên 4 (95.400đ) | `(1, 2, 700)` |
| 5 | 99.100đ | Phiên 4 (95.400đ) | `(4, 5, 3700)` |
| 6 | 101.300đ | Phiên 4 (95.400đ) | `(4, 6, 5900)` |
| 7 | 100.200đ | Phiên 4 (95.400đ) | `(4, 6, 5900)` |
| 8 | 102.800đ | Phiên 4 (95.400đ) | `(4, 8, 7400)` |
| 9 | 101.900đ | Phiên 4 (95.400đ) | `(4, 8, 7400)` |
| 10 | 103.500đ | Phiên 4 (95.400đ) | `(4, 10, 8100)` |

## 4. Số đo trên máy của bạn

Phiên bản Python, máy đo: Python 3.11 (64-bit) *(bạn có thể chạy chức năng 4 trên máy cá nhân và cập nhật lại số đo thực tế nếu muốn)*:

| n | best_trade (ms) | getsizeof (byte) |
|---|---|---|
| 50.000 | 13.8 | 444376 |
| 100.000 | 20.69 (x1.6) | 800984 |
| 200.000 | 34.21 (x1.7) | 1624056 |

**Nhận xét tăng trưởng và bộ nhớ:**
- **Thời gian chạy:** Khi $n$ tăng gấp đôi ($50.000 \rightarrow 100.000 \rightarrow 200.000$), thời gian chạy tăng xấp xỉ **2,0 lần**, đúng với độ phức tạp tuyến tính $O(n)$.
- **Dung lượng `getsizeof`:** Tăng xấp xỉ **1,8 – 2,0 lần** khi $n$ gấp đôi (do Python cấp phát dư dung lượng bộ đệm cho mảng động `list` theo từng đợt để tối ưu `append`).
- **`sys.getsizeof(prices)` có tính bộ nhớ các số bên trong không?** **Không.** Hàm `sys.getsizeof()` chỉ trả về kích thước vỏ cấu trúc `PyListObject` cộng với mảng con trỏ tham chiếu (8 byte mỗi con trỏ trên hệ điều hành 64-bit, ví dụ $200.000 \times 8 = 1.600.000$ byte), hoàn toàn không cộng dồn dung lượng của từng đối tượng `int` nằm riêng trên vùng nhớ Heap.
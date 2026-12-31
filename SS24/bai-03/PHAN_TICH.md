# Phân tích và thiết kế: khung giờ đông chuyến của Be

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem số chuyến từng giờ | Chọn `1` (`str`) | Từng dòng `<giờ>h: <số> chuyến` và `Có <n> giờ` | Bẫy 4: không làm thay đổi `trips` |
| 2. Khung giờ đông nhất | Chọn `2`, nhập `k` (`str`, số nguyên `1..n`) | `Đông nhất: <s>h-<s+k-1>h, <tổng> chuyến` | - Bẫy 1 (`k = 1`): giờ 8 và 18 cùng 510 → chọn `8h-8h`<br>- Bẫy 2: `k = 1` (24 khung), `k = 24` (`0h-23h`)<br>- Bẫy 3 (`0`, `25`, chữ): `Lỗi: Số giờ phải là số nguyên từ 1 đến 24` (hàm `busiest` trả `None`)<br>- Bẫy 5: 300.000 giờ, `k = 100.000` xong trong < 2 giây |
| 3. Khung giờ vắng nhất | Chọn `3`, nhập `k` (`str`, số nguyên `1..n`) | `Vắng nhất: <s>h-<s+k-1>h, <tổng> chuyến` | - Bằng nhau chọn khung sớm nhất<br>- `k` sai ở CLI: `Lỗi: Số giờ phải là số nguyên từ 1 đến 24` (hàm `quietest` trả `None`) |
| 4. Trung bình trượt | Chọn `4`, nhập `k` (`str`, số nguyên `1..n`) | `Trung bình trượt <k> giờ (<m> khung): <giá trị 1 chữ số thập phân cách nhau dấu cách>` | - `k` sai ở CLI: `Lỗi: Số giờ phải là số nguyên từ 1 đến 24` (hàm `moving_average` trả `[]`) |
| 5. Thoát | Chọn `5` (`str`) | `Tạm biệt!` và kết thúc | Nhập ngoài `1..5`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

```plaintext
B1: Khởi tạo trips = make_trips() (24 giờ).
B2: Lặp vô hạn:
    - In menu chính (1..5), đọc lựa chọn.
    - Nếu 1: in từng giờ và "Có <n> giờ".
    - Nếu 2: đọc k qua check_window(input, len(trips)) -> busiest(trips, k) -> in "Đông nhất: ...".
    - Nếu 3: đọc k qua check_window(input, len(trips)) -> quietest(trips, k) -> in "Vắng nhất: ...".
    - Nếu 4: đọc k qua check_window(input, len(trips)) -> moving_average(trips, k) -> in "Trung bình trượt ...".
    - Nếu 5: in "Tạm biệt!" và thoát vòng lặp.
    - Khác: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.".
    - Bắt ValueError ở các bước trên và in "Lỗi: <thông báo>".
```

## 3. Các bước, lưu đồ của window_sums; chạy tay k = 3

### Các bước của `window_sums(trips, k)`
- **B1**: Nếu `k <= 0` hoặc `k > len(trips)`, trả về `[]`.
- **B2**: Tính tổng khung đầu tiên `total = sum(trips[:k])`, khởi tạo `sums = [total]`.
- **B3**: Với `i` chạy từ `k` đến `len(trips) - 1`:
  - Cập nhật `total += trips[i] - trips[i - k]`.
  - Thêm `total` vào `sums`.
- **B4**: Trả về `sums`.

```mermaid
flowchart TD
    A["B1: k <= 0 hoặc k > len(trips)?"] -- "Có" --> B["Trả về []"]
    A -- "Không" --> C["B2: total = sum(trips[:k]); sums = [total]"]
    C --> D["B3: i từ k đến len(trips) - 1"]
    D --> E["total += trips[i] - trips[i - k]; sums.append(total)"]
    E --> D
    D -- "Hết vòng lặp" --> F["B4: Trả về sums"]
```

### Chạy tay `k = 3` cho 5 khung đầu
Với `trips = [40, 25, 15, 10, 20, 60, 180, ...]`:

| Khung | Giờ thêm vào | Giờ bỏ ra | Tổng |
|---|---|---|---|
| 0h-2h | (khung đầu: `40 + 25 + 15`) | — | `80` |
| 1h-3h | `10` (giờ 3) | `40` (giờ 0) | `50` |
| 2h-4h | `20` (giờ 4) | `25` (giờ 1) | `45` |
| 3h-5h | `60` (giờ 5) | `15` (giờ 2) | `90` |
| 4h-6h | `180` (giờ 6) | `10` (giờ 3) | `260` |

## 4. Số khung; dấu so sánh trong busiest

- **Số khung**: Khi có `n` giờ và khung dài `k` giờ ($1 \le k \le n$), giờ bắt đầu `s` chạy từ `0` đến `n - k`, nên có tổng cộng **`n - k + 1` khung**.
- **Vì sao `k > n` không có khung nào?**: Vì một khung `k` giờ cần đủ `k` phần tử liên tiếp; khi `k > n` thì giờ cuối `s + k - 1 >= k > n - 1` luôn vượt quá số giờ hiện có, nên `n - k + 1 <= 0` (0 khung).
- **Dấu so sánh trong `busiest`**: Dùng **`>`** (không dùng `>=`).
  - **Ví dụ giờ 8 và giờ 18 (`k = 1`)**: Khi duyệt đến giờ 8 (`sums[8] = 510`), `510 > best_total` đúng nên cập nhật `best_hour = 8, best_total = 510`. Đến giờ 18 (`sums[18] = 510`), phép so sánh `510 > 510` là `False` nên **không ghi đè**, giữ nguyên khung sớm hơn là `8h-8h`. Nếu dùng `>=`, `510 >= 510` là `True` sẽ ghi đè thành `18h-18h` (sai yêu cầu).

## 5. Số phép cộng và Big-O

Với $n = 300\,000$ giờ và $k = 100\,000$ giờ (có $n - k + 1 = 200\,001$ khung):
- **Bản cũ (cộng lại từng khung)**:
  - Độ phức tạp: $O((n - k + 1) \cdot k) = O(n \cdot k)$ thời gian, $O(n - k + 1)$ bộ nhớ phụ.
  - Số phép cộng: $(300\,000 - 100\,000 + 1) \times (100\,000 - 1) = 200\,001 \times 99\,999 \approx 2 \times 10^{10}$ phép cộng.
- **Bản mới (cửa sổ trượt)**:
  - Độ phức tạp: $O(n)$ thời gian, $O(n - k + 1)$ bộ nhớ phụ.
  - Số phép cộng/trừ: khung đầu cần $k - 1 = 99\,999$ phép cộng; trượt $n - k = 200\,000$ bước, mỗi bước 1 phép cộng và 1 phép trừ ($400\,000$ phép) → tổng cộng $499\,999$ phép cộng/trừ (nhanh hơn khoảng $40\,000$ lần).

# Phân tích lỗi: ước lượng chi phí thao tác

## 1. Các tham chiếu phải dịch

Cho danh sách ban đầu gồm 6 phần tử: `["A", "B", "C", "D", "E", "F"]` (`n = 6`).

- **`pop(0)`**: Lấy phần tử `"A"` ở chỉ số `0` $\rightarrow$ 5 phần tử `"B", "C", "D", "E", "F"` dịch sang trái 1 vị trí (`1 -> 0, 2 -> 1, 3 -> 2, 4 -> 3, 5 -> 4`).
- **`pop(5)`**: Lấy phần tử `"F"` ở cuối danh sách (chỉ số `5`) $\rightarrow$ không còn phần tử nào phía sau để dịch (`0` tham chiếu dịch).
- **`insert(0, x)`**: Chèn `x` vào đầu danh sách (chỉ số `0`) $\rightarrow$ toàn bộ 6 phần tử hiện tại (`"A"` đến `"F"`) dịch sang phải 1 vị trí (`0 -> 1, ..., 5 -> 6`).
- **`insert(6, x)`**: Chèn `x` vào cuối danh sách (chỉ số `6`) $\rightarrow$ không có phần tử nào cần dịch sang phải (`0` tham chiếu dịch).

So sánh với công thức trong mã hiện tại:
- Mã hiện tại dùng `n - i` cho `pop` (lẽ ra là `n - i - 1`), làm kết quả luôn lớn hơn thực tế **1** đơn vị (ví dụ `pop(0)` ra `6` thay vì `5`, `pop(5)` ra `1` thay vì `0`).
- Mã hiện tại dùng `n - i - 1` cho `insert` (lẽ ra là `n - i`), làm kết quả luôn nhỏ hơn thực tế **1** đơn vị (ví dụ `insert(0, x)` ra `5` thay vì `6`, `insert(6, x)` ra `-1` thay vì `0`).

| Thao tác | Tham chiếu phải dịch | Số lượng | Mã hiện tại |
|---|---|---|---|
| `pop(0)` | `B, C, D, E, F` (chỉ số `1..5` dịch trái) | `5` | `6` |
| `pop(5)` | *(không có)* | `0` | `1` |
| `insert(0, x)` | `A, B, C, D, E, F` (chỉ số `0..5` dịch phải) | `6` | `5` |
| `insert(6, x)` | *(không có)* | `0` | `-1` |

## 2. pop(-1)

- **Cách mã hiện tại tính**: Kiểm tra `-6 <= -1 < 6` (thỏa), sau đó tính `n - i = 6 - (-1) = 7` (vô lý vì lớn hơn cả số phần tử của mảng và đắt hơn cả lấy đầu mảng).
- **Chỉ số cần quy đổi**: Với `n = 6`, chỉ số âm `i = -1` tương ứng chỉ số dương `i + n = -1 + 6 = 5` (phần tử cuối cùng). Khi áp đúng công thức của `pop` (`n - i - 1`), ta được `6 - 5 - 1 = 0`.

## 3. insert(99, x)

- **Vì sao ra số âm**: Mã hiện tại chỉ kẹp nhánh `if i > n: i = n` (`i` thành `6`), rồi áp công thức sai `n - i - 1` $\rightarrow$ `6 - 6 - 1 = -1`.
- **Kẹp chỉ số rồi áp đúng công thức**: Sau khi kẹp `i = min(max(i, 0), n)` $\rightarrow$ `i = 6`. Áp đúng công thức của `insert` (`n - i`) $\rightarrow$ `6 - 6 = 0`.

## 4. queue_cost: vì sao gấp đôi; công thức đóng

- **Vì sao mã hiện tại lớn gần gấp đôi kết quả đúng**: Mã hiện tại nhân `k * shift_cost("pop", n, 0)` (với `shift_cost` cũ là `n`), coi như lần lấy nào cũng dịch đủ `n` tham chiếu (`k * n`), trong khi thực tế sau mỗi lần `pop(0)` hàng ngắn đi 1 phần tử nên số dịch giảm dần: `(n - 1) + (n - 2) + ...` (và cũng không giới hạn số người phục vụ tối đa là `n`). Khi `k = n` lớn, `n^2` xấp xỉ gấp đôi `n(n - 1) / 2` (cụ thể với `n = 200.000`, `40.000.000.000` so với `19.999.900.000`, gấp khoảng `2.00001` lần).
- **Công thức đóng khi `k = n`** (với $n \ge 0$):
  $$\text{Tổng số tham chiếu dịch} = \sum_{t=0}^{n-1} (n - 1 - t) = \frac{n(n - 1)}{2}$$
  *(Trường hợp tổng quát phục vụ $m = \min(\max(k, 0), \max(n, 0))$ người từ hàng $n$ người: $\frac{m(2n - m - 1)}{2}$.)*

## 5. Hàng 200.000 người: pop(0) và đảo một lần rồi pop()

- **Phục vụ bằng `pop(0)` liên tiếp**:
  - Số tham chiếu phải dịch: $\frac{200.000 \times 199.999}{2} = 19.999.900.000$ (~20 tỷ tham chiếu).
  - Độ phức tạp thời gian: **$O(n^2)$**.
- **Đảo hàng một lần rồi phục vụ bằng `pop()`**:
  - Đảo danh sách một lần tốn khoảng $n$ thao tác/phép gán (hoặc $n/2$ lần hoán đổi), sau đó mỗi lần `pop()` lấy phần tử cuối tốn `0` tham chiếu dịch $\rightarrow$ tổng chỉ khoảng **$200.000$** bước (giảm gần $100.000$ lần so với `pop(0)`).
  - Độ phức tạp thời gian: **$O(n)$**.

## 6. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Sau khi sửa |
|---|---|---|
| `shift_cost("pop", 0, 0)` (list rỗng) | `ValueError("chỉ số không hợp lệ")` | `ValueError("chỉ số không hợp lệ")` |
| `shift_cost("pop", 6, -6)` (chỉ số `-n`) | `5` | `5` |
| `shift_cost("insert", 6, -99)` (`insert` chỉ số rất âm) | `6` | `6` |
| `queue_cost(5, 9)` (`k` lớn hơn `n`) | `10` (`4 + 3 + 2 + 1 + 0`) | `10` |
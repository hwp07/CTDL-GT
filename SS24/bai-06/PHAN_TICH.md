# Phân tích và thiết kế: điện tiêu thụ theo ngày EVN

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem chỉ số từng ngày | Chọn `1` (`str`) | Từng dòng `Ngày <d>: <kwh> kWh` và `Có <n> ngày, tổng <t> kWh` | Đọc `prefix[-1]` trực tiếp trong $O(1)$ |
| 2. Tổng điện trong khoảng ngày | Chọn `2`, nhập `first`, `last` (`str`, `1..n`) | `Ngày <a> đến <b>: <t> kWh` | - `first > last`: `Lỗi: Khoảng ngày không hợp lệ: <a> - <b>`<br>- Ngày ngoài `1..n` hoặc chữ: `Lỗi: Ngày phải là số nguyên từ 1 đến <n>` |
| 3. So với kỳ liền trước | Chọn `3`, nhập `first`, `last` (`str`, `1..n`) | `Ngày <a> đến <b>: <t> kWh, kỳ trước <p> kWh, chênh <+d/-d> kWh` | - Bẫy 1 (không đủ ngày kỳ trước): `Ngày <a> đến <b>: <t> kWh, chưa đủ dữ liệu kỳ trước`<br>- Bẫy 2 (chênh lệch): tăng `+31`, giảm `-1`, bằng nhau `+0` |
| 4. Kỳ dùng nhiều điện nhất | Chọn `4`, nhập `k` (`str`, `1..n`) | `Kỳ <k> ngày dùng nhiều nhất: ngày <s> đến <e>, <t> kWh` | - Bẫy 3: bằng nhau chọn kỳ sớm nhất<br>- Bẫy 4: `k = n` cho 1 kỳ `1..n`; `k` không hợp lệ ở hàm trả `None`, ở CLI báo `Lỗi: Số ngày phải là số nguyên từ 1 đến <n>`<br>- Bẫy 5: 300.000 ngày, `k = 100.000` xong trong < 2 giây |
| 5. Các kỳ vượt ngưỡng | Chọn `5`, nhập `k` (`1..n`), `limit` (`0..1000000`) | `Có <m> kỳ <k> ngày vượt <limit> kWh, bắt đầu từ ngày: <...>` | - Bẫy 3: vượt là `> limit` (bằng ngưỡng không tính); không có kỳ nào in `Không có kỳ <k> ngày nào vượt <limit> kWh`<br>- Ngưỡng sai: `Lỗi: Ngưỡng phải là số nguyên từ 0 đến 1000000` |
| 6. Thoát | Chọn `6` (`str`) | `Tạm biệt!` và kết thúc | Nhập ngoài `1..6`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.` |

## 2. Luồng chương trình

```plaintext
B1: Khởi tạo usage = make_usage(), prefix = build_prefix(usage) (dựng MỘT lần), days = len(usage).
B2: Lặp vô hạn:
    - In menu chính (1..6), đọc lựa chọn.
    - Nếu 1: in từng ngày và tổng prefix[-1].
    - Nếu 2: đọc (first, last) qua ask_range(days) -> usage_between(prefix, first, last) -> in kết quả.
    - Nếu 3: đọc (first, last) qua ask_range(days) -> compare_previous(prefix, first, last) -> in kết quả hoặc "chưa đủ dữ liệu kỳ trước".
    - Nếu 4: đọc k qua check_int -> peak_period(prefix, k) -> in kỳ nhiều nhất.
    - Nếu 5: đọc k và limit qua check_int -> periods_over(prefix, k, limit) -> in danh sách ngày hoặc "Không có kỳ ...".
    - Nếu 6: in "Tạm biệt!" và thoát vòng lặp.
    - Khác: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.".
    - Mọi ValueError đều được bắt và in "Lỗi: <thông báo>".
```

## 3. Mảng cộng dồn; công thức một kỳ và kỳ liền trước; chạy tay

### Bảng mảng cộng dồn của 20 ngày mẫu
`prefix[0] = 0`, `prefix[i] = prefix[i - 1] + usage[i - 1]` với `i = 1..20`:

| Ngày `i` | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `usage[i-1]` | — | 8 | 7 | 9 | 12 | 15 | 14 | 9 | 8 | 8 | 11 | 18 | 21 | 19 | 10 | 9 | 7 | 8 | 16 | 20 | 17 |
| `prefix[i]` | 0 | 8 | 15 | 24 | 36 | 51 | 65 | 74 | 82 | 90 | 101 | 119 | 140 | 159 | 169 | 178 | 185 | 193 | 209 | 229 | 246 |

### Công thức tổng một kỳ và kỳ liền trước
- **Tổng kỳ `[first, last]`** (tính từ 1, gồm cả hai đầu):
  $$\text{current} = \text{prefix}[\text{last}] - \text{prefix}[\text{first} - 1]$$
- **Kỳ liền trước** có cùng độ dài $\text{span} = \text{last} - \text{first} + 1$, kết thúc ở ngày $\text{first} - 1$ và bắt đầu ở ngày $\text{prev\_start} = \text{first} - \text{span}$:
  - **Điều kiện "đủ ngày"**: $\text{prev\_start} \ge 1$ (tương đương $\text{first} - \text{span} \ge 1$, hay $\text{first} - 1 \ge \text{span}$).
  - Khi đủ ngày, tổng kỳ trước là:
    $$\text{prev} = \text{prefix}[\text{first} - 1] - \text{prefix}[\text{prev\_start} - 1]$$

### Chạy tay ba kỳ ở Bẫy 1 và kỳ 11 đến 13
1. **Kỳ `4` đến `6`** (`span = 3`, `prev_start = 4 - 3 = 1 >= 1`, vừa đủ):
   - `current = prefix[6] - prefix[3] = 65 - 24 = 41`.
   - `prev = prefix[3] - prefix[0] = 24 - 0 = 24`.
   - Chênh lệch: `41 - 24 = +17` kWh → `(41, 24, 17)`.
2. **Kỳ `3` đến `5`** (`span = 3`, `prev_start = 3 - 3 = 0 < 1`, không đủ):
   - `current = prefix[5] - prefix[2] = 51 - 15 = 36`.
   - Cần ngày `0` nên trả `(36, None, None)`.
3. **Kỳ `1` đến `1`** (`span = 1`, `prev_start = 1 - 1 = 0 < 1`, không đủ):
   - `current = prefix[1] - prefix[0] = 8 - 0 = 8` → trả `(8, None, None)`.
4. **Kỳ `11` đến `13`** (`span = 3`, `prev_start = 11 - 3 = 8 >= 1`):
   - `current = prefix[13] - prefix[10] = 159 - 101 = 58`.
   - `prev = prefix[10] - prefix[7] = 101 - 74 = 27`.
   - Chênh lệch: `58 - 27 = +31` kWh → `(58, 27, 31)`.

## 4. Kỳ k ngày: hai ô, phạm vi của ngày bắt đầu, số kỳ

- Kỳ `k` ngày bắt đầu ở ngày `s` (từ 1) kéo dài từ ngày `s` đến ngày `s + k - 1`, nên tổng kWh tính bằng hiệu hai ô:
  $$\text{prefix}[s + k - 1] - \text{prefix}[s - 1]$$
- Với `n` ngày dữ liệu (`1 <= k <= n`), `s` chạy từ **`1` đến `n - k + 1`**.
- Tổng số kỳ là **`n - k + 1` kỳ**.

## 5. Cửa sổ trượt so với mảng cộng dồn; Big-O

- **So sánh hai cách làm chức năng 4 (`peak_period`)** với $n$ ngày, kỳ $k$ ngày:
  - **Cửa sổ trượt**: Tính tổng đầu mất $k - 1$ phép cộng; mỗi bước trượt mất 2 phép cộng/trừ (`+ usage[i] - usage[i - k]`), tổng $O(n)$ phép tính và chỉ tốn $O(1)$ bộ nhớ phụ nếu tìm max trực tiếp.
  - **Phép trừ trên mảng cộng dồn (`prefix`)**: Vì `prefix` đã dựng sẵn một lần ($n$ phép cộng), mỗi kỳ chỉ tốn **1 phép trừ** `prefix[s + k - 1] - prefix[s - 1]`, tổng cộng $n - k + 1$ phép trừ ($O(n - k + 1)$). Bộ nhớ phụ cho `prefix` là $O(n + 1)$, nhưng đổi lại mọi truy vấn khoảng (chức năng 2, 3, 4, 5) đều dùng chung `prefix` trong $O(1)$ mỗi truy vấn.

- **Bảng Big-O theo cách cũ và cách mới**:

| Chức năng | Cách cũ (cộng lại từng ngày) | Cách mới (`prefix` dựng 1 lần) |
|---|---|---|
| Dựng `prefix` | — | $O(n)$ (chỉ 1 lần) |
| 2. `usage_between` | $O(n)$ mỗi câu hỏi | $O(1)$ |
| 3. `compare_previous` | $O(n)$ mỗi câu hỏi | $O(1)$ |
| 4. `peak_period` | $O((n - k + 1) \cdot k) = O(n \cdot k)$ | $O(n - k + 1)$ |
| 5. `periods_over` | $O(n \cdot k)$ | $O(n - k + 1)$ |

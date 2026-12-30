# Phân tích và thiết kế: kỳ nghỉ k đêm rẻ nhất

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `window_totals` | `nightly: list[int]`, `k: int` | `list[int]` độ dài `len(nightly) - k + 1` chứa tổng từng kỳ nghỉ `k` đêm | - `k <= 0`: ném `ValueError("số đêm phải lớn hơn 0")`<br>- `k > len(nightly)` hoặc `nightly == []`: `[]`<br>- `k == 1`: trả bản sao của `nightly`; `k == n`: list 1 phần tử |
| `cheapest_stay` | `nightly: list[int]`, `k: int` | `(ngày nhận phòng, tổng giá)` (`tuple[int, int]`) | - Bằng giá (Bẫy 1): chọn ngày nhận phòng **sớm nhất**<br>- `k > len(nightly)` / rỗng: `None`<br>- `k <= 0`: ném `ValueError("số đêm phải lớn hơn 0")`<br>- `n = 365.000, k = 90.000`: xong trong < 2 giây |
| `stays_within` | `nightly: list[int]`, `k: int`, `budget: int` | `list[int]` các ngày nhận phòng tăng dần có tổng `<= budget` | - Không có kỳ nào `<= budget` hoặc `k > len(nightly)`: `[]`<br>- `k <= 0`: ném `ValueError("số đêm phải lớn hơn 0")` |
| `stay_report` | `nightly: list[int]`, `k: int`, `budget: int` | `list[str]` gồm 2 dòng: `<k> đêm rẻ nhất: nhận ngày <d>, tổng <t>` và `Vừa ngân sách <budget>: nhận ngày <...>` | - Không ngày nào vừa ngân sách: dòng 2 là `Vừa ngân sách <budget>: nhận ngày không có ngày nào`<br>- `k > len(nightly)`: `["<k> đêm: bảng giá chỉ có <n> đêm"]`<br>- `k <= 0`: ném `ValueError("số đêm phải lớn hơn 0")` |

## 2. Quy trình bốn bước

1. **Lời giải tính lại từ đầu (vét cạn)**: Với mỗi ngày nhận phòng `d` từ `0` đến `n - k`, tính lại `sum(nightly[d : d + k])` gồm `k - 1` phép cộng.
2. **Phần việc lặp thừa**: Hai kỳ nghỉ liền nhau `[d .. d + k - 1]` và `[d + 1 .. d + k]` dùng chung tới `k - 1` đêm từ `d + 1` đến `d + k - 1`. Cách tính lại cộng lại toàn bộ `k - 1` đêm này ở mỗi bước.
3. **Kỹ thuật bỏ phần lặp (cửa sổ trượt kích thước cố định)**: Chỉ tính tổng `k` đêm đầu tiên một lần. Khi trượt từ ngày `d - 1` sang ngày `d` (ứng với đêm mới `i = d + k - 1`), cập nhật `total += nightly[i] - nightly[i - k]`.
4. **Cách đối chiếu**: So sánh kết quả của `window_totals`, `stays_within`, `cheapest_stay` với hàm vét cạn `[sum(a[i:i + k]) for i in range(len(a) - k + 1)]` trên nhiều bộ dữ liệu nhỏ ngẫu nhiên (kể cả rỗng, `k = 1`, `k > n`, nhiều giá trùng nhau).

## 3. Giải thuật window_totals và lưu đồ

- **B1**: Nếu `k <= 0`, ném `ValueError("số đêm phải lớn hơn 0")`.
- **B2**: Nếu `k > len(nightly)`, trả về `[]`.
- **B3**: Tính tổng cửa sổ đầu tiên `total = sum(nightly[:k])`, khởi tạo `totals = [total]`.
- **B4**: Với `i` chạy từ `k` đến `len(nightly) - 1`:
  - Cập nhật `total += nightly[i] - nightly[i - k]`.
  - Thêm `total` vào `totals`.
- **B5**: Trả về `totals`.

```mermaid
flowchart TD
    A["B1: k <= 0?"] -- "Có" --> B["Ném ValueError('số đêm phải lớn hơn 0')"]
    A -- "Không" --> C["B2: k > len(nightly)?"]
    C -- "Có" --> D["Trả về []"]
    C -- "Không" --> E["B3: total = sum(nightly[:k]); totals = [total]"]
    E --> F["B4: i từ k đến len(nightly) - 1"]
    F --> G["total += nightly[i] - nightly[i - k]; totals.append(total)"]
    G --> F
    F -- "Hết vòng lặp" --> H["B5: Trả về totals"]
```

## 4. Chạy tay k = 3

Với `nightly = [800, 800, 950, 1200, 1200, 800, 750, 750, 800, 950, 1300, 1300, 850, 700]`, tổng đầu (ngày nhận phòng `0`, đêm `0..2`): `800 + 800 + 950 = 2550`.

6 lần trượt đầu (`i = 3..8`):

| i | Thêm nightly[i] | Bớt nightly[i - 3] | Tổng mới | Ngày nhận phòng |
|---|---|---|---|---|
| 3 | `1200` | `800` | `2950` | `1` |
| 4 | `1200` | `800` | `3350` | `2` |
| 5 | `800` | `950` | `3200` | `3` |
| 6 | `750` | `1200` | `2750` | `4` |
| 7 | `750` | `1200` | `2300` | `5` |
| 8 | `800` | `800` | `2300` | `6` |

## 5. Bộ dữ liệu thử

| Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| `cheapest_stay([500, 300, 300, 500, 300, 300], 2)` (Bẫy 1: bằng giá) | `(1, 600)` | `(1, 600)` |
| `stay_report(NIGHTLY, 15, 9999)` & `window_totals([], 2)` (Bẫy 2: `k > n` & rỗng) | `["15 đêm: bảng giá chỉ có 14 đêm"]` & `[]` | `["15 đêm: bảng giá chỉ có 14 đêm"]` & `[]` |
| `window_totals(NIGHTLY, 0)` & `cheapest_stay(NIGHTLY, -1)` (Bẫy 3: `k <= 0`) | `ValueError("số đêm phải lớn hơn 0")` | `ValueError("số đêm phải lớn hơn 0")` |
| `window_totals(NIGHTLY, 1)` & `stay_report(NIGHTLY, 14, 14000)` (Bẫy 4: `k = 1` & `k = n`) | `NIGHTLY` & `["14 đêm rẻ nhất: nhận ngày 0, tổng 13150", "Vừa ngân sách 14000: nhận ngày 0"]` | Khớp hoàn toàn |
| `stay_report(NIGHTLY, 3, 2000)` (không có ngày vừa ngân sách) | `["3 đêm rẻ nhất: nhận ngày 5, tổng 2300", "Vừa ngân sách 2000: nhận ngày không có ngày nào"]` | Khớp hoàn toàn |
| `cheapest_stay` với `n = 365.000, k = 90.000` (Bẫy 5: dữ liệu lớn) | Xong trong < 2 giây | Đạt (toàn bộ 6 test `pytest -q` chạy trong 0.20 giây) |

## 6. Độ phức tạp, số phép cộng

- **Cách tính lại từ đầu**: $O((n - k + 1) \cdot k) = O(n \cdot k)$ thời gian.
  - Số phép cộng với $n = 365\,000$, $k = 90\,000$:
    $$(365\,000 - 90\,000 + 1) \times (90\,000 - 1) = 275\,001 \times 89\,999 \approx 2{,}475 \times 10^{10} \text{ phép cộng}.$$
- **Cửa sổ trượt**: $O(n)$ thời gian (tính cửa sổ đầu $O(k)$ và trượt $n - k$ bước mỗi bước $O(1)$), $O(n - k + 1)$ bộ nhớ phụ cho `totals`.
  - Số phép cộng/trừ với $n = 365\,000$, $k = 90\,000$:
    - Cửa sổ đầu: $k - 1 = 89\,999$ phép cộng.
    - Trượt $n - k = 275\,000$ bước, mỗi bước 1 phép cộng và 1 phép trừ: $2 \times 275\,000 = 550\,000$ phép toán (tổng cộng $639\,999$ phép cộng/trừ, nhanh hơn khoảng $38\,670$ lần).

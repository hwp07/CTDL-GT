# Phân tích và thiết kế: bộ sắp xếp kết quả tìm chuyến

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `merge_sort_by(items, key)` | `items`: `list` phần tử bất kỳ; `key`: `callable` nhận phần tử trả khóa so sánh | `list` mới gồm các phần tử của `items` xếp tăng theo `key(x)`, ổn định, không sửa `items` | - Bằng nhau: giữ thứ tự ban đầu.<br>- Không sửa dữ liệu: luôn tạo `list` mới.<br>- Rỗng `[]` → `[]` (list mới); 1 phần tử `[x]` → `[x]` (list mới).<br>- 20.000 phần tử: chạy < 2s. |
| `sort_trips(trips, criterion)` | `trips`: `list` tuple `(str, str, int/float, float)`; `criterion`: `str` | `list` mới các tuple chuyến xếp tăng (`giá tăng`, `giờ sớm`) hoặc giảm (`đánh giá cao`) | - Tiêu chí khác kiểu (`"  Giờ Sớm "`): chuẩn hóa thành `"giờ sớm"` và xếp bình thường.<br>- Tiêu chí sai (`" Rẻ "`): chuỗi `"Tiêu chí không hợp lệ: rẻ"`.<br>- Bằng nhau / không sửa gốc / rỗng / 1 chuyến / 20.000 chuyến: kế thừa từ `merge_sort_by`. |
| `summary(trips, criterion)` | `trips`: `list` tuple chuyến; `criterion`: `str` | `str` dạng `"<tiêu chí đã chuẩn hóa>: <mã1>, <mã2>, ..."` | - Tiêu chí khác kiểu: in tên đã chuẩn hóa.<br>- Tiêu chí sai: `"Tiêu chí không hợp lệ: <tiêu chí chuẩn hóa>"`.<br>- `trips` rỗng (tiêu chí hợp lệ): `"Không có chuyến"`. |

## 2. Giải thuật merge_sort_by và lưu đồ

### Các bước giải thuật
- **B1 (Tạo cặp khóa)**: Tạo list `pairs = [(key(item), item) for item in items]` để tính `key` đúng 1 lần cho mỗi phần tử và không làm thay đổi `items`.
- **B2 (Điều kiện dừng)**: Trong hàm đệ quy `_merge_sort_pairs(pairs)`, nếu `len(pairs) <= 1` thì trả về bản sao `list(pairs)`.
- **B3 (Chia)**: Tính `mid = len(pairs) // 2`, gọi đệ quy sắp xếp nửa trái `left = _merge_sort_pairs(pairs[:mid])` và nửa phải `right = _merge_sort_pairs(pairs[mid:])`.
- **B4 (Trộn ổn định `_merge(left, right)`)**: Dùng hai chỉ số `i = 0, j = 0`, lặp khi `i < len(left)` và `j < len(right)`:
  - Nếu `left[i][0] <= right[j][0]`, thêm `left[i]` vào `merged`, tăng `i`.
  - Ngược lại, thêm `right[j]` vào `merged`, tăng `j`.
  - Sau vòng lặp, nối phần còn lại của `left[i:]` và `right[j:]` vào `merged` rồi trả về `merged`.
- **B5 (Trả kết quả)**: Trích xuất lại phần tử gốc `[item for _, item in sorted_pairs]` thành list mới.

### Lưu đồ

```mermaid
flowchart TD
    A["B1: Nhận items, key -> tạo pairs = [(key(x), x)]"] --> B{"len(pairs) <= 1?"}
    B -- "Có" --> C["Trả về list(pairs)"]
    B -- "Không" --> D["B3: Chia mid = len(pairs) // 2"]
    D --> E["Đệ quy left = merge_sort(pairs[:mid])"]
    D --> F["Đệ quy right = merge_sort(pairs[mid:])"]
    E --> G["B4: Trộn left và right (so left[i][0] <= right[j][0])"]
    F --> G
    G --> H["Nối phần dư left[i:] và right[j:]"]
    H --> I["B5: Trả về [item for _, item in sorted_pairs]"]
```

- **Dòng bảo đảm tính ổn định**: Dòng `if left[i][0] <= right[j][0]:` trong `_merge`. Nhờ dùng `<=` thay vì `<`, khi hai phần tử có khóa bằng nhau, phần tử ở nửa trái (xuất hiện trước trong `items` gốc) luôn được lấy trước, bảo toàn thứ tự mở bán.

## 3. Chiều giảm mà vẫn ổn định

Xét ba chuyến cùng điểm `4.6` theo thứ tự mở bán: `FT105 (4.6)`, `FT103 (4.6)`, `FT110 (4.6)`.

- **Cách 1 — Xếp tăng rồi đảo ngược list**:
  1. Xếp tăng theo điểm: `[FT105 (4.6), FT103 (4.6), FT110 (4.6)]` (các chuyến khác có điểm cao hơn nằm sau).
  2. Đảo ngược toàn bộ list: `[FT110 (4.6), FT103 (4.6), FT105 (4.6)]`.
  → **Sai quy định**: thứ tự mở bán bị lật ngược (`FT110` lên trước `FT105`).
- **Cách 2 — Đổi dấu khóa (`key = lambda trip: -trip[col]`)**:
  1. Khóa của cả ba chuyến đều là `-4.6`.
  2. `merge_sort_by` xếp tăng theo khóa âm: các chuyến điểm `4.9` (`-4.9`) và `4.8` (`-4.8`) đứng trước nhóm `-4.6`.
  3. Trong nhóm `-4.6`, vì `-4.6 <= -4.6` luôn đúng nên `_merge` lấy nửa trái trước → kết quả giữ nguyên `FT105`, `FT103`, `FT110`.
  → **Đúng quy định**: vừa xếp giảm dần theo điểm, vừa giữ nguyên thứ tự mở bán khi bằng điểm.

## 4. Cây chia và các lần trộn (giá tăng)

Dữ liệu: `[FT105(290), FT101(250), FT108(290), FT103(250), FT102(310), FT110(275)]`

```plaintext
[FT105(290), FT101(250), FT108(290), FT103(250), FT102(310), FT110(275)]
                         /                                \
    [FT105(290), FT101(250), FT108(290)]      [FT103(250), FT102(310), FT110(275)]
           /                \                        /                \
    [FT105(290)]    [FT101(250), FT108(290)]  [FT103(250)]    [FT102(310), FT110(275)]
                         /          \                              /          \
                  [FT101(250)]  [FT108(290)]                [FT102(310)]  [FT110(275)]
```

Các lần trộn (từ dưới lên):
1. Trộn `[FT101(250)]` và `[FT108(290)]` → `[FT101(250), FT108(290)]`
2. Trộn `[FT105(290)]` và `[FT101(250), FT108(290)]` → `[FT101(250), FT105(290), FT108(290)]` (khi `290 <= 290`, lấy `FT105` bên trái trước)
3. Trộn `[FT102(310)]` và `[FT110(275)]` → `[FT110(275), FT102(310)]`
4. Trộn `[FT103(250)]` và `[FT110(275), FT102(310)]` → `[FT103(250), FT110(275), FT102(310)]`
5. Trộn cuối `[FT101(250), FT105(290), FT108(290)]` và `[FT103(250), FT110(275), FT102(310)]` → `[FT101(250), FT103(250), FT110(275), FT105(290), FT108(290), FT102(310)]` (khi `250 <= 250`, lấy `FT101` bên trái trước).

## 5. Bộ dữ liệu thử

| Bẫy | Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|---|
| Bẫy 1: Tiêu chí khác kiểu | `summary(TRIPS, "  Giờ Sớm ")` | `giờ sớm: FT101, FT108, FT102, FT103, FT110, FT105` | `giờ sớm: FT101, FT108, FT102, FT103, FT110, FT105` |
| Bẫy 1: Tiêu chí sai | `summary(TRIPS, " Rẻ ")` | `Tiêu chí không hợp lệ: rẻ` | `Tiêu chí không hợp lệ: rẻ` |
| Bẫy 2: Bằng nhau giữ thứ tự mở bán (giảm dần) | `summary(TRIPS, "đánh giá cao")` | `đánh giá cao: FT108, FT101, FT102, FT105, FT103, FT110` | `đánh giá cao: FT108, FT101, FT102, FT105, FT103, FT110` |
| Bẫy 3: Không sửa dữ liệu gốc | `ranked = sort_trips(trips_copy, "giá tăng")` | `trips_copy == TRIPS`, `ranked is not trips_copy`, thứ tự `['FT101', 'FT103', 'FT110', 'FT105', 'FT108', 'FT102']` | `True`, `True`, `['FT101', 'FT103', 'FT110', 'FT105', 'FT108', 'FT102']` |
| Bẫy 4: Rỗng và một chuyến | `summary([], "giá tăng")` và `sort_trips([TRIPS[0]], "đánh giá cao")` | `Không có chuyến` và `[('FT105', '13:00', 290, 4.6)]` | `Không có chuyến` và `[('FT105', '13:00', 290, 4.6)]` |
| Bẫy 5: Dữ liệu lớn 20.000 chuyến | `sort_trips(big_20000, "giá tăng")` | 20.000 chuyến, thời gian < 2 giây | 20.000 chuyến, `0.083s` |

## 6. Độ phức tạp

- **Thời gian**: $O(n \log n)$ trong mọi trường hợp (tốt nhất, trung bình, xấu nhất), do cây chia luôn có chiều sâu $\lceil \log_2 n \rceil$ và mỗi tầng trộn tốn $O(n)$.
- **Bộ nhớ phụ**: $O(n)$ (tạo list `pairs`, các mảng con `left`/`right` khi chia và `merged` khi trộn).
- **Ước lượng với $n = 20.000$**:
  - **Merge sort**: $\log_2(20.000) \approx 14{,}29$, số phép so sánh cỡ $n \log_2 n \approx 286.000$ phép (tối đa khoảng $267.000$ phép).
  - **Insertion sort (trường hợp xấu nhất)**: $\frac{n(n - 1)}{2} = \frac{20.000 \times 19.999}{2} \approx 200.000.000$ (200 triệu phép so sánh), nhiều gấp khoảng 700 lần so với Merge sort.

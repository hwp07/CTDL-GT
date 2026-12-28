# Phân tích lỗi: máy gom đơn đứng yên khi tra mã tuyến

## 1. Chạy tay find_route(routes, "TD-11"), giới hạn 5 vòng

Với `routes = ["BT-02", "Q1-01", "Q1-07", "Q3-02", "TD-05", "TD-11"]` (6 phần tử, chỉ số `0..5`):

| Vòng | lo | hi | mid | routes[mid] | Quyết định | Độ dài đoạn (`hi - lo + 1`) |
|---|---|---|---|---|---|---|
| 1 | 0 | 5 | 2 | `"Q1-07"` | `"Q1-07" < "TD-11"` → `lo = mid = 2` | 6 → 4 |
| 2 | 2 | 5 | 3 | `"Q3-02"` | `"Q3-02" < "TD-11"` → `lo = mid = 3` | 4 → 3 |
| 3 | 3 | 5 | 4 | `"TD-05"` | `"TD-05" < "TD-11"` → `lo = mid = 4` | 3 → 2 |
| 4 | 4 | 5 | 4 | `"TD-05"` | `"TD-05" < "TD-11"` → `lo = mid = 4` | 2 → 2 (không giảm) |
| 5 | 4 | 5 | 4 | `"TD-05"` | `"TD-05" < "TD-11"` → `lo = mid = 4` | 2 → 2 (lặp vô hạn) |

## 2. Câu hỏi soát lỗi trả lời "không"

- **Câu hỏi soát lỗi số 3**: *"Đoạn từ `lo` đến `hi` có **ngắn đi ít nhất một phần tử** sau mỗi vòng chưa tìm thấy không?"* → Trả lời **"Không"**.
- **Từ vòng nào**: Bắt đầu từ **vòng 4**, khi đoạn chỉ còn 2 phần tử (`lo = 4`, `hi = 5`), phép chia lấy phần nguyên cho `mid = (4 + 5) // 2 = 4 == lo`.
- **Dòng lệnh gây ra**: `lo = mid` (dòng 10 trong `gom_tuyen.py`). Vì `routes[mid]` đã được kiểm tra và khác `route`, phải loại bỏ `mid` bằng `lo = mid + 1`.

## 3. Lỗi thứ hai (tra AA-00)

Chỉ sửa `lo = mid + 1` ở câu 2, giữ nguyên `hi = mid`, chạy tay `find_route(routes, "AA-00")`:

| Vòng | lo | hi | mid | routes[mid] | Quyết định | Độ dài đoạn (`hi - lo + 1`) |
|---|---|---|---|---|---|---|
| 1 | 0 | 5 | 2 | `"Q1-07"` | `"Q1-07" > "AA-00"` → `hi = mid = 2` | 6 → 3 |
| 2 | 0 | 2 | 1 | `"Q1-01"` | `"Q1-01" > "AA-00"` → `hi = mid = 1` | 3 → 2 |
| 3 | 0 | 1 | 0 | `"BT-02"` | `"BT-02" > "AA-00"` → `hi = mid = 0` | 2 → 1 |
| 4 | 0 | 0 | 0 | `"BT-02"` | `"BT-02" > "AA-00"` → `hi = mid = 0` | 1 → 1 (không giảm) |
| 5 | 0 | 0 | 0 | `"BT-02"` | `"BT-02" > "AA-00"` → `hi = mid = 0` | 1 → 1 (lặp vô hạn) |

- **Hàm có dừng không?**: **Không dừng** (treo vô hạn khi đoạn còn 1 phần tử `lo = hi = 0`).
- **Dòng lỗi thứ hai**: `hi = mid` (dòng 12 trong `gom_tuyen.py`), phải sửa thành `hi = mid - 1`.

## 4. Vì sao Q1-07, BT-02, Q1-01 không bị treo

Cả ba mã đều có trong `routes` và được `mid` rơi trúng trước khi đoạn bị kẹt ở kích thước 2 (nhánh phải `lo = mid`) hoặc kích thước 1 (nhánh trái `hi = mid`):
- `"Q1-07"` (chỉ số 2): ở vòng 1, `mid = (0 + 5) // 2 = 2`, khớp ngay `routes[2] == "Q1-07"` và trả về `2`.
- `"BT-02"` (chỉ số 0): vòng 1 (`mid = 2`) → `hi = 2`; vòng 2 (`mid = 1`) → `hi = 1`; vòng 3 (`lo = 0, hi = 1, mid = 0`) → khớp `routes[0] == "BT-02"` và trả về `0` trước khi rơi vào trạng thái `lo = hi = 0`.
- `"Q1-01"` (chỉ số 1): vòng 1 (`mid = 2`) → `hi = 2`; vòng 2 (`lo = 0, hi = 2, mid = 1`) → khớp `routes[1] == "Q1-01"` và trả về `1`.

## 5. Vì sao hàm sau khi sửa luôn dừng

Ở mỗi vòng lặp khi điều kiện `lo <= hi` còn đúng, độ dài đoạn tìm kiếm là `L = hi - lo + 1 >= 1`, và chỉ số giữa luôn thỏa `lo <= mid <= hi`. Nếu `routes[mid] != route`:
- Khi `routes[mid] < route`, ta cập nhật `lo' = mid + 1` và giữ `hi' = hi`. Độ dài đoạn mới là `L' = hi - (mid + 1) + 1 = hi - mid <= hi - lo = L - 1`.
- Khi `routes[mid] > route`, ta giữ `lo' = lo` và cập nhật `hi' = mid - 1`. Độ dài đoạn mới là `L' = (mid - 1) - lo + 1 = mid - lo <= hi - lo = L - 1`.

Như vậy sau mỗi vòng chưa tìm thấy, độ dài đoạn `hi - lo + 1` giảm ít nhất 1 đơn vị. Vì độ dài ban đầu `len(routes)` là số nguyên không âm hữu hạn, sau hữu hạn vòng hàm chắc chắn hoặc tìm thấy `route` và `return mid`, hoặc thu hẹp đoạn về rỗng (`lo > hi`) để thoát vòng lặp và trả về `None`.

## 6. Số vòng nhiều nhất với 500 tuyến

Với 500 tuyến, hàm cần nhiều nhất **9 vòng**.

**Giải thích**: Mỗi vòng chưa tìm thấy thu hẹp đoạn từ $n$ phần tử xuống tối đa $\lfloor n / 2 \rfloor$ phần tử. Với $n = 500$:
- Sau tối đa 8 vòng, số phần tử còn lại nhiều nhất là $\lfloor 500 / 2^8 \rfloor = \lfloor 500 / 256 \rfloor = 1$.
- Cần thêm tối đa 1 vòng thứ 9 để kiểm tra phần tử cuối cùng đó (tổng cộng $\lfloor \log_2 500 \rfloor + 1 = 8 + 1 = 9$ vòng, tương ứng $2^8 = 256 < 500 < 512 = 2^9$).

## 7. Độ phức tạp

- **Độ phức tạp thời gian**: $O(\log n)$ với $n = \text{len(routes)}$ (trường hợp tốt nhất $O(1)$ nếu trúng ngay ở giữa; trường hợp xấu nhất và trung bình $O(\log n)$ do mỗi vòng giảm ít nhất một nửa số phần tử).
- **Độ phức tạp bộ nhớ phụ**: $O(1)$ vì chỉ sử dụng một số lượng hằng số các biến (`lo`, `hi`, `mid`).

## 8. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Kết quả sau khi sửa |
|---|---|---|
| `find_route([], "Q1-01")` (list rỗng) | `None` | `None` |
| `find_route(["Q1-01"], "AA-00")` (1 tuyến, nhỏ hơn) | `None` | `None` |
| `find_route(["Q1-01"], "ZZ-99")` (1 tuyến, lớn hơn) | `None` | `None` |
| `find_route(["Q1-01", "Q1-07"], "Q1-01")` / `find_route(["Q1-01", "Q1-07"], "Q1-07")` (2 tuyến, tìm từng tuyến) | `0` / `1` | `0` / `1` |
| `find_route(["BT-02", "Q1-01", "Q1-07", "Q3-02", "TD-05", "TD-11"], "BT-02")` (tuyến đầu) | `0` | `0` |
| `find_route(["BT-02", "Q1-01", "Q1-07", "Q3-02", "TD-05", "TD-11"], "TD-11")` (tuyến cuối) | `5` | `5` |
| `find_route(["BT-02", "Q1-01", "Q1-07", "Q3-02", "TD-05", "TD-11"], "Q2-04")` (mã không có) | `None` | `None` |

# Phân tích và thiết kế: sổ tài xế

## 1. Input / Output

| Hàm / phương thức | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `is_valid_code` | `code: str` | `bool`: `True` nếu sau khi chuẩn hóa có dạng `"TX"` + 4 hoặc 5 chữ số ASCII | `False` với chuỗi rỗng `""`, `"TX"`, `"TX123"`, `"TX123456"`, `"TX12a4"`, `"AB1234"` (bẫy 3); vẫn trả `True` cho `" tx1002 "`, `"Tx1002"` (bẫy 1) |
| `register` | `code: str`, `name: str` | `str`: `"Đã đăng ký <MÃ>: <name>"` (trạng thái mặc định `"Nghỉ"`) | Mã sai dạng → `"Mã không hợp lệ: <MÃ>"` (bẫy 3); mã trùng (kể cả viết khác kiểu) → `"Mã đã tồn tại: <MÃ>"`, giữ nguyên tên cũ (bẫy 1, 2) |
| `set_status` | `code: str`, `status: str` | `str`: `"<MÃ>: <status>"` (cập nhật bộ đếm nếu đổi vào/ra khỏi `"Sẵn sàng"`) | Trạng thái sai → `"Trạng thái không hợp lệ: <status>"` (kiểm tra trước khi tra mã, không đổi bộ đếm); không có mã → `"Không có tài xế <MÃ>"` (không đổi bộ đếm); đặt trùng `"Sẵn sàng"` không tăng bộ đếm (bẫy 1, 4) |
| `lookup` | `code: str` | `str`: `"<MÃ> \| <tên> \| <trạng thái>"` | Không tìm thấy → `"Không có tài xế <MÃ>"` (mã đã chuẩn hóa, bẫy 1) |
| `count_available` | Không có | `int`: số tài xế hiện đang ở trạng thái `"Sẵn sàng"` | Không bị ảnh hưởng bởi lệnh lỗi hay đặt trùng trạng thái; luôn trả giá trị nguyên $\ge 0$ trong $O(1)$ (bẫy 4, 5) |

## 2. Chạy tay set_status của kịch bản

Trước lệnh `set_status` đầu tiên: `TX1001` = `"Nghỉ"`, `TX1002` = `"Nghỉ"`, bộ đếm = `0`.

| Lệnh | Trạng thái TX1001 | Trạng thái TX1002 | Bộ đếm |
|---|---|---|---|
| `set_status("TX1001", "Sẵn sàng")` | `Sẵn sàng` | `Nghỉ` | `1` |
| `set_status("tx1002", "Sẵn sàng")` | `Sẵn sàng` | `Sẵn sàng` | `2` |
| `set_status("TX1002", "Đang chở khách")` | `Sẵn sàng` | `Đang chở khách` | `1` |
| `set_status("TX1001", "Sẵn sàng")` | `Sẵn sàng` | `Đang chở khách` | `1` |
| `set_status("TX9999", "Nghỉ")` | `Sẵn sàng` | `Đang chở khách` | `1` |
| `set_status("TX1001", "Bay")` | `Sẵn sàng` | `Đang chở khách` | `1` |

## 3. Giá trị lưu trong HashTable

- Giá trị lưu cho mỗi mã tài xế là một **list gồm 2 phần tử**: `[name, status]` (ví dụ `["Nguyễn Văn An", "Nghỉ"]`).
- Vì `list` là kiểu dữ liệu mutable (có thể sửa tại chỗ), khi `set_status` lấy được tham chiếu `info = self._table.get(norm_code)`, hàm chỉ cần gán trực tiếp `info[1] = status` để thay đổi trạng thái mà **không cần gọi `self._table.put()` lại**.
- Minh họa bảng băm ban đầu (`_capacity = 8`) sau khi đăng ký `TX1001` và `TX1002`:
  - Theo hàm băm có sẵn `_index(key)` (`h = h * 31 + ord(ch)` rồi `% 8`):
    - `_index("TX1001") = 4`
    - `_index("TX1002") = 5`
  - Cấu trúc hai ô (bucket) chứa dữ liệu:
    ```plaintext
    _buckets[4] -> [ ["TX1001", ["Nguyễn Văn An", "Nghỉ"]] ]
    _buckets[5] -> [ ["TX1002", ["Trần Thị Bình", "Nghỉ"]] ]
    ```

## 4. Vì sao count_available là O(1)

- `DriverRegistry` duy trì thêm biến đếm `self._available_count` (khởi tạo `= 0`). Mỗi lần `set_status` thực sự thay đổi trạng thái tài xế:
  - Chuyển từ `"Sẵn sàng"` sang trạng thái khác → `self._available_count -= 1`.
  - Chuyển từ trạng thái khác sang `"Sẵn sàng"` → `self._available_count += 1`.
  - Khi gọi `count_available()`, chỉ cần `return self._available_count` (chi phí $O(1)$).
- Nếu không dùng bộ đếm mà phải **duyệt cả bảng** cho $n = 100.000$ tài xế (khi hệ số tải $\le 0.75$, số ô `_capacity` lên tới $262.144$):
  - Mỗi lần gọi `count_available()` phải duyệt khoảng $100.000$ cặp `[key, value]` (cộng thêm duyệt các ô rỗng).
  - Với $100.000$ lần gọi liên tiếp, tổng số phép so sánh/duyệt là khoảng $100.000 \times 100.000 = 10^{10}$ (10 tỷ phép toán), chắc chắn vượt xa giới hạn 3 giây.

## 5. Kiểm tra mã đã tồn tại

- Trong `register`, ta kiểm tra mã đã tồn tại bằng cách gọi `self._table.get(norm_code) is not None`.
- Nhờ `HashTable` dùng bảng băm chaining và tự nhân đôi số ô khi `load_factor() > 0.75`, độ dài trung bình mỗi bucket luôn là hằng số, nên chi phí tra cứu trung bình là **$O(1)$**.
- **Vì sao phải chuẩn hóa trước khi kiểm tra**: nếu không gọi `normalize(code)` trước, các chuỗi như `" tx1002 "`, `"Tx1002"` và `"TX1002"` sẽ cho ra giá trị băm và khóa khác nhau, dẫn đến việc kiểm tra trùng bị sót (một tài xế bị đăng ký nhiều lần) hoặc `lookup`/`set_status` báo không tìm thấy dù tài xế đã có trong sổ.

## 6. Bộ dữ liệu thử

| Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| Bẫy 1: `register(" tx1002 ", "Bình")` rồi `lookup("Tx1002")` | `"Đã đăng ký TX1002: Bình"` / `"TX1002 \| Bình \| Nghỉ"` | Khớp |
| Bẫy 2: đã có `"TX1001"` (`"An"`), gọi `register("tx1001", "Cường")` | `"Mã đã tồn tại: TX1001"`, tra cứu vẫn là `"An"` | Khớp |
| Bẫy 3: `register(bad, "X")` với `bad` trong `("", "TX", "TX123", "TX123456", "TX12a4", "AB1234")` | `"Mã không hợp lệ: " + bad.strip().upper()` | Khớp |
| Bẫy 4: đặt `"TX1001"` `"Sẵn sàng"` 2 lần, `"TX1002"` `"Sẵn sàng"` → `"Đang chở khách"`, gọi `set_status("TX9999", "Nghỉ")` và `set_status("TX1001", "Bay")` | `count_available() == 1`; báo `"Không có tài xế TX9999"` và `"Trạng thái không hợp lệ: Bay"` | Khớp |
| Kiểm tra trạng thái trước mã: `set_status("TX9999", "Bay")` | `"Trạng thái không hợp lệ: Bay"` | Khớp |
| Bẫy 5: đăng ký 100.000 tài xế (`TX00000`–`TX99999`), đổi nửa số lượng sang `"Sẵn sàng"`, gọi `count_available()` 100.000 lần | `count_available() == 50000`, tổng `== 5000000000`, `lookup("TX54321") == "TX54321 \| Tài xế \| Sẵn sàng"` | Khớp (chạy xong toàn bộ 6 test) |

## 7. Độ phức tạp

Với $n$ là số tài xế đã đăng ký (chiều dài mã tài xế $L \le 7$ là hằng số):

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| `normalize` | $O(L) = O(1)$ | $O(L) = O(1)$ |
| `is_valid_code` | $O(L) = O(1)$ | $O(L) = O(1)$ |
| `register` | Trung bình $O(1)$ amortized (tra cứu `get` $O(1)$, `put` $O(1)$ amortized; trường hợp xấu nhất khi resize là $O(n)$) | $O(1)$ mỗi lần thêm (bảng băm dùng tổng $O(n)$ bộ nhớ) |
| `set_status` | Trung bình $O(1)$ (kiểm tra `STATUSES` cố định 3 phần tử + `get` $O(1)$ + sửa list và `_available_count` tại chỗ $O(1)$) | $O(1)$ |
| `lookup` | Trung bình $O(1)$ (gọi `get` $O(1)$) | $O(1)$ |
| `count_available` | $O(1)$ (trả thẳng biến đếm `_available_count`) | $O(1)$ |

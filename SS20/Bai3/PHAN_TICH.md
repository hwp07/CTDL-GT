# Phân tích và thiết kế: lịch suất chiếu CGV

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem lịch theo tiêu chí | Lựa chọn menu `1` (`str`), tiêu chí `1` / `2` / `3` (`str`, bỏ khoảng trắng hai đầu) | Danh sách các suất chiếu theo định dạng `k. <mã> | <giờ> | P<phòng> | <phim> | <ghế> ghế` | Tiêu chí không phải `1`, `2`, `3`: `Lỗi: Tiêu chí phải là 1, 2 hoặc 3`. Cùng ghế trống (42 ghế): xếp tăng dần theo giờ rồi phòng (`S03` -> `S06` -> `S01`). Cùng giờ: xếp tăng dần theo phòng. Lịch gốc không bị thay đổi. |
| 2. Đặt vé | Lựa chọn menu `2` (`str`), mã suất (`str`, không phân biệt hoa thường), số vé (`str`, chuyển sang `int`) | `Đã đặt vé suất <mã>, còn <n> ghế` | Không tìm thấy mã: `Lỗi: Không có suất <mã>`. Suất còn 0 ghế: `Lỗi: Suất <mã> đã hết vé`. Số vé không phải số nguyên hoặc ngoài `[1, ghế trống]`: `Lỗi: Số vé phải từ 1 đến <ghế trống>`. |
| 3. Xem suất còn vé | Lựa chọn menu `3` (`str`) | Danh sách các suất có `ghế trống > 0`, sắp xếp theo tiêu chí 1 | Các suất có `0` ghế (bao gồm suất vừa đặt hết vé về `0`) bị lọc bỏ khỏi kết quả. |
| 4. Thoát | Lựa chọn menu `4` (`str`) | `Tạm biệt!` và kết thúc vòng lặp | Nhập lựa chọn ngoài `1-4`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

## 2. Luồng chương trình

1. Khởi tạo danh sách suất chiếu mẫu `shows = make_shows()`.
2. Lặp vô hạn:
   - Hiển thị menu chính (`show_menu()`).
   - Đọc lựa chọn `choice` (loại bỏ khoảng trắng hai đầu).
   - Nếu `choice == "1"`: in menu phụ 3 tiêu chí, đọc `criterion`, gọi `sort_shows(shows, criterion)` và in kết quả bằng `show_rows()`; nếu có `ValueError` thì in `Lỗi: <thông báo>`.
   - Nếu `choice == "2"`: đọc `code` và `seats_text`, gọi `book(shows, code, seats_text)` và in `Đã đặt vé suất <mã>, còn <n> ghế`; nếu có `ValueError` thì in `Lỗi: <thông báo>`.
   - Nếu `choice == "3"`: gọi `still_open(shows)` và in kết quả bằng `show_rows()`.
   - Nếu `choice == "4"`: in `Tạm biệt!` và thoát vòng lặp (`break`).
   - Ngược lại: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.`.

## 3. Khóa tuple của ba tiêu chí, chạy tay tiêu chí 2

- **Khóa tuple của 3 tiêu chí** (mỗi phần tử suất có dạng `[mã, phim, giờ, phòng, ghế_trống]`):
  - Tiêu chí `"1"` (giờ tăng, cùng giờ phòng tăng): `(show[2], show[3])`
  - Tiêu chí `"2"` (ghế trống giảm, cùng ghế giờ tăng rồi phòng tăng): `(-show[4], show[2], show[3])`
  - Tiêu chí `"3"` (tên phim A-Z, cùng phim giờ tăng): `(show[1], show[2])`
- **Cách Python so sánh hai tuple**: Python so sánh từng phần tử theo thứ tự từ trái sang phải (lexicographical). Nếu phần tử tại vị trí `i` khác nhau, kết quả so sánh của 2 phần tử đó là kết quả của 2 tuple; nếu bằng nhau thì tiếp tục so sánh phần tử `i + 1`.
- **Chạy tay tiêu chí 2 trên 6 suất mẫu**:
  - `S01` (`Lật Mặt 8`, `19:30`, `P3`, `42`): khóa `(-42, "19:30", 3)`
  - `S02` (`Doraemon`, `09:15`, `P1`, `120`): khóa `(-120, "09:15", 1)`
  - `S03` (`Lật Mặt 8`, `09:15`, `P2`, `42`): khóa `(-42, "09:15", 2)`
  - `S04` (`Mai`, `21:50`, `P1`, `0`): khóa `(0, "21:50", 1)`
  - `S05` (`Doraemon`, `14:00`, `P2`, `80`): khóa `(-80, "14:00", 2)`
  - `S06` (`Mai`, `19:30`, `P1`, `42`): khóa `(-42, "19:30", 1)`
  - Sắp xếp tăng dần theo khóa:
    1. `(-120, "09:15", 1)` -> `S02`
    2. `(-80, "14:00", 2)` -> `S05`
    3. `(-42, "09:15", 2)` -> `S03`
    4. `(-42, "19:30", 1)` -> `S06`
    5. `(-42, "19:30", 3)` -> `S01`
    6. `(0, "21:50", 1)` -> `S04`
  - Thứ tự kết quả: `S02, S05, S03, S06, S01, S04`.

## 4. Vì sao `reverse=True` sai

Nếu dùng khóa `(ghế_trống, giờ, phòng)` kèm `reverse=True`, Python sẽ đảo ngược toàn bộ thứ tự so sánh của cả tuple, làm cho **giờ chiếu và số phòng cũng bị xếp giảm dần** thay vì chỉ giảm dần ở số ghế trống.

Cụ thể ở nhóm cùng có `42` ghế:
- Khóa của `S01`: `(42, "19:30", 3)`
- Khóa của `S06`: `(42, "19:30", 1)`
- Khóa của `S03`: `(42, "09:15", 2)`

Khi sắp xếp với `reverse=True`, kết quả sai là: **`S01` (19:30, P3) -> `S06` (19:30, P1) -> `S03` (09:15, P2)** (giờ muộn đứng trước giờ sớm, phòng lớn đứng trước phòng nhỏ), trong khi thứ tự đúng phải là `S03 -> S06 -> S01`.

## 5. Big-O, `sorted` và `list.sort()`

- **Big-O của `sort_shows`**: `O(n log n)` với `n` là số suất chiếu, vì `sorted()` sử dụng thuật toán Timsort có độ phức tạp trung bình và xấu nhất là `O(n log n)` (trường hợp dữ liệu đã gần như có thứ tự là `O(n)`). Độ phức tạp bộ nhớ là `O(n)` do tạo list mới.
- **Sự khác nhau giữa `sorted()` và `list.sort()`**:
  - `sorted(iterable, key=...)` tạo và **trả về một list mới** đã sắp xếp, giữ nguyên danh sách gốc không thay đổi (đáp ứng yêu cầu không làm mất thứ tự lên lịch ban đầu của `shows`).
  - `list.sort(key=...)` sắp xếp **tại chỗ (in-place)** trực tiếp trên list gốc và **trả về `None`**, làm thay đổi thứ tự ban đầu của `shows`.

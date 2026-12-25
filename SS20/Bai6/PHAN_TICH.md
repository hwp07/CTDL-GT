# Phân tích và thiết kế: danh sách chờ nâng hạng Vietnam Airlines

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem danh sách ưu tiên | Lựa chọn menu `1` (`str`) | Danh sách ưu tiên dạng `k. <mã> <tên> | <hạng> | <điểm> điểm | <giờ>` | Không sửa danh sách gốc. Cùng hạng Vàng và cùng 88.000 điểm: `VN1004` (`06:30`) đứng trước `VN1002` (`06:55`); nếu cùng cả giờ thì xếp theo mã nhỏ trước. |
| 2. Thêm hành khách chờ | Lựa chọn menu `2` (`str`), mã (`str`), tên (`str`), hạng thẻ (`str`), điểm (`str` -> `int`), giờ check-in (`str`) | `Đã thêm <mã>` (mã viết hoa, hạng chuẩn hóa theo `TIERS`) | Kiểm tra đúng thứ tự: sai mã -> `Lỗi: Mã hành khách phải có dạng VN và 4 chữ số`; trùng mã -> `Lỗi: Hành khách đã trong danh sách chờ: <mã>`; tên rỗng -> `Lỗi: Tên hành khách không được để trống`; hạng sai -> `Lỗi: Hạng thẻ phải là một trong: Bạch kim, Vàng, Titan, Bạc, Thường`; điểm sai -> `Lỗi: Điểm tích lũy phải là số nguyên từ 0 đến 10000000`; giờ sai -> `Lỗi: Giờ check-in phải có dạng HH:MM`. |
| 3. Cấp ghế Thương gia | Lựa chọn menu `3` (`str`), số ghế trống `k` (`str` -> `int`) | In `Được nâng hạng:`, danh sách `k` người được cấp và `Còn <n> hành khách chờ`; người còn lại giữ nguyên thứ tự đăng ký | Danh sách rỗng -> `Lỗi: Danh sách chờ đang trống`. `k` không nguyên hoặc ngoài `[1, n]` -> `Lỗi: Số ghế phải từ 1 đến <n>`. |
| 4. Thoát | Lựa chọn menu `4` (`str`) | `Tạm biệt!` và thoát vòng lặp | Lựa chọn ngoài `1-4`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

## 2. Luồng chương trình

1. Khởi tạo danh sách chờ `waitlist = make_waitlist()`.
2. Lặp vô hạn:
   - Hiển thị menu chính (`show_menu()`).
   - Đọc lựa chọn `choice` (bỏ khoảng trắng hai đầu).
   - Nếu `choice == "1"`: gọi `priority_list(waitlist)` và in bằng `show_rows()`.
   - Nếu `choice == "2"`: lần lượt đọc mã, tên, hạng thẻ, điểm tích lũy, giờ check-in; gọi `add_passenger(...)` và in `Đã thêm <mã>`; nếu có `ValueError` thì in `Lỗi: <thông báo>`.
   - Nếu `choice == "3"`: đọc số ghế trống; gọi `upgrade(waitlist, seats_text)`, in `Được nâng hạng:`, `show_rows(upgraded)` và `Còn <n> hành khách chờ`; nếu có `ValueError` thì in `Lỗi: <thông báo>`.
   - Nếu `choice == "4"`: in `Tạm biệt!` và thoát vòng lặp (`break`).
   - Ngược lại: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.`.

## 3. Khóa tuple, chạy tay

- **Khóa tuple của `priority_list`** (mỗi hành khách là `(mã, tên, hạng_thẻ, điểm, giờ)`):
  `(TIER_RANK[passenger[2]], -passenger[3], passenger[4], passenger[0])`
- **Cách Python so từng phần**: Python so sánh lần lượt từ trái sang phải:
  1. `TIER_RANK[hạng_thẻ]`: số nguyên `0..4`, nhỏ hơn là hạng cao hơn (tăng dần).
  2. `-điểm`: đổi dấu số nguyên để điểm cao hơn có giá trị nhỏ hơn (giảm dần).
  3. `giờ`: chuỗi `"HH:MM"` định dạng 2 chữ số nên so sánh từ điển trùng với thứ tự thời gian sớm -> muộn (tăng dần).
  4. `mã`: chuỗi `"VNxxxx"`, mã nhỏ đứng trước (tăng dần).
- **Chạy tay trên 7 hành khách mẫu**:
  - `VN1001` (`An`, `Bạc`, `52000`, `06:40`): `(3, -52000, "06:40", "VN1001")`
  - `VN1002` (`Bình`, `Vàng`, `88000`, `06:55`): `(1, -88000, "06:55", "VN1002")`
  - `VN1003` (`Chi`, `Bạch kim`, `150000`, `07:20`): `(0, -150000, "07:20", "VN1003")`
  - `VN1004` (`Dũng`, `Vàng`, `88000`, `06:30`): `(1, -88000, "06:30", "VN1004")`
  - `VN1005` (`Giang`, `Titan`, `61000`, `06:10`): `(2, -61000, "06:10", "VN1005")`
  - `VN1006` (`Hà`, `Thường`, `0`, `06:05`): `(4, 0, "06:05", "VN1006")`
  - `VN1007` (`Khánh`, `Vàng`, `120000`, `07:05`): `(1, -120000, "07:05", "VN1007")`
- **Thứ tự kết quả đúng**:
  1. `VN1003` (`0, -150000`)
  2. `VN1007` (`1, -120000`)
  3. `VN1004` (`1, -88000, "06:30"`)
  4. `VN1002` (`1, -88000, "06:55"`)
  5. `VN1005` (`2, -61000`)
  6. `VN1001` (`3, -52000`)
  7. `VN1006` (`4, 0`)

## 4. Hai cách làm sai và kết quả sai

1. **So sánh tên hạng thẻ như chuỗi** (tăng dần theo bảng chữ cái `"Bạch kim" < "Bạc" < "Thường" < "Titan" < "Vàng"`):
   - Kết quả sai trên 7 hành khách mẫu: **`VN1003` (Bạch kim) -> `VN1001` (Bạc) -> `VN1006` (Thường) -> `VN1005` (Titan) -> `VN1007` (Vàng) -> `VN1004` (Vàng) -> `VN1002` (Vàng)**.
   - Hành khách hạng `Bạc` và `Thường` (0 điểm) lại đứng trên `Titan` và `Vàng`.
2. **Dùng khóa `(TIER_RANK[hạng], điểm, giờ, mã)` kèm `reverse=True`**:
   - Khi `reverse=True`, toàn bộ tuple bị đảo chiều: `TIER_RANK` bị xếp giảm dần (`Thường` lên đầu, `Bạch kim` xuống cuối) và giờ check-in bị xếp muộn trước sớm sau.
   - Nếu chỉ xét nhóm cùng hạng `Vàng` và cùng `88000` điểm (`VN1004` check-in `06:30`, `VN1002` check-in `06:55`), `reverse=True` khiến **`VN1002` (06:55) đứng trước `VN1004` (06:30)**; ngoài ra trên toàn danh sách thì `VN1006` (`Thường`) đứng đầu và `VN1003` (`Bạch kim`) bị đẩy xuống cuối.

## 5. Big-O

- **Big-O của `priority_list`**: `O(n log n)` với `n` là số hành khách trong `waitlist`, do `sorted()` dùng thuật toán Timsort; bộ nhớ `O(n)` cho list mới.
- **Big-O của `upgrade`**: `O(n log n)` do gọi `priority_list(waitlist)` mất `O(n log n)`; việc lấy `k` người đầu mất `O(k)`, tạo tập mã `upgraded_codes` mất `O(k)` và lọc lại `waitlist` giữ thứ tự đăng ký mất `O(n)`. Tổng thời gian là `O(n log n)`.
- **Vì sao tra `TIER_RANK` là `O(1)`**: `TIER_RANK` là kiểu `dict` trong Python, được cài đặt bằng bảng băm (hash table). Khi tra `TIER_RANK[key]`, Python tính mã băm của chuỗi `key` và truy xuất trực tiếp ô nhớ tương ứng trong thời gian trung bình hằng số `O(1)` không phụ thuộc kích thước bảng.

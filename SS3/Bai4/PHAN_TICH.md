# Phân tích và thiết kế: bảng doanh số TGDĐ

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 (2 cách xem) | Lựa chọn menu phụ (`str`: `"1"` hoặc `"2"`) | In danh sách đánh số thứ tự `1. <MÃ> \| <Tên> \| <DS> triệu` (theo bảng gốc hoặc xếp hạng giảm dần). | - Bảng rỗng: `Chưa có nhân viên nào.`<br>- Nhập khác `"1"`, `"2"`: `Lựa chọn không hợp lệ.`<br>- Doanh số bằng nhau: giữ nguyên thứ tự gốc. |
| 2 (2 thao tác) | - Chọn `"1"`: mã NV (`str`), doanh số cộng thêm (`str` số nguyên dương).<br>- Chọn `"2"`: mã NV (`str`). | - Chọn `"1"`: `Đã cập nhật: <MÃ> \| <Tên> \| <DS mới> triệu`<br>- Chọn `"2"`: `Đã xóa <MÃ> - <Tên>. Còn <N> nhân viên.` | - Không tìm thấy mã: `Lỗi: Không có nhân viên <MÃ>`<br>- Doanh số <= 0 / chữ / số thực: `Lỗi: Doanh số phải là số nguyên dương` (bảng giữ nguyên).<br>- Nhập menu phụ sai: `Lựa chọn không hợp lệ.` |
| 3 | Không cần nhập thêm dữ liệu. | `Cao nhất: <MÃ> \| <Tên> \| <DS> triệu`<br>`Thấp nhất: <MÃ> \| <Tên> \| <DS> triệu` | - Bảng rỗng: `Chưa có nhân viên nào.`<br>- Doanh số bằng nhau: lấy người đứng trước trong bảng. |
| 4 (2 thống kê) | - Chọn `"1"`: ngưỡng KPI (`str` số nguyên dương).<br>- Chọn `"2"`: không nhập thêm. | - Chọn `"1"`: `Đạt KPI <Ngưỡng> triệu: <Đạt>/<Tổng> nhân viên.`<br>- Chọn `"2"`: `Doanh số trung bình: <TB dấu phẩy> triệu.` | - Bảng rỗng: `Chưa có nhân viên nào.` (tránh lỗi chia cho 0).<br>- Ngưỡng KPI sai: `Lỗi: Ngưỡng KPI phải là số nguyên dương`<br>- Nhập menu phụ sai: `Lựa chọn không hợp lệ.` |
| Menu chính, menu phụ | Lựa chọn chuỗi từ bàn phím (`str`) | Điều hướng vào chức năng tương ứng; chọn `"5"` in `Đã chốt bảng doanh số. Tạm biệt!` và thoát. | - Menu chính ngoài `"1"`..`"5"`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`<br>- Menu phụ sai: `Lựa chọn không hợp lệ.` |

## 2. Luồng chương trình

1. Khởi tạo danh sách `staff` bằng hàm `make_staff()`.
2. Bắt đầu vòng lặp vô hạn `while True`:
   - Gọi `show_menu()` để hiển thị 5 chức năng chính.
   - Đọc chuỗi lựa chọn từ người dùng, loại bỏ khoảng trắng đầu/cuối.
   - Rẽ nhánh xử lý:
     - Nếu `"1"`: kiểm tra bảng rỗng; nếu có dữ liệu thì hỏi menu phụ (`"1"` in trực tiếp `staff`, `"2"` gọi `ranking(staff)` rồi in).
     - Nếu `"2"`: hỏi menu phụ; `"1"` gọi `add_sales()` trong khối `try...except ValueError`, `"2"` gọi `remove_staff()` trong khối `try...except ValueError`.
     - Nếu `"3"`: kiểm tra bảng rỗng; nếu có dữ liệu thì gọi `best_and_worst(staff)` và in 2 dòng kết quả.
     - Nếu `"4"`: kiểm tra bảng rỗng; nếu có dữ liệu thì hỏi menu phụ (`"1"` gọi `count_kpi()` trong `try...except`, `"2"` gọi `average_sales()` và định dạng dấu phẩy).
     - Nếu `"5"`: in lời chào tạm biệt và dùng lệnh `break` kết thúc chương trình.
     - Trường hợp còn lại: in thông báo nhập lại từ 1 đến 5.

## 3. Xếp hạng: sort() hay sorted()

- **So sánh:**
  - `list.sort()`: Sắp xếp trực tiếp trên list hiện tại (**in-place**), làm thay đổi thứ tự gốc của `staff`. Độ phức tạp bộ nhớ phụ là O(1) (hoặc O(n) tạm thời trong Timsort).
  - `sorted(iterable)`: Tạo và trả về một **list mới** đã sắp xếp, giữ nguyên hoàn toàn thứ tự của list gốc `staff`. Bộ nhớ phụ là O(n) cho danh sách mới.
- **Lựa chọn:** Chọn **`sorted()`** vì nghiệp vụ yêu cầu bảng gốc dùng để chấm công nên **không được làm thay đổi thứ tự của `staff`**. Ngoài ra, thuật toán Timsort của `sorted()` có tính ổn định (stable), đảm bảo hai nhân viên có doanh số bằng nhau vẫn giữ đúng thứ tự trước sau như trong bảng gốc.

## 4. Cao nhất và thấp nhất trong một lượt

| Cách | Big-O thời gian | Bộ nhớ phụ |
|---|---|---|
| Một lượt duyệt | O(n) | O(1) |
| Sắp xếp rồi lấy đầu, cuối | O(n log n) | O(n) |

- **Giải thích:** Với quy mô hàng trăm nghìn nhân viên (n = 200.000), cách duyệt một lượt chỉ cần duy nhất 1 vòng lặp qua danh sách và dùng 2 biến tạm (`best_emp`, `worst_emp`) nên tốn thời gian tuyến tính O(n) và không tốn thêm bộ nhớ cấp phát mảng mới O(1), nhanh và tiết kiệm tài nguyên hơn hẳn việc sắp xếp toàn bộ mảng O(n log n).
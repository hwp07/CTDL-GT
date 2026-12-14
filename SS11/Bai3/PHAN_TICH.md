# Phân tích và thiết kế: mẫu in Sapo

## 1. Input / Output

| Chức năng | Dữ liệu nhập | Kết quả |
|---|---|---|
| Xem mẫu in | Không có | In lần lượt các mẫu, đánh số từ 1 |
| Thêm mẫu in | Chuỗi mẫu in | Làm sạch khoảng trắng; nếu dài 1–200 ký tự và ngoặc hợp lệ thì thêm vào danh sách; nếu sai thì báo lỗi |
| Kiểm tra mẫu | Chuỗi mẫu và chế độ 1 hoặc 2 | Chế độ 1 in “Hợp lệ” hoặc “Không hợp lệ”; chế độ 2 in “Hợp lệ” hoặc thông báo lỗi chi tiết |
| Thoát | Lựa chọn 4 | In lời chào và kết thúc chương trình |

### Các trường hợp đặc biệt

- `Tổng: {tong_tien`: còn ngoặc `{` chưa đóng, báo vị trí 7.
- `Giảm (10%]`: dấu `]` tại vị trí 10 không khớp với `(` tại vị trí 6.
- `Phí ship)`: dấu `)` không có dấu mở.
- `" (nội dung có ngoặc ) "`: ngoặc bên trong nháy kép được xem là văn bản nguyên văn.
- `Lời cảm ơn "hẹn gặp lại`: nháy kép mở tại vị trí 12 chưa được đóng.
- `([)]`: dấu `)` tại vị trí 3 không khớp với `[` tại vị trí 2.
- `{[(`: còn nhiều ngoặc mở; báo ngoặc `(` tại vị trí 3 vì đây là ngoặc mở gần cuối nhất.
- Mẫu rỗng, chỉ có khoảng trắng hoặc dài hơn 200 ký tự: báo `Mẫu in phải có từ 1 đến 200 ký tự`.

## 2. Luồng chương trình

1. Tạo danh sách mẫu ban đầu bằng `make_templates()`.
2. Hiển thị menu chính và nhận lựa chọn.
3. Nếu chọn 1: duyệt danh sách và in từng mẫu.
4. Nếu chọn 2: nhận chuỗi, gọi `add_template()`. Hàm này gọi `clean()` rồi `check_template()`. Chỉ thêm khi hợp lệ.
5. Nếu chọn 3: hiển thị menu phụ, nhận chế độ và mẫu cần kiểm tra. Chế độ 1 chỉ in đúng/sai; chế độ 2 in thông báo chi tiết.
6. Nếu chọn 4: in lời chào và thoát.
7. Nếu lựa chọn không hợp lệ hoặc dữ liệu sai: in thông báo và quay lại menu, không làm dừng chương trình.

## 3. Chạy tay check_template

### Mẫu `Giảm (10%]`

| Ký tự | Vị trí | Ngăn xếp (đáy → đỉnh) | Kết luận |
|---|---:|---|---|
| `(` | 6 | `(` | Đưa ngoặc mở vào stack |
| `]` | 10 | `(` | Sai cặp: `]` cần `[` nhưng đỉnh là `(` |

Kết quả: `Vị trí 10: dấu ']' không khớp với '(' ở vị trí 6`.

### Mẫu `([)]`

| Ký tự | Vị trí | Ngăn xếp (đáy → đỉnh) | Kết luận |
|---|---:|---|---|
| `(` | 1 | `(` | Đưa vào stack |
| `[` | 2 | `(`, `[` | Đưa vào stack |
| `)` | 3 | `(`, `[` | Sai cặp: `)` cần `(` nhưng đỉnh là `[` |

Kết quả: `Vị trí 3: dấu ')' không khớp với '[' ở vị trí 2`.

## 4. Vì sao chỉ đếm số lượng ngoặc là không đủ?

Đếm số lượng chỉ biết có bao nhiêu dấu mở và đóng, không kiểm tra được thứ tự lồng nhau và loại ngoặc. Ví dụ `([)]` có số dấu mở và đóng tương ứng nhưng thứ tự đóng sai. Ngăn xếp giải quyết bằng cách luôn so sánh dấu đóng với dấu mở gần nhất chưa được đóng.

## 5. Big-O và bộ nhớ

Gọi `n` là độ dài chuỗi mẫu in:

- Thời gian: `O(n)`, vì mỗi ký tự được duyệt tối đa một lần; các thao tác push, pop, peek của LinkedStack đều `O(1)`.
- Bộ nhớ phụ: `O(n)` trong trường hợp xấu nhất.
- Ngăn xếp dùng nhiều bộ nhớ nhất khi mẫu có nhiều dấu ngoặc mở liên tiếp mà chưa có dấu đóng, ví dụ `(((({{[[`.

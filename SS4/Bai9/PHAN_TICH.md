# Phân tích và thiết kế: tra cứu giao dịch theo mã

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `find_transaction` | codes, target, index | Trả về chỉ số (bắt đầu từ 0) của lần xuất hiện đầu tiên tính từ index | List rỗng hoặc không tìm thấy: -1; mã trong list và mã tìm kiếm được chuẩn hóa bằng strip().upper()|
| `count_matches` | codes, target, index | Trả về số lần xuất hiện từ index trở đi | List rỗng hoặc không có mã khớp: 0; chuẩn hóa cả mã trong list và mã tìm kiếm|
| `search_message` | codes, target| Trả về thông báo tiếng Việt cho nhân viên | Mã tìm kiếm rỗng: thông báo yêu cầu nhập lại; không tìm thấy: thông báo không tìm thấy; mã trùng: thông báo vị trí đầu tiên và số lần xuất hiện |

## 2. Ba câu hỏi kiểm tra

| Câu hỏi | find_transaction | count_matches |
|---|---|---|
| Cơ sở | index >= len(codes), trả về -1 khi không tìm thấy | index >= len(codes), không còn phần tử để đếm; trả về 0|
| Phần ghép | nếu normalize(codes[index]) == normalize(target) thì trả về index. Nếu không khớp, trả về kết quả của find_transaction(codes, target, index + 1) | tạo current_match bằng 1 nếu phần tử hiện tại khớp, ngược lại bằng 0. Kết quả là current_match + count_matches(codes, target, index + 1) |
| Tiến về cơ sở | mỗi lần gọi tăng index thêm 1. Vì vậy index tiến dần đến len(codes) | mỗi lần gọi tăng index thêm 1, nên cuối cùng đạt len(codes) |

## 3. Cắt list và truyền vị trí

| Cách | Số phần tử bị sao chép với n giao dịch |
|---|---|
| `codes[1:]` | n(n-1)/2 phần tử |
| `index` | 0 phần tử |

## 4. Chạy tay find_transaction(["A", "B", "C"], "C")
| Lời gọi | index | Phần tử kiểm tra | Kết quả |
|---|---:|---|---|
| 1 | 0 | A | Không khớp, gọi tiếp |
| 2 | 1 | B | Không khớp, gọi tiếp |
| 3 | 2 | C | Tìm thấy, trả về 2 |

Khi quay lui, các lời gọi trước nhận kết quả 2 và trả về 2.

Kết quả cuối cùng: 2.

## 5. Call stack khi tìm ở dòng 600; trường hợp 5.000 giao dịch
Khi tìm mã ở dòng 600, index bắt đầu từ 0 và tăng 1
sau mỗi lần gọi đệ quy.

Quá trình:
- Lời gọi đầu tiên: index = 0.
- Lời gọi tiếp theo: index = 1.
- Tiếp tục đến index = 599.
- Tại index = 599, tìm thấy mã và trả về 599.

Có 600 lời gọi khi tìm thấy mã ở dòng cuối.

Nếu danh sách có 5.000 giao dịch, chương trình có thể
gặp lỗi RecursionError do vượt giới hạn đệ quy của Python.

Đề xuất: sử dụng vòng lặp hoặc thuật toán phù hợp hơn
khi cần xử lý danh sách lớn.

## 6. Độ phức tạp

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| find_transaction | O(n), tốt nhất O(1) | O(n) do call stack |
| ount_matches | O(n) | O(n) do call stack |
| search_message | O(n) | O(n) do call stack |

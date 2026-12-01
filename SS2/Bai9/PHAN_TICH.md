
# PHAN_TICH.md

## 1. Phân tích Input/Output

### 1.1. Hàm parse_hour(text)

- Input: Một chuỗi biểu diễn thời gian theo định dạng HH:MM.
- Output:
  - Trả về số nguyên từ 0 đến 23 nếu chuỗi hợp lệ.
  - Trả về None nếu chuỗi sai định dạng hoặc nằm ngoài phạm vi hợp lệ.

Các trường hợp:
- "20:15" trả về 20.
- " 09:05 " trả về 9.
- "24:10", "07:60", "9:05", "ab:cd", "" trả về None.

### 1.2. Hàm count_by_hour(times)

- Input: Danh sách các chuỗi thời gian.
- Output: Bộ gồm:
  - List 24 số nguyên, mỗi ô biểu diễn số đơn của một giờ.
  - Số dòng không hợp lệ.

Dữ liệu lỗi không làm chương trình dừng mà được cộng vào bộ đếm invalid.

### 1.3. Hàm peak_hour_message(times)

- Input: Danh sách các chuỗi thời gian.
- Output: Chuỗi thông báo gồm khung giờ cao điểm, số đơn và số dòng lỗi.

Nếu có nhiều giờ có số đơn bằng nhau, chọn giờ sớm hơn.
Nếu không có đơn hợp lệ, trả về thông báo chưa có đơn hợp lệ.

---

## 2. Thiết kế giải pháp

Sử dụng một list gồm 24 ô, tương ứng với các giờ từ 0 đến 23.

Khi xử lý một dòng:
- Nếu hợp lệ, tăng bộ đếm tại vị trí tương ứng với giờ.
- Nếu không hợp lệ, tăng biến invalid.

Không lưu từng đơn hàng vào list hoặc dict.
Do chỉ sử dụng 24 ô cố định và một số biến phụ nên bộ nhớ phụ không phụ thuộc số dòng dữ liệu, đạt O(1).

### Các ô đếm khác 0 sau kịch bản đầu

| Giờ | Số đơn |
|---|---:|
| 9 | 1 |
| 13 | 1 |
| 20 | 3 |
| 21 | 1 |

Các ô còn lại bằng 0.

---

## 3. Các bước kiểm tra chuỗi trong parse_hour

1. Kiểm tra dữ liệu có phải kiểu str không.
2. Dùng strip() loại bỏ khoảng trắng ở hai đầu.
3. Kiểm tra chuỗi có đúng 5 ký tự không.
4. Kiểm tra ký tự tại vị trí 2 có phải dấu : không.
5. Kiểm tra hai ký tự giờ và hai ký tự phút đều là chữ số.
6. Chuyển phần giờ và phút thành số nguyên.
7. Kiểm tra giờ từ 0 đến 23 và phút từ 0 đến 59.
8. Nếu hợp lệ, trả về giờ; nếu không, trả về None.

Phải kiểm tra độ dài, dấu phân cách và chữ số trước khi gọi int()
để tránh lỗi chuyển đổi khi dữ liệu sai định dạng.
Điều này giúp chương trình xử lý dòng lỗi an toàn mà không bị dừng.

---

## 4. Mã giả peak_hour_message

```text
counts, invalid = count_by_hour(times)

Nếu tổng counts bằng 0:
    trả về thông báo chưa có đơn hợp lệ

peak = 0

Duyệt hour từ 1 đến 23:
    Nếu counts[hour] > counts[peak]:
        peak = hour

Trả về thông báo giờ peak, số đơn và invalid
```

Duyệt các giờ theo thứ tự tăng dần và sử dụng dấu > thay vì >=.

Khi số đơn bằng nhau, điều kiện không được thỏa mãn,
do đó giờ đang được chọn vẫn giữ nguyên.
Vì các giờ được duyệt từ nhỏ đến lớn nên giờ được chọn
là giờ sớm hơn.

---

## 5. Mở rộng tìm khung giờ vắng nhất

Có thể bổ sung một hàm duyệt 24 ô đếm để tìm số đơn nhỏ nhất
trong các giờ có ít nhất một đơn.

Ý tưởng:
- Bỏ qua các ô có giá trị 0.
- So sánh các ô còn lại để tìm giá trị nhỏ nhất.
- Giữ giờ có số đơn ít nhất.

Không cần thay đổi cấu trúc dữ liệu.
Chỉ cần duyệt thêm tối đa 24 ô.

Do 24 là hằng số nên độ phức tạp thời gian vẫn là O(n)
nếu tính toàn bộ quá trình xử lý dữ liệu.
Bộ nhớ phụ vẫn O(1).

---

## 6. Độ phức tạp

Gọi n là số dòng dữ liệu.

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| parse_hour | O(1) | O(1) |
| count_by_hour | O(n) | O(1) |
| peak_hour_message | O(n) | O(1) |

### So sánh với cách lưu và sắp xếp

Cách dùng 24 ô đếm:
- Thời gian: O(n).
- Bộ nhớ phụ: O(1).

Cách lưu tất cả giờ rồi sắp xếp:
- Thời gian: O(n log n).
- Bộ nhớ phụ: O(n).

Cách đếm bằng 24 ô phù hợp hơn khi dữ liệu lớn vì
không cần lưu từng đơn và không cần sắp xếp.
```

---

## 4. Kết quả mong đợi

Khi chạy `python khung_gio.py`:

```text
parse_hour(" 09:05 "): 9 | parse_hour("24:10"): None
Số đơn lúc 20 giờ: 3 | số dòng lỗi: 3
Giờ cao điểm: 20:00 - 20:59 (3 đơn). Bỏ qua 3 dòng lỗi.
Giờ cao điểm: 08:00 - 08:59 (2 đơn). Bỏ qua 0 dòng lỗi.
Giờ cao điểm: 00:00 - 00:59 (2 đơn). Bỏ qua 0 dòng lỗi.
Chưa có đơn hàng hợp lệ. Bỏ qua 2 dòng lỗi.
Chưa có đơn hàng hợp lệ. Bỏ qua 0 dòng lỗi.
```

Khi chạy `python kiem_tra.py`:

```text
Đạt cả 6 mục kiểm tra.
```

<text color="warning" weight="medium">Lưu ý:</text> Mã và bộ kiểm tra trên được thiết kế để đáp ứng yêu cầu, nhưng mình chưa thực thi chúng trong môi trường Python ở lượt này, nên chưa thể xác nhận kết quả chạy thực tế.

Điểm quan trọng nhất của bài không phải là tìm `max()` bằng cách nào, mà là **nén dữ liệu thành 24 trạng thái đủ để trả lời câu hỏi mà không phải giữ dữ liệu gốc**. Đây chính là tư duy thiết kế thuật toán đếm (counting) thay vì xử lý toàn bộ dữ liệu để rồi sắp xếp.
# Phân tích và thiết kế: lô thuốc Pharmacity

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem lô theo hạn dùng | Không cần nhập thêm | Danh sách các lô theo định dạng `<mã> \| <tên> \| <hạn dùng>`, xếp hạn dùng tăng dần (cùng hạn xếp theo mã lô tăng dần), không làm đổi danh sách gốc | Kho trống: không in dòng lô nào |
| 2. Nhập lô mới | Mã lô (`str`), Tên thuốc (`str`), Hạn dùng (`str`, dạng `YYYY-MM-DD`) | `Đã nhập lô <MÃ>` (mã đã bỏ khoảng trắng và viết hoa) | Mã rỗng: `Lỗi: Mã lô không được để trống`<br>Mã trùng (kể cả viết thường): `Lỗi: Mã lô đã có: <MÃ>`<br>Tên trống: `Lỗi: Tên thuốc không được để trống`<br>Ngày sai dạng/ngoài khoảng (2020–2040, tháng 01–12, ngày 01–31): `Lỗi: Ngày phải có dạng YYYY-MM-DD hợp lệ` |
| 3. Xuất lô hết hạn trước | Không cần nhập thêm | `Xuất lô <mã> (<tên>, hạn <hạn dùng>)` và xóa lô đó khỏi kho (cùng hạn thì xuất mã nhỏ hơn trước) | Kho trống: `Lỗi: Kho trống` |
| 4. Lô đã hết hạn tính đến ngày | Ngày mốc (`str`, dạng `YYYY-MM-DD`) | Danh sách các lô có hạn dùng **nhỏ hơn hẳn** ngày mốc, xếp theo hạn dùng | Không có lô hết hạn (hoặc hạn dùng đúng bằng ngày mốc): `Không có lô hết hạn`<br>Ngày mốc sai dạng: `Lỗi: Ngày phải có dạng YYYY-MM-DD hợp lệ` |
| 5. Thoát | Chọn `5` (`str`) | `Còn <n> lô trong kho. Tạm biệt!` và kết thúc | Chọn ngoài `1`–`5`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

```text
Khởi tạo lots = make_lots()
Lặp vô hạn:
    In menu chính (1..5)
    Đọc choice = input(...).strip()
    Nếu choice == "1":
        Gọi ordered = sort_by_expiry(lots)
        In ordered
    Ngược lại nếu choice == "2":
        Đọc code, drug, date_text
        Thử gọi added = add_lot(lots, code, drug, date_text)
        Nếu thành công: in "Đã nhập lô " + added
        Nếu ValueError(e): in "Lỗi: " + e
    Ngược lại nếu choice == "3":
        Thử gọi lot = next_to_sell(lots)
        Nếu thành công: in "Xuất lô {code} ({drug}, hạn {date})"
        Nếu ValueError(e): in "Lỗi: " + e
    Ngược lại nếu choice == "4":
        Đọc today_text
        Thử gọi exp_list = expired(lots, today_text)
        Nếu exp_list rỗng: in "Không có lô hết hạn"
        Ngược lại: in exp_list
        Nếu ValueError(e): in "Lỗi: " + e
    Ngược lại nếu choice == "5":
        In "Còn {len(lots)} lô trong kho. Tạm biệt!"
        Thoát vòng lặp
    Ngược lại:
        In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
```

## 3. So sánh ngày dạng chuỗi

Chuỗi `YYYY-MM-DD` (có đủ 4 chữ số năm, 2 chữ số tháng, 2 chữ số ngày, thêm số `0` ở đầu khi cần) sắp xếp các thành phần theo thứ tự **từ lớn đến nhỏ** (năm -> tháng -> ngày). Khi so sánh chuỗi theo thứ tự từ điển (lexicographical order) từ trái sang phải:
- Chuỗi nào có năm nhỏ hơn sẽ đứng trước.
- Nếu cùng năm, so tiếp tháng (2 chữ số nên `"01"` < `"02"` < ... < `"12"`).
- Nếu cùng năm và tháng, so tiếp ngày (`"01"` < ... < `"31"`).
Do đó thứ tự từ điển trùng khớp hoàn toàn với thứ tự thời gian.

Ngược lại, `DD/MM/YYYY` đặt ngày lên đầu tiên (thành phần ít quan trọng nhất khi so thời gian). Ví dụ: `"01/12/2026"` so với `"15/03/2026"`: ký tự đầu `'0' < '1'`, nên `"01/12/2026" < "15/03/2026"` (sai, vì tháng 12 sau tháng 3). Thậm chí `"01/12/2027" < "15/03/2026"` (sai năm).

## 4. Insertion sort: giải thuật, lưu đồ, số phép so sánh

### Giải thuật từng bước
1. Tạo bản sao danh sách `result = [lot[:] for lot in lots]` để không làm thay đổi `lots` gốc.
2. Duyệt chỉ số `i` từ `1` đến `n - 1`:
   - Lưu phần tử đang xét `current = result[i]` với khóa `key = (current[2], current[0])` (hạn dùng, mã lô).
   - Đặt `j = i - 1`.
   - Trong khi `j >= 0` và `(result[j][2], result[j][0]) > key`:
     - Dịch `result[j]` sang phải: `result[j + 1] = result[j]`.
     - Giảm `j = j - 1`.
   - Chèn `current` vào vị trí `result[j + 1]`.
3. Trả về `result`.

### Lưu đồ

```mermaid
flowchart TD
    A(["Bắt đầu sort_by_expiry(lots)"]) --> B["Tạo bản sao result; i = 1"]
    B --> C{"i < n ?"}
    C -- Sai --> D(["Trả về result"])
    C -- Đúng --> E["current = result[i]; j = i - 1"]
    E --> F{"j >= 0 và key(result[j]) > key(current) ?"}
    F -- Đúng --> G["result[j + 1] = result[j]; j = j - 1"]
    G --> F
    F -- Sai --> H["result[j + 1] = current; i = i + 1"]
    H --> C
```

### Số phép so sánh khóa
- **Danh sách đã xếp sẵn** ($n$ phần tử): ở mỗi bước $i \in \{1, \dots, n-1\}$, điều kiện `key(result[j]) > key(current)` sai ngay lần đầu nên chỉ so sánh **1 lần** mỗi bước. Tổng số phép so sánh: $n - 1$ (độ phức tạp $O(n)$).
- **Danh sách gần xếp xong (Bẫy 5: 3.000 lô đã xếp + 1 lô `"2026-01-01"` ở cuối)**: 2.999 bước đầu mỗi bước so sánh 1 lần (= 2.999 lần); phần tử cuối cùng `"2026-01-01"` dịch qua gần hết 3.000 phần tử trước nó (~3.000 lần). Tổng cộng khoảng **~6.000 phép so sánh** ($O(n)$), chạy dưới 1 giây.
- **Danh sách xếp ngược hoàn toàn**: ở bước $i$, `current` phải so sánh với toàn bộ $i$ phần tử đứng trước. Tổng số phép so sánh: $1 + 2 + \dots + (n - 1) = \frac{n(n - 1)}{2}$ ($O(n^2)$).

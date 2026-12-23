# Phân tích và thiết kế: thứ tự lên máy bay Vietjet

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem thứ tự lên máy bay | Không cần nhập thêm | Danh sách đánh số `1. <mã vé> \| <nhóm> \| ghế <ghế>`, sắp xếp trên bản chép (không đổi danh sách check-in gốc) | Không còn ai chờ: `Không còn khách chờ` |
| 2. Check-in hành khách | Mã vé (`str`), Nhóm (`str`), Ghế (`str`) | `Đã check-in <MÃ_VÉ>` (chuẩn hóa viết hoa mã vé, chuẩn hóa tên nhóm và ghế) | Mã sai: `Lỗi: Mã vé phải có dạng VJ và 4 chữ số`<br>Mã trùng: `Lỗi: Hành khách đã check-in: <MÃ_VÉ>`<br>Nhóm sai: `Lỗi: Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường`<br>Ghế sai: `Lỗi: Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F`<br>Ghế trùng (kể cả viết thường): `Lỗi: Ghế <GHẾ> đã có người` |
| 3. Mời khách lên máy bay | Số lượng `k` (`str`) | `Mời lên máy bay: <mã 1>, <mã 2>, ...` và xóa `k` khách đó khỏi danh sách chờ | `k <= 0`, `k > n`, hoặc không phải số nguyên: `Lỗi: Số khách phải từ 1 đến <n>`<br>Không còn khách chờ: `Không còn khách chờ` |
| 4. Thoát | Chọn `4` (`str`) | `Còn <n> khách chờ. Tạm biệt!` và kết thúc | Chọn ngoài `1`–`4`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

## 2. Luồng chương trình

```text
Khởi tạo passengers = make_passengers()
Lặp vô hạn:
    In menu chính (1..4)
    Đọc choice = input(...).strip()
    Nếu choice == "1":
        Gọi ordered = boarding_order(passengers)
        Nếu ordered rỗng: in "Không còn khách chờ"
        Ngược lại: in từng dòng "{i}. {ticket} | {group} | ghế {seat}"
    Ngược lại nếu choice == "2":
        Đọc ticket, group, seat
        Thử gọi added = check_in(passengers, ticket, group, seat)
        Nếu thành công: in "Đã check-in " + added
        Nếu ValueError(e): in "Lỗi: " + e
    Ngược lại nếu choice == "3":
        Nếu passengers rỗng: in "Không còn khách chờ"
        Ngược lại:
            Đọc k_text
            Thử gọi invited = board(passengers, k_text)
            Nếu thành công: in "Mời lên máy bay: " + ", ".join(invited)
            Nếu ValueError(e): in "Lỗi: " + e
    Ngược lại nếu choice == "4":
        In "Còn {len(passengers)} khách chờ. Tạm biệt!"
        Thoát vòng lặp
    Ngược lại:
        In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4."
```

## 3. Khóa so sánh ba tiêu chí

Mỗi hành khách `[ticket, group, seat]` cần sắp xếp theo:
1. **Nhóm ưu tiên tăng dần**: `Hỗ trợ đặc biệt` (0) -> `SkyBoss` (1) -> `Thường` (2).
2. **Hàng ghế giảm dần** (trong cùng nhóm, hàng cuối máy bay lên trước): hàng `31` trước hàng `12`.
3. **Chữ ghế tăng dần** (trong cùng hàng): `A` -> `B` -> ... -> `F`.

Để dùng một phép so sánh tuple duy nhất theo thứ tự tăng dần trong Python mà vẫn cho hàng ghế giảm dần, ta **đổi dấu số hàng** thành `-row`:
$$\text{key}(p) = (\text{group\_rank}(p[1]),\; -\text{row},\; \text{letter})$$
Ví dụ: `31A` có `-31 < -12` của `12C`, nên `(2, -31, 'A') < (2, -12, 'C')`; cùng hàng 31 thì `(2, -31, 'A') < (2, -31, 'F')`. Nhờ vậy chỉ cần so sánh `key(a) < key(b)` như tuple bình thường.

## 4. Insertion sort: giải thuật, lưu đồ, chạy tay

### Giải thuật từng bước
1. Tạo bản sao `result = [p[:] for p in passengers]` để giữ nguyên `passengers`.
2. Với `i` từ `1` đến `n - 1`:
   - Đặt `current = result[i]`, `current_key = _boarding_key(current)`, `j = i - 1`.
   - Trong khi `j >= 0` và `_boarding_key(result[j]) > current_key`:
     - Dịch `result[j + 1] = result[j]`, giảm `j -= 1`.
   - Gán `result[j + 1] = current`.
3. Trả về `result`.

### Lưu đồ

```mermaid
flowchart TD
    A(["Bắt đầu boarding_order(passengers)"]) --> B["Tạo bản sao result; i = 1"]
    B --> C{"i < n ?"}
    C -- Sai --> D(["Trả về result"])
    C -- Đúng --> E["current = result[i]; j = i - 1"]
    E --> F{"j >= 0 và key(result[j]) > key(current) ?"}
    F -- Đúng --> G["result[j + 1] = result[j]; j = j - 1"]
    G --> F
    F -- Sai --> H["result[j + 1] = current; i = i + 1"]
    H --> C
```

### Chạy tay trên 6 khách mẫu
Danh sách ban đầu (kèm khóa):
- `VJ1001` (`Thường`, `12C`) -> `(2, -12, 'C')`
- `VJ1002` (`SkyBoss`, `2A`) -> `(1, -2, 'A')`
- `VJ1003` (`Thường`, `31F`) -> `(2, -31, 'F')`
- `VJ1004` (`Hỗ trợ đặc biệt`, `18B`) -> `(0, -18, 'B')`
- `VJ1005` (`Thường`, `31A`) -> `(2, -31, 'A')`
- `VJ1006` (`SkyBoss`, `1C`) -> `(1, -1, 'C')`

Quá trình Insertion sort:
- **Khởi tạo**: `[VJ1001, VJ1002, VJ1003, VJ1004, VJ1005, VJ1006]`
- **i = 1 (`VJ1002`, khóa `(1, -2, 'A')`)**: nhỏ hơn `VJ1001` `(2, -12, 'C')` -> chèn lên đầu:
  `[VJ1002, VJ1001, VJ1003, VJ1004, VJ1005, VJ1006]`
- **i = 2 (`VJ1003`, khóa `(2, -31, 'F')`)**: nhỏ hơn `VJ1001` `(2, -12, 'C')`, lớn hơn `VJ1002` `(1, -2, 'A')` -> chèn vào vị trí 1:
  `[VJ1002, VJ1003, VJ1001, VJ1004, VJ1005, VJ1006]`
- **i = 3 (`VJ1004`, khóa `(0, -18, 'B')`)**: nhỏ hơn cả 3 phần tử trước -> chèn lên đầu (vị trí 0):
  `[VJ1004, VJ1002, VJ1003, VJ1001, VJ1005, VJ1006]`
- **i = 4 (`VJ1005`, khóa `(2, -31, 'A')`)**: nhỏ hơn `VJ1001` `(2, -12, 'C')` và `VJ1003` `(2, -31, 'F')`, lớn hơn `VJ1002` -> chèn vào vị trí 2:
  `[VJ1004, VJ1002, VJ1005, VJ1003, VJ1001, VJ1006]`
- **i = 5 (`VJ1006`, khóa `(1, -1, 'C')`)**: nhỏ hơn `VJ1001`, `VJ1003`, `VJ1005`, lớn hơn `VJ1002` `(1, -2, 'A')` -> chèn vào vị trí 2:
  `[VJ1004, VJ1002, VJ1006, VJ1005, VJ1003, VJ1001]`

Kết quả cuối cùng: `VJ1004 -> VJ1002 -> VJ1006 -> VJ1005 -> VJ1003 -> VJ1001`.

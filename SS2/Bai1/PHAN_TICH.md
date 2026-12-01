# PHAN_TICH.md

## 1. Điều kiện vòng lặp và đơn cuối

Với danh sách `today` có 4 phần tử, `len(orders) = 4`, điều kiện là:

```python
i < len(orders) - 1
# i < 3
```

Vì vậy, `i` chỉ có thể nhận các giá trị `0`, `1`, `2` trong vòng lặp. Đơn ở vị trí `3` (`DH1004`) không bao giờ được xét.

## 2. Truy vết tìm `DH0903` trên danh sách tuần trước

Danh sách `week`:

| Vị trí | Mã đơn | Trạng thái |
|---:|---|---|
| 0 | DH0901 | Đã giao |
| 1 | DH0902 | Đã hủy |
| 2 | DH0903 | Đang giao |

Với code cũ, điều kiện `i < len(orders) - 1` tương đương `i < 2`.

| Lượt | `i` | `checked` | Đơn đang xét | Diễn biến |
|---:|---:|---:|---|---|
| 1 | 0 | 1 | DH0901 | Không khớp; `i` tăng lên 1 |
| 2 | 1 | 1 | DH0902 (Đã hủy) | Chạy `continue`; không tăng `checked`, cũng không tăng `i` |
| 3 trở đi | 1 | 1 | DH0902 (Đã hủy) | Lặp lại vô hạn tại cùng phần tử |

Từ lượt 2, `i` không còn thay đổi. Lệnh `continue` chuyển ngay sang lượt lặp kế tiếp, bỏ qua các lệnh phía dưới nó, bao gồm `i += 1`. Vì `i` vẫn là 1 và điều kiện `1 < 2` luôn đúng nên vòng lặp không dừng.

## 3. Sửa lỗi khiến `i` luôn tiến

Trong code cũ, dòng `continue` trong nhánh đơn bị hủy là nguyên nhân bỏ qua `i += 1`.

Có thể viết lại thân vòng lặp như sau, không dùng `continue`:

```python
while i < len(orders):
    checked += 1
    if orders[i]["status"] != "Đã hủy":
        if orders[i]["code"] == code:
            return i, checked
    i += 1
```

Mỗi lượt đều tăng `i` (trừ trường hợp hàm trả về ngay khi tìm thấy). Điều kiện vòng lặp cũng phải là `i < len(orders)` để xét được phần tử cuối.

## 4. Đếm đơn đã xét

Quy ước của đề bài là tính mọi đơn được đọc, kể cả đơn đã hủy. Code cũ không tăng `checked` cho đơn đã hủy, bởi lệnh `continue` được thực hiện trước `checked += 1` ở lượt đó. Code sửa phải tăng `checked` ngay khi bắt đầu xử lý mỗi phần tử.

## 5. Tra mã đơn đã hủy DH0902

Kết quả đúng là:

```python
(None, 3)
```

Mã `DH0902` nằm ở vị trí 1 nhưng trạng thái là `Đã hủy`, nên không được trả về vị trí này. Hàm phải coi đơn đã hủy như không tồn tại đối với việc tìm mã, nhưng vẫn tính đơn đó vào số phần tử đã xét.

## 6. Số đơn đã xét (n đơn)

- **Tốt nhất: 1 đơn** — mã cần tìm nằm ở phần tử đầu tiên và phần tử đó không bị hủy.
- **Xấu nhất: n đơn** — phải duyệt hết danh sách, chẳng hạn mã không tồn tại, mã nằm ở cuối danh sách (nếu đơn đó hợp lệ), hoặc mã cần tìm chỉ xuất hiện ở đơn đã hủy.

Vì tìm kiếm tuần tự có thể phải đọc tất cả n phần tử nên số lượt xét ở trường hợp xấu nhất là n (độ phức tạp thời gian O(n)).

## 7. Ba bộ dữ liệu thử tối thiểu

| Trường hợp | Dữ liệu | Mã cần tìm | Kết quả mong đợi |
|---|---|---|---|
| Mã có | `[{"code":"A","status":"Đang giao"}, {"code":"B","status":"Đã giao"}]` | `B` | `(1, 2)` |
| Mã không có | `[{"code":"A","status":"Đang giao"}, {"code":"B","status":"Đã giao"}]` | `X` | `(None, 2)` |
| Danh sách rỗng | `[]` | `A` | `(None, 0)` |

Để kiểm tra thêm quy tắc đơn hủy, có thể dùng danh sách tuần trước: tìm `DH0902` phải cho `(None, 3)`; tìm `DH0903` phải cho `(2, 3)`.

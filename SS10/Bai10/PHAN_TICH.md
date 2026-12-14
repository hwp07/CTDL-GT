# Phân tích và thiết kế: kiểm tra thẻ định dạng

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `check_tags` | `text: str` (chuỗi mô tả sản phẩm) | `None` (bao gồm cả chuỗi rỗng, chuỗi không chứa thẻ, chuỗi có `<`/`>` không hợp lệ, thẻ tự đóng `<br/>`, thẻ hoa/thường `<B>...</B>`) | Chuỗi `str` mô tả lỗi đầu tiên gặp phải:<br>- **Bẫy 1 (Lồng sai thứ tự):** `"Thẻ </b> ở vị trí 14 không khớp với <i> ở vị trí 8"`<br>- **Bẫy 2 (Đóng không có mở):** `"Thẻ </u> ở vị trí 12 không có thẻ mở"`<br>- **Bẫy 3 (Chưa đóng):** `"Thẻ </ul> ở vị trí 28 không khớp với <li> ở vị trí 15"` hoặc `"Thẻ <i> ở vị trí 8 chưa đóng"`<br>- **Bẫy 4 (Tự đóng & chữ hoa):** `None`<br>- **Bẫy 5 (20.000 thẻ lồng sâu):** `None` (không lỗi đệ quy) |
| `review_message` | `text: str` (chuỗi mô tả sản phẩm) | Chuỗi `str` dạng `"Hợp lệ (<số thẻ> thẻ)."` (đếm tất cả thẻ hợp lệ tìm được, bao gồm cả thẻ tự đóng) | Chuỗi `str` dạng `"Từ chối: <thông báo lỗi của check_tags>"` (ở Bẫy 4 và Bẫy 5 trả về `"Hợp lệ (<số thẻ> thẻ)."`) |

## 2. Ngăn xếp lưu gì; chạy tay

- **Cấu trúc phần tử lưu trong ngăn xếp (`stack`):** Mỗi khi gặp một thẻ mở `<ten>`, ngăn xếp lưu một tuple `(ten_the_viet_thuong, vi_tri)`:
  - `ten_the_viet_thuong` (`str`): Tên thẻ đã chuẩn hóa về chữ thường (ví dụ `<B>` lưu thành `"b"`) để so sánh không phân biệt hoa thường và in ra thông báo thẻ mở bằng chữ thường theo đúng đặc tả.
  - `vi_tri` (`int`): Chỉ số của ký tự `<` của thẻ mở trong chuỗi `text` gốc, dùng để báo chính xác vị trí khi thẻ mở đó không khớp hoặc bị bỏ quên chưa đóng.
- **Chạy tay chuỗi `"<b>Giảm <i>50%</b></i>"`:**

| Thẻ (vị trí) | Ngăn xếp sau thẻ |
|---|---|
| `<b>` (0) | `[('b', 0)]` |
| `<i>` (8) | `[('b', 0), ('i', 8)]` |
| `</b>` (14) | Đỉnh ngăn xếp là `('i', 8)` không khớp với `'b'` $\rightarrow$ Dừng ngay và báo lỗi: `Thẻ </b> ở vị trí 14 không khớp với <i> ở vị trí 8` |
| `</i>` (18) | *(Không duyệt tới do đã dừng ở lỗi đầu tiên)* |

## 3. Ba kiểu sai và ba thông báo

So sánh với bài toán kiểm tra dấu ngoặc ở Lesson 02:

1. **Gặp dấu đóng nhưng ngăn xếp rỗng** (tương ứng gặp thẻ đóng `</ten>` khi `stack` đang rỗng — thừa thẻ đóng, không có thẻ mở tương ứng):
   - Thông báo: `Thẻ </ten> ở vị trí <pos> không có thẻ mở` (ví dụ: `Thẻ </u> ở vị trí 12 không có thẻ mở`).
2. **Gặp dấu đóng nhưng không khớp với dấu mở ở đỉnh ngăn xếp** (tương ứng gặp thẻ đóng `</ten_dong>` khi đỉnh ngăn xếp là `(ten_mo, pos_mo)` với `ten_dong.lower() != ten_mo` — thẻ lồng chéo thứ tự hoặc thiếu thẻ đóng bên trong):
   - Thông báo: `Thẻ </ten_dong> ở vị trí <pos_dong> không khớp với <ten_mo> ở vị trí <pos_mo>` (ví dụ: `Thẻ </b> ở vị trí 14 không khớp với <i> ở vị trí 8`).
3. **Duyệt hết chuỗi nhưng ngăn xếp vẫn còn phần tử** (tương ứng còn các thẻ mở `(ten_mo, pos_mo)` chưa được đóng):
   - Thông báo: `Thẻ <ten_mo> ở vị trí <pos_mo> chưa đóng` (ví dụ: `Thẻ <i> ở vị trí 8 chưa đóng`).

## 4. Thẻ chưa đóng: báo thẻ nào

- **Vì sao nên báo thẻ mở sau cùng (đỉnh ngăn xếp):** Theo nguyên tắc LIFO (vào sau ra trước), thẻ mở sau cùng là thẻ nằm ở lớp trong cùng và **bắt buộc phải được đóng đầu tiên** trước khi các thẻ bao bên ngoài có thể đóng lại. Chỉ ra vị trí mở sau cùng giúp người bán xác định ngay điểm bị đứt mạch lồng thẻ gần nhất để sửa mà không bị rối bởi các thẻ cha bao ngoài.
- **Phản ví dụ cho cách làm "chỉ đếm số thẻ mở và số thẻ đóng của từng tên":**
  - Mô tả: `"<b><i>Giảm giá</b></i>"`
  - Cách đếm số lượng cho kết quả **hợp lệ** vì có 1 `<b>`, 1 `</b>`, 1 `<i>`, 1 `</i>`.
  - Thực tế **sai** vì hai thẻ bị lồng chéo thứ tự (`<b>` đóng trước khi `<i>` đóng).
- **Mở rộng nếu sau này cho phép thuộc tính trong thẻ (ví dụ `<a href="...">`):**
  - **Phần phải đổi:** Hàm tách thẻ `find_tags(text)` (biểu thức/logic nhận diện chuỗi giữa `<` và `>` để chấp nhận khoảng trắng, dấu `=`, dấu nháy, ký tự thuộc tính) và bước trích xuất tên thẻ (cắt lấy phần tên đứng trước khoảng trắng đầu tiên, ví dụ `<a href="...">` $\rightarrow$ tên thẻ là `'a'`).
  - **Phần giữ nguyên:** Toàn bộ thuật toán kiểm tra cấu trúc lồng thẻ bằng ngăn xếp (`stack`), cơ chế bỏ qua thẻ tự đóng (`/>`), chuẩn hóa tên thẻ về chữ thường và định dạng 3 thông báo lỗi.

## 5. Bộ dữ liệu thử

| Mô tả | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| `"<b>Tai nghe</b> <i>chống ồn</i><br/>Pin <b>30 giờ</b>"` *(Hợp lệ + Bẫy 4 thẻ tự đóng)* | `Hợp lệ (7 thẻ).` | `Hợp lệ (7 thẻ).` |
| `"<b>Giảm <i>50%</b></i>"` *(Bẫy 1: Lồng sai thứ tự)* | `Từ chối: Thẻ </b> ở vị trí 14 không khớp với <i> ở vị trí 8` | `Từ chối: Thẻ </b> ở vị trí 14 không khớp với <i> ở vị trí 8` |
| `"Giá < 100k, </u>bảo hành 12 tháng"` *(Bẫy 2: Thẻ đóng không có thẻ mở + ký tự `<` thường)* | `Từ chối: Thẻ </u> ở vị trí 12 không có thẻ mở` | `Từ chối: Thẻ </u> ở vị trí 12 không có thẻ mở` |
| `"<B>Hàng chính hãng</b>"` *(Bẫy 4: Không phân biệt hoa thường)* | `Hợp lệ (2 thẻ).` | `Hợp lệ (2 thẻ).` |
| `"<ul><li>Màu đen<li>Màu trắng</ul>"` *(Bẫy 3: Quên đóng thẻ con trước khi đóng thẻ cha)* | `Từ chối: Thẻ </ul> ở vị trí 28 không khớp với <li> ở vị trí 15` | `Từ chối: Thẻ </ul> ở vị trí 28 không khớp với <li> ở vị trí 15` |
| `"<b>Hàng <i>mới"` *(Bẫy 3: Hết chuỗi vẫn còn thẻ chưa đóng)* | `Từ chối: Thẻ <i> ở vị trí 8 chưa đóng` | `Từ chối: Thẻ <i> ở vị trí 8 chưa đóng` |
| `"<b>" * 20000 + "x" + "</b>" * 20000` *(Bẫy 5: Lồng sâu 20.000 cấp)* | `Hợp lệ (40000 thẻ).` | `Hợp lệ (40000 thẻ).` |

## 6. Độ phức tạp

Gọi $n$ là độ dài chuỗi mô tả `text` và $t$ là số lượng thẻ hợp lệ tìm được ($t \le n / 3$):
- **Độ phức tạp thời gian:** **$O(n)$**
  - Hàm `find_tags(text)` duyệt qua chuỗi `text` một lượt để tìm các cặp `<...>` và kiểm tra `isalpha()`, tốn $O(n)$.
  - Vòng lặp kiểm tra ngăn xếp duyệt qua $t$ thẻ; mỗi thẻ được đẩy vào (`append`) hoặc lấy ra (`pop`) tối đa 1 lần với chi phí $O(1)$ mỗi thao tác, tổng tốn $O(t)$.
  - Tổng thời gian: $O(n + t) = O(n)$.
- **Độ phức tạp bộ nhớ phụ:** **$O(t)$** (hay $O(n)$ trong trường hợp xấu nhất)
  - Danh sách `tags` do `find_tags(text)` tạo ra lưu $t$ phần tử.
  - Ngăn xếp `stack` chứa tối đa $t$ phần tử trong trường hợp xấu nhất (toàn bộ là thẻ mở lồng nhau như 20.000 thẻ `<b>`).
# Phân tích và thiết kế: bỏ mọi bài của một ca sĩ

## 1. Input / Output

| Chức năng | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `add_song(code, title, artist)` | `code`: `str`<br>`title`: `str`<br>`artist`: `str` | Chuỗi `"Đã thêm: MÃ_BÀI - TÊN_BÀI - CA_SĨ"` (ví dụ: `"Đã thêm: ZM001 - Bình minh trên phố - Hoàng Lan"`) | **Bẫy 1 (khoảng trắng thừa, hoa/thường lộn xộn):** Chuẩn hóa `code` (`.strip().upper()`), `title` (`.strip()`), `artist` (`.strip().title()`) rồi mới lưu và trả về chuỗi chuẩn (ví dụ: `"Đã thêm: ZM002 - Mưa đêm - Hoàng Lan"`).<br>**Bẫy 3 & 4 (thêm sau khi xóa cuối hoặc xóa sạch):** Gắn đúng vào sau `tail` mới (hoặc khởi tạo lại `head`, `tail` nếu danh sách đang rỗng). |
| `count_by_artist(artist)` | `artist`: `str` | Số nguyên (`int`) là số lượng bài của ca sĩ đó trong danh sách (ví dụ: `3`) | **Bẫy 1 (tên ca sĩ viết hoa/thường/khoảng trắng tùy ý):** Chuẩn hóa `artist` (`.strip().title()`) trước khi so sánh.<br>**Bẫy 5 / Danh sách trống:** Trả về `0` nếu ca sĩ không có bài nào hoặc danh sách chưa có bài. |
| `remove_by_artist(artist)` | `artist`: `str` | Chuỗi `"Đã bỏ <k> bài của <Ca Sĩ>."` (với `k >= 1`) | **Bẫy 1:** Chuẩn hóa tên ca sĩ và dùng tên đã chuẩn hóa trong câu thông báo.<br>**Bẫy 2, 3, 4 (nhiều bài liền nhau ở đầu, ở cuối, xen kẽ, hoặc chiếm toàn bộ danh sách):** Gỡ hết `k` node, cập nhật đúng `head`, `tail`, `size` và trả về `"Đã bỏ <k> bài của <Ca Sĩ>."`.<br>**Bẫy 5 (ca sĩ không có bài nào hoặc danh sách trống):** Giữ nguyên danh sách và trả về `"Không có bài nào của <Ca Sĩ>."`. |
| `to_lines()` | Không có (`self`) | `list[str]` chứa các dòng đánh số từ 1: `"<stt>. MÃ_BÀI - TÊN_BÀI - CA_SĨ"` | **Danh sách trống (ban đầu hoặc sau Bẫy 4):** Trả về list gồm một phần tử `["Danh sách phát đang trống."]`. |

## 2. Giải pháp cho remove_by_artist

- **Node cần giữ khi duyệt:** Cần giữ hai con trỏ là `prev` (node đứng ngay trước node đang xét, ban đầu là `None`) và `current` (node đang xét, ban đầu là `self.head`). Vì danh sách liên kết đơn chỉ có liên kết một chiều `.next`, ta bắt buộc phải giữ `prev` để nối lại `prev.next = current.next` khi gỡ bỏ `current`.
- **Sau khi gỡ một node, con trỏ duyệt có bước tiếp không? Vì sao?**
  - **Không** bước `prev` tiến lên, chỉ cập nhật `current = current.next` (tức node kế tiếp được đôn lên vị trí ngay sau `prev`).
  - **Lý do:** Khi `current` bị gỡ ra khỏi chuỗi, node đứng ngay sau nó (`current.next`) trở thành node kế tiếp cần được kiểm tra. Nếu ta bước cả `prev` lên node vừa gỡ, liên kết sẽ bị đứt hoặc bỏ qua mất bài hát đứng liền kề ngay sau bài vừa xóa (gây sót bài ở Bẫy 2).
- **Cách xử lý các bài ở đầu danh sách:**
  - Khi `prev is None` (nghĩa là node đang xét chính là `self.head`), nếu cần gỡ node này, ta cập nhật `self.head = current.next`, sau đó chuyển `current = self.head` và giữ nguyên `prev = None`. Vòng lặp tiếp tục kiểm tra `self.head` mới nên xử lý được liên tiếp nhiều bài ở đầu danh sách.
- **Nơi xác định lại `tail`:**
  - Ngay tại thời điểm gỡ một node `current`: nếu `current.next is None` (tức node vừa bị gỡ chính là node cuối cùng hiện tại của danh sách), ta cập nhật lại `self.tail = prev`.
  - Trường hợp toàn bộ danh sách bị gỡ sạch (Bẫy 4), lúc gỡ node cuối cùng thì `prev` đang là `None`, nên câu lệnh `self.tail = prev` tự động đưa `self.tail` về `None` đồng bộ với `self.head = None`.

## 3. Chạy tay: bỏ các bài của Hoàng Lan trên ví dụ sáu bài

Danh sách ban đầu: `ZM001 (HL) -> ZM002 (HL) -> ZM003 (MK) -> ZM004 (HL) -> ZM005 (TA) -> ZM006 (TA)` (`head = ZM001`, `tail = ZM006`, `size = 6`).

| Bước | Con trỏ duyệt đang ở | Node đang xét | Gỡ hay giữ | Danh sách sau bước này |
|---|---|---|---|---|
| 1 | `prev = None`, `current = ZM001` | `ZM001` (Hoàng Lan) | **Gỡ** (ở đầu: `head = ZM002`, `current = ZM002`, `prev = None`, `size = 5`) | `ZM002 -> ZM003 -> ZM004 -> ZM005 -> ZM006` (`head = ZM002`, `tail = ZM006`) |
| 2 | `prev = None`, `current = ZM002` | `ZM002` (Hoàng Lan) | **Gỡ** (ở đầu: `head = ZM003`, `current = ZM003`, `prev = None`, `size = 4`) | `ZM003 -> ZM004 -> ZM005 -> ZM006` (`head = ZM003`, `tail = ZM006`) |
| 3 | `prev = None`, `current = ZM003` | `ZM003` (Minh Khôi) | **Giữ** (tiến cả hai: `prev = ZM003`, `current = ZM004`) | `ZM003 -> ZM004 -> ZM005 -> ZM006` (`head = ZM003`, `tail = ZM006`) |
| 4 | `prev = ZM003`, `current = ZM004` | `ZM004` (Hoàng Lan) | **Gỡ** (giữa: `ZM003.next = ZM005`, `current = ZM005`, `prev = ZM003`, `size = 3`) | `ZM003 -> ZM005 -> ZM006` (`head = ZM003`, `tail = ZM006`) |
| 5 | `prev = ZM003`, `current = ZM005` | `ZM005` (Thu An) | **Giữ** (tiến cả hai: `prev = ZM005`, `current = ZM006`) | `ZM003 -> ZM005 -> ZM006` (`head = ZM003`, `tail = ZM006`) |
| 6 | `prev = ZM005`, `current = ZM006` | `ZM006` (Thu An) | **Giữ** (tiến cả hai: `prev = ZM006`, `current = None` -> dừng) | `ZM003 -> ZM005 -> ZM006` (`head = ZM003`, `tail = ZM006`, `size = 3`) |

## 4. Mã giả của remove_by_artist

```text
HÀM remove_by_artist(artist):
    target_artist ← artist.strip().title()
    removed_count ← 0
    prev ← None
    current ← self.head

    TRONG KHI current ≠ None:
        song_artist ← tách_tên_ca_sĩ(current.value)

        NẾU song_artist == target_artist:
            next_node ← current.next

            NẾU prev == None:
                self.head ← next_node          // Gỡ node đầu danh sách
            NGƯỢC LẠI:
                prev.next ← next_node          // Gỡ node ở giữa hoặc cuối

            NẾU next_node == None:
                self.tail ← prev               // Gỡ node cuối thì lùi tail về prev

            self.size ← self.size - 1
            removed_count ← removed_count + 1
            current ← next_node                // Chỉ bước current sang node kế tiếp, giữ nguyên prev
        NGƯỢC LẠI:
            prev ← current                     // Giữ node: tiến cả prev và current
            current ← current.next

    NẾU removed_count == 0:
        TRẢ VỀ "Không có bài nào của " + target_artist + "."
    TRẢ VỀ "Đã bỏ " + removed_count + " bài của " + target_artist + "."
```

## 5. Big-O thời gian (n là số bài)

| Chức năng | Big-O | Lý do |
|---|---|---|
| `add_song` | $O(1)$ | Danh sách quản lý sẵn con trỏ `self.tail`, nên việc tạo node mới và gắn vào `self.tail.next` thực hiện trực tiếp trong thời gian hằng số, không cần duyệt danh sách. |
| `count_by_artist` | $O(n)$ | Phải duyệt tuần tự từ `self.head` qua toàn bộ $n$ node của danh sách để kiểm tra tên ca sĩ từng bài. |
| `remove_by_artist` | $O(n)$ | Chỉ duyệt qua danh sách đúng một lần từ `self.head` đến hết; thao tác nối lại con trỏ `.next` tại mỗi node bị gỡ tốn $O(1)$. |
| `to_lines` | $O(n)$ | Phải duyệt qua toàn bộ $n$ node để tạo chuỗi có đánh số và đưa vào danh sách kết quả. |

Cách "tìm và bỏ một bài" lặp lại nhiều lần tốn **$O(n^2)$**, vì mỗi lần gọi thao tác "tìm và bỏ một bài" phải duyệt từ `self.head` để tìm bài phù hợp (tốn tối đa $O(n)$ bước); trong trường hợp xấu nhất khi toàn bộ $n$ bài trong danh sách đều của ca sĩ cần xóa, thao tác này phải chạy $n$ lần nên tổng chi phí là $n \times O(n) = O(n^2)$.
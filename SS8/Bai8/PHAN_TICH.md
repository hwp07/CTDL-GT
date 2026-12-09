# Phân tích lỗi: nút "Bài trước" và "Bài tiếp theo"

## 1. current ở đâu sau play_first() và next_song()? prev_song() hiện tại dời theo liên kết nào?
- Sau `play_first()`, `current` đang ở node `ZM001`.
- Sau `next_song()`, `current` đang ở node `ZM002`.
- Lệnh `prev_song()` hiện tại đang dời `current` theo liên kết `next` (`self.current = self.current.next`), dẫn tới node `ZM003` (đi tiếp thay vì lùi lại).

## 2. Dòng lệnh cần sửa trong prev_song
- Cần sửa dòng lệnh:
  ```python
  self.current = self.current.next
  ```
  thành:
  ```python
  self.current = self.current.prev
  ```

## 3. Lần bấm "Bài trước" thứ hai: current thành gì? Vì sao AttributeError?
- Ở lần bấm "Bài trước" thứ hai trong kịch bản lỗi, `current` đang đứng ở `ZM003`. Do `prev_song()` gọi `self.current = self.current.next` mà `ZM003.next` là `None`, nên sau lệnh gán, `current` có giá trị là `None`.
- Ngay sau đó, câu lệnh `return "Đang phát: " + self.current.value` cố gắng truy cập thuộc tính `.value` của `None` (`NoneType`), dẫn tới lỗi `AttributeError: 'NoneType' object has no attribute 'value'`.

## 4. Vì sao phải kiểm tra biên trước khi dời current?
- Sau lỗi đó (khi `current` bị gán thành `None`), trình phát hoàn toàn mất dấu bài đang phát và không thể khôi phục lại vị trí trước đó.
- Vì vậy, bắt buộc phải kiểm tra biên **trước khi** dời `current`. Nếu đã ở đầu hoặc cuối danh sách, ta giữ nguyên `current` tại vị trí hợp lệ và trả về thông báo phù hợp, tránh việc con trỏ đi vượt ra ngoài danh sách thành `None`.

## 5. Điều kiện "đang ở bài cuối", "đang ở bài đầu" chỉ dùng current
- Đang ở bài đầu: `self.current.prev is None`
- Đang ở bài cuối: `self.current.next is None`

## 6. Trình phát mới mở: current là gì? next_song() báo lỗi gì?
- Với trình phát mới mở, `current` có giá trị là `None`.
- Hàm `next_song()` của mã hiện tại sẽ báo lỗi `AttributeError: 'NoneType' object has no attribute 'next'` ngay tại dòng đầu tiên bên trong hàm (`self.current = self.current.next`).

## 7. play_first() khi danh sách chưa có bài: hiện tại làm gì, sửa thế nào?
- **Hiện tại:** `play_first()` gán `self.current = self.head` (tức là `None`), sau đó gọi `self.current.value` và gây ra lỗi `AttributeError: 'NoneType' object has no attribute 'value'`.
- **Cách sửa:** Kiểm tra xem danh sách có trống không (`if self.head is None:`). Nếu trống thì trả về ngay chuỗi `"Danh sách phát đang trống."` mà không gán lại `self.current`.

## 8. Số bước mỗi lần bấm nút; nếu là danh sách liên kết đơn thì nút "Bài trước" tốn bao nhiêu?
- Với **danh sách liên kết đôi**: Mỗi lần bấm nút ("Bài trước" hoặc "Bài tiếp theo") chỉ tốn đúng **1 bước ($O(1)$)**, bất kể danh sách có 3 bài hay 3.000 bài, vì mỗi node đều có sẵn con trỏ `prev` và `next`.
- Với **danh sách liên kết đơn**: Nút "Bài trước" sẽ tốn **$O(n)$ bước** (tối đa duyệt qua gần toàn bộ danh sách), vì mỗi node chỉ có liên kết một chiều `next`. Để tìm bài đứng trước `current`, chương trình phải duyệt lại từ đầu danh sách (`head`) cho đến khi gặp node có `node.next == current`.

## Bảng trạng thái (nên điền)

| Thao tác | current trước | current sau | Thông báo trả về |
|---|---|---|---|
| play_first() | None | ZM001 | Đang phát: ZM001 |
| next_song() | ZM001 | ZM002 | Đang phát: ZM002 |
| prev_song() | ZM002 | ZM001 | Đang phát: ZM001 |
| prev_song() | ZM001 | ZM001 | Đã ở bài đầu, không thể lùi. |
| next_song() ở ZM003 | ZM003 | ZM003 | Đã ở bài cuối, không thể chuyển tiếp. |
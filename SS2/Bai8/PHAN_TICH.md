# Phân tích lỗi: xem lịch sử đơn hàng theo trang

## 1. Công thức số trang

Với 7 đơn và 3 đơn mỗi trang, `7 // 3 = 2` (chia lấy phần nguyên làm tròn xuống nên bị thiếu mất trang cuối chứa `DH8001`).

| Số đơn | n_orders // size | Số trang đúng |
|---|---|---|
| 6 | 2 | 2 |
| 7 | 2 | 3 |
| 0 | 0 | 0 |

Công thức làm tròn lên (chỉ dùng phép tính số nguyên, với `size > 0` và `n_orders >= 0`):
- `(n_orders + size - 1) // size`
- Kiểm tra:
  - 6 đơn: `(6 + 3 - 1) // 3 = 8 // 3 = 2`
  - 7 đơn: `(7 + 3 - 1) // 3 = 9 // 3 = 3`
  - 0 đơn: `(0 + 3 - 1) // 3 = 2 // 3 = 0`

## 2. start của trang 1 và công thức đúng

- Với trang 1 (`page = 1`, `size = 3`), mã hiện tại tính `start = 1 * 3 = 3` nên đã bỏ qua 3 đơn đầu tiên của `newest_first` (`DH8007`, `DH8006`, `DH8005`).
- Đơn mới nhất (`DH8007`) nằm ở vị trí `0` trong `newest_first`.
- Vì `page` tính từ 1, trang 1 ứng với `0` đơn đã đi qua, nên công thức đúng là: `start = (page - 1) * size`.

## 3. Vì sao trang 0 hiện đơn; điều kiện cần kiểm tra

- Khi `page = 0`, mã cũ tính `start = 0 * 3 = 0`, nên `newest_first[0:3]` trả về 3 đơn mới nhất (`DH8007`, `DH8006`, `DH8005`). Nếu `page` âm, chỉ số âm trong Python lại đếm ngược từ cuối list.
- Trước khi lấy đơn, cần kiểm tra điều kiện trang hợp lệ: `page >= 1` (và `size > 0`, `page <= total_pages(len(orders), size)`, hoặc chỉ số đơn mới nhất của trang `newest_idx >= 0`). Nếu không thỏa mãn thì trả về `[]`.

## 4. Bộ nhớ phụ của orders[::-1]

- Với khách có 50.000 đơn, lát cắt `orders[::-1]` tạo ra một list mới gồm toàn bộ **50.000** phần tử.
- Bộ nhớ phụ của `get_page` hiện tại là **$O(n)$** (với $n$ là tổng số đơn).

## 5. Vị trí đơn mới nhất của trang page; chạy tay trang 2

- Danh sách `orders` có $n$ phần tử (chỉ số từ `0` đến `n - 1`, từ cũ đến mới).
- Đơn mới nhất của trang `page` nằm ở vị trí: `newest_idx = n - 1 - (page - 1) * size`.
- Từ vị trí này, đi lùi tối đa `size` phần tử (dừng ở `oldest_idx = max(0, newest_idx - size + 1)`).

Chạy tay với trang 2 (`n = 7`, `size = 3`):
- `newest_idx = 7 - 1 - (2 - 1) * 3 = 3`
- `oldest_idx = max(0, 3 - 3 + 1) = 1`

| Lượt | i | Đơn thêm vào kết quả |
|---|---|---|
| 1 | 3 | `DH8004` |
| 2 | 2 | `DH8003` |
| 3 | 1 | `DH8002` |

Kết quả trả về: `['DH8004', 'DH8003', 'DH8002']`.

## 6. Bảng độ phức tạp

| | Thời gian | Bộ nhớ phụ |
|---|---|---|
| Trước khi sửa | $O(n)$ | $O(n)$ |
| Sau khi sửa | $O(\text{size})$ | $O(\text{size})$ |

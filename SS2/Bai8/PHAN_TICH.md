# PHAN_TICH.md

## 1. Số trang

`7 // 3 = 2`, phép chia lấy phần nguyên làm thiếu trang cuối. Công thức làm tròn lên, chỉ dùng số nguyên:

```python
(n_orders + size - 1) // size
```

Với `size = 3`: 6 đơn → 2 trang; 7 đơn → 3 trang; 0 đơn → 0 trang.

## 2. Sai vị trí bắt đầu

Code cũ dùng `start = page * size`. Với trang 1, `start = 3`, trong khi đơn mới nhất ở vị trí `0` của `newest_first`. Công thức đúng với chỉ số trang bắt đầu từ 0 là `start = (page - 1) * size`.

Trang 0 được lấy vì code không kiểm tra số trang hợp lệ; `start = 0` nên trả về 3 phần tử đầu của list đảo. Cần kiểm tra `page < 1` hoặc `page > total_pages(...)` trước khi lấy.

## 3. Bộ nhớ do đảo list

`orders[::-1]` tạo bản sao gồm 50.000 phần tử khi khách có 50.000 đơn. Bộ nhớ phụ của cách cũ là O(n).

## 4. Cách lấy trang mà không đảo hay sao chép cả danh sách

Với `page` hợp lệ, vị trí đơn mới nhất của trang trong `orders` là:

```python
end = n_orders - (page - 1) * size
start = max(0, end - size)
```

Lấy các phần tử từ `end - 1` lùi về `start`, rồi append vào list kết quả.

Ví dụ trang 2, 7 đơn, size 3: `end = 7 - 3 = 4`, `start = 1`. Đọc vị trí 3, 2, 1: `DH8004`, `DH8003`, `DH8002`.

## 5. Big-O

| Phiên bản | Thời gian | Bộ nhớ phụ |
|---|---|---|
| Trước sửa | O(n + size) (đảo toàn bộ list O(n), lấy lát cắt O(size)) | O(n + size), thực tế O(n) |
| Sau sửa | O(size) | O(size) |

Với `size` cố định, phiên bản mới không cần duyệt hay sao chép toàn bộ n đơn.

## 6. Kiểm thử

- 6 đơn, size 3 → 2 trang.
- 7 đơn, size 3 → 3 trang.
- 0 đơn, size 3 → 0 trang.
- Trang 2 của 7 đơn, size 3 → `['DH8004', 'DH8003', 'DH8002']`.
- Trang 0 hoặc trang vượt tổng số trang → `[]`.

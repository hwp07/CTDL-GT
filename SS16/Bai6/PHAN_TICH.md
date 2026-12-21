# Phân tích và thiết kế: giỏ hàng Hasaki

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem giỏ | Không (`str` chọn `1`) | `SRM0101 x2, TONER22 x1` (hoặc `Giỏ trống.`) | Không có |
| 2. Thêm sản phẩm | `str` dạng `SKU xSỐ` | `Giỏ có <SKU> x<SỐ_MỚI>.` | `Lỗi: Dòng sản phẩm sai dạng: <dòng>` / `Lỗi: Mỗi sản phẩm tối đa 50 cái: <SKU>` |
| 3. Bỏ sản phẩm | `str` SKU | `Đã bỏ 1 sản phẩm.` | `Lỗi: Giỏ không có <SKU>` |
| 4. Dán nhiều dòng | `str` các dòng cách nhau `;` | `Đã gộp <k> dòng. Giỏ có <m> sản phẩm.` | `Lỗi: Dòng sản phẩm sai dạng: <dòng>` / `Lỗi: Mỗi sản phẩm tối đa 50 cái: <SKU>` (giỏ giữ nguyên) |
| 5. Đo bộ nhớ | `SIZES = (1000, 10000, 100000)` | Bảng `n \| list (byte) \| set (byte) \| dict (byte)` | Không có |
| 6. Thoát | `str` chọn `6` | `Đã lưu giỏ hàng. Tạm biệt!` | Menu sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.` |

## 2. Luồng chương trình

1. Khởi tạo `cart = {"SRM0101": 2, "TONER22": 1}` và lặp vô hạn hiển thị menu.
2. Đọc lựa chọn `1..6`; nếu sai thì in thông báo lỗi lựa chọn và lặp lại.
3. Với chức năng `2`, `3`, `4`: gọi hàm nghiệp vụ trong `gio_hang.py`, bắt `ValueError` để in `Lỗi: <thông báo>` mà không làm sập chương trình.
4. Với `merge_lines`: tách theo `;`, kiểm tra cú pháp và giới hạn `50` trên bản sao `pending` trước; chỉ ghi đè `cart` khi toàn bộ hợp lệ.
5. Với `5`: gọi `memory_report(SIZES)` và in bảng `sys.getsizeof` của vùng chứa.
6. Với `6`: in lời chào kết thúc và thoát hàm `main()`.

## 3. Số đo bộ nhớ trên máy của bạn

*(Chạy `python main.py` -> chọn `5` trên máy của bạn để điền số thực tế; tham chiếu Python 3.13 từ đề bài:)*

| n | list (byte) | set (byte) | dict (byte) |
|---|---|---|---|
| 1000 | 8856 | 32984 | 26032 |
| 10000 | 85176 | 524504 | 207616 |
| 100000 | 800984 | 4194520 | 3844864 |

## 4. Dict so với list các cặp

- **Giữ thứ tự thêm lần đầu:** Từ Python 3.7+, `dict` bảo toàn thứ tự chèn khóa; khi cập nhật khóa đã có (`cart[sku] = new_qty`), vị trí khóa không đổi.
- **Độ phức tạp mỗi lần thêm/gộp:**
  - `dict`: trung bình $O(1)$ nhờ bảng băm (hash table).
  - `list` các cặp `(sku, qty)`: phải quét tuyến tính $O(n)$ để kiểm tra trùng; với $100{,}000$ thao tác trên giỏ sỉ sẽ chậm hơn nhiều.

## 5. Đánh đổi bộ nhớ và tốc độ

- `set` và `dict` thường tốn bộ nhớ vùng chứa gấp vài lần `list` (do bảng băm có hệ số tải và slot trống/đã xóa).
- Với bài toán giỏ hàng/đơn sỉ có hàng chục nghìn SKU và yêu cầu phản hồi nhanh, **đổi bộ nhớ lấy tốc độ là đáng** vì tránh được độ trễ $O(n^2)$ khi gộp dữ liệu.
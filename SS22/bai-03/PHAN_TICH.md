# Phân tích và thiết kế: lọc sản phẩm theo giá Nguyễn Kim

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem danh mục | Chọn `1` (`str`) | Từng dòng `<stt>. <mã> \| <tên> \| <giá>` và `Có <n> sản phẩm` | Danh mục rỗng: chỉ in `Có 0 sản phẩm` |
| 2. Lọc theo giá | Chọn `2`, chọn kiểu lọc `1..4`, nhập `low`/`high` hoặc `price` (`str` số nguyên `0..200.000.000`) | Danh sách sản phẩm thỏa điều kiện (gồm cả hai đầu khi lọc khoảng) và `Có <k> sản phẩm` | - `low > high`: `Lỗi: Khoảng giá không hợp lệ: <từ> - <đến>`<br>- Khoảng rỗng: `Có 0 sản phẩm`<br>- Giá sai: `Lỗi: Giá phải là số nguyên từ 0 đến 200000000`<br>- Lựa chọn lọc ngoài `1..4`: `Lỗi: Lựa chọn lọc phải từ 1 đến 4` |
| 3. Gợi ý theo ngân sách | Chọn `3`, nhập `budget` (`str`) | `Vừa túi tiền nhất: <sp>` và `Rẻ nhất vượt ngân sách: <sp>` | - Ngân sách nhỏ hơn mọi giá: dòng đầu `không có`<br>- Ngân sách lớn hơn hoặc bằng mọi giá: dòng sau `không có`<br>- Danh mục rỗng: cả hai đều `không có`<br>- Giá sai: `Lỗi: Giá phải là số nguyên từ 0 đến 200000000` |
| 4. Thêm sản phẩm | Chọn `4`, nhập `price_text`, `code`, `name` (`str`) | `Đã thêm <mã> ở vị trí <i>` (từ 1), đứng đúng thứ tự `(giá, mã)` | - Giá sai: `Lỗi: Giá phải là số nguyên từ 0 đến 200000000`<br>- Mã sai định dạng: `Lỗi: Mã sản phẩm phải có dạng NK và 4 chữ số`<br>- Trùng mã: `Lỗi: Mã sản phẩm đã có: <mã>`<br>- Tên ngoài `1..40` ký tự: `Lỗi: Tên sản phẩm phải có từ 1 đến 40 ký tự` |
| 5. Thoát | Chọn `5` (`str`) | `Danh mục có <n> sản phẩm. Tạm biệt!` và kết thúc | Nhập ngoài `1..5`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình và menu phụ

```plaintext
B1: Khởi tạo catalog = make_catalog(), codes = {mã trong catalog}.
B2: Lặp vô hạn:
    - In menu chính (1..5), đọc lựa chọn.
    - Nếu 1: gọi show_rows(catalog).
    - Nếu 2: gọi filter_menu(catalog):
        + In menu phụ (1: trong khoảng, 2: dưới mức, 3: từ mức trở lên, 4: quay lại).
        + Nếu 1: đọc low, high qua check_price -> show_rows(in_range(...)).
        + Nếu 2: đọc price qua check_price -> show_rows(below(...)).
        + Nếu 3: đọc price qua check_price -> show_rows(at_least(...)).
        + Nếu 4: quay lại menu chính.
        + Khác: ném ValueError("Lựa chọn lọc phải từ 1 đến 4").
    - Nếu 3: đọc budget qua check_price -> gọi suggest(catalog, budget) -> in 2 dòng gợi ý.
    - Nếu 4: đọc giá, mã, tên -> gọi add_product(...) -> in "Đã thêm <mã> ở vị trí <pos + 1>".
    - Nếu 5: in "Danh mục có <n> sản phẩm. Tạm biệt!" và thoát vòng lặp.
    - Khác: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.".
    - Mọi ValueError ở các bước trên đều được bắt và in "Lỗi: <thông báo>".
```

## 3. Mốc tìm cho bisect; bảng vị trí trên dữ liệu mẫu

- **Vì sao `(giá,)` đứng trước mọi sản phẩm cùng giá?**
  Trong Python, hai tuple được so sánh từng phần tử từ trái sang phải; nếu phần tử đầu bằng nhau, tuple ngắn hơn đứng trước tuple dài hơn. Do đó với mọi sản phẩm `(giá, mã, tên)` cùng mức `giá`, ta luôn có `(giá,) < (giá, mã, tên)`. Vì vậy `bisect_left(catalog, (giá,))` luôn trả về chỉ số của phần tử **đầu tiên** có giá `>= giá`.
- **Mốc tìm của từng truy vấn**:
  - `in_range(catalog, low, high)`: `start = bisect_left(catalog, (low,))`, `end = bisect_left(catalog, (high + 1,))`, kết quả `catalog[start:end]`.
  - `below(catalog, price)`: `end = bisect_left(catalog, (price,))`, kết quả `catalog[:end]`.
  - `at_least(catalog, price)`: `start = bisect_left(catalog, (price,))`, kết quả `catalog[start:]`.
  - `suggest(catalog, budget)`: `idx = bisect_left(catalog, (budget + 1,))`; sản phẩm vừa túi tiền nhất là `catalog[idx - 1]` (nếu `idx > 0`), rẻ nhất vượt ngân sách là `catalog[idx]` (nếu `idx < len(catalog)`).
  - `add_product`: `pos = bisect_left(catalog, (price, norm_code, clean_name))` để chèn đúng thứ tự `(giá, mã)`.

- **Bảng vị trí các mốc trên dữ liệu mẫu `make_catalog()`** (8 phần tử, chỉ số `0..7`):

| Mốc tìm | `bisect_left(catalog, (mốc,))` | Ý nghĩa trên dữ liệu mẫu |
|---|---|---|
| `3.990.000` | `1` | Đứng ngay trước `NK1002` (`3.990.000đ`, chỉ số 1) |
| `4.000.000` | `3` | Đứng ngay sau `NK1005` (`3.990.000đ`, chỉ số 2), trước `NK1001` (`6.490.000đ`, chỉ số 3) |
| `8.990.000` | `4` | Đứng ngay trước `NK1004` (`8.990.000đ`, chỉ số 4) |
| `9.000.000` | `6` | Đứng ngay sau `NK1008` (`8.990.000đ`, chỉ số 5), trước `NK1003` (`12.990.000đ`, chỉ số 6) |

## 4. Mốc "giá đến + 1"

- Giá sản phẩm là số nguyên, nên mọi sản phẩm có giá `<= high` đều có giá `< high + 1`. Vì `(high + 1,)` đứng trước mọi bộ có giá `high + 1`, `bisect_left(catalog, (high + 1,))` trả về đúng vị trí ngay sau phần tử cuối cùng có giá `<= high`.
- **`bisect_right(catalog, (high,))` sai ở đâu?**: Vì tuple 1 phần tử `(high,)` luôn **nhỏ hơn** mọi tuple 3 phần tử `(high, mã, tên)`, nên `bisect_right(catalog, (high,))` cũng đứng **trước** tất cả sản phẩm có giá bằng `high` (trả về cùng vị trí với `bisect_left(catalog, (high,))`), dẫn đến bỏ sót toàn bộ các sản phẩm có giá đúng bằng `high`.

## 5. Big-O

Gọi $n$ là số sản phẩm trong danh mục và $k$ là số sản phẩm trả về:
- **`bisect_left`**: $O(\log n)$ phép so sánh.
- **Lát cắt `catalog[start:end]`** (`in_range`, `below`, `at_least`): tìm biên $O(\log n)$, sao chép lát cắt $O(k)$ → tổng $O(\log n + k)$ thời gian và $O(k)$ bộ nhớ phụ.
- **`suggest`**: chỉ dùng một lần `bisect_left` và truy cập chỉ số trực tiếp → $O(\log n)$ thời gian, $O(1)$ bộ nhớ phụ.
- **`add_product`**: kiểm tra trùng mã trong `codes` (set) tốn $O(1)$ trung bình, tìm vị trí `bisect_left` tốn $O(\log n)$, nhưng `catalog.insert(pos, item)` phải dịch chuyển các phần tử phía sau → $O(n)$ thời gian, $O(1)$ bộ nhớ phụ.

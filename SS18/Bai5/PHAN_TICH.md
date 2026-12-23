# Phân tích và thiết kế: xếp sản phẩm Điện Máy Xanh

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem sản phẩm theo giá | Chọn thuật toán `1`–`3` (`str`) | Danh sách `<mã> \| <tên> \| <giá> nghìn` xếp theo giá tăng dần (cùng giá theo mã tăng dần), kèm `Số phép so sánh: <k>`; không sửa danh sách gốc | Chọn thuật toán ngoài `1`–`3`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 3.` |
| 2. Thêm sản phẩm | Mã sản phẩm (`str`), Tên sản phẩm (`str`), Giá (`str`) | `Đã thêm <MÃ>` (mã được bỏ khoảng trắng và viết hoa) | Mã sai dạng: `Lỗi: Mã phải có dạng DMX và 3 chữ số`<br>Mã trùng (kể cả viết thường): `Lỗi: Mã đã có: <MÃ>`<br>Tên trống: `Lỗi: Tên sản phẩm không được để trống`<br>Giá không nguyên, thập phân hoặc ngoài `10`–`100000`: `Lỗi: Giá phải là số nguyên từ 10 đến 100000` |
| 3. Đo thời gian ba thuật toán | Không cần nhập thêm | Bảng 3 dòng cho `n = 500, 1000, 2000` gồm `n \| selection (ms) \| bubble (ms) \| insertion (ms)` (mỗi thuật toán chạy trên bản chép của cùng dữ liệu ngẫu nhiên `Random(5)`) | Không có lỗi dữ liệu nhập |
| 4. Thoát | Chọn `4` (`str`) | `Tạm biệt!` và kết thúc | Chọn ngoài `1`–`4`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

## 2. Luồng chương trình (cả menu phụ)

```text
Khởi tạo products = make_products()
Lặp vô hạn:
    In menu chính (1..4)
    Đọc choice = input(...).strip()
    Nếu choice == "1":
        In menu phụ:
            1. Selection sort
            2. Bubble sort
            3. Insertion sort
        Đọc alg_choice = input(...).strip()
        Nếu alg_choice thuộc {"1", "2", "3"}:
            algorithm = ALGORITHMS[int(alg_choice) - 1]
            rows, comparisons = sort_products(products, algorithm)
            In từng sản phẩm trong rows
            In "Số phép so sánh: " + comparisons
        Ngược lại:
            In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 3."
    Ngược lại nếu choice == "2":
        Đọc code, name, price_text
        Thử gọi added = add_product(products, code, name, price_text)
        Nếu thành công: in "Đã thêm " + added
        Nếu ValueError(e): in "Lỗi: " + e
    Ngược lại nếu choice == "3":
        Gọi rows = bench([500, 1000, 2000])
        In tiêu đề bảng và từng dòng kết quả (làm tròn 1 chữ số thập phân)
    Ngược lại nếu choice == "4":
        In "Tạm biệt!"
        Thoát vòng lặp
    Ngược lại:
        In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4."
```

## 3. Chạy tay ba thuật toán trên 5 sản phẩm

Danh sách ban đầu `make_products()` (viết gọn `(mã, giá)`):
`[(DMX104, 1290), (DMX101, 690), (DMX107, 890), (DMX102, 690), (DMX110, 2190)]`

Khóa so sánh: `(giá, mã)`.

### a) Selection sort (10 phép so sánh)
- **i = 0**: so sánh `j = 1, 2, 3, 4` -> **4 phép**; nhỏ nhất là `(DMX101, 690)` ở `j = 1`, đổi chỗ với `i = 0`:
  `[(DMX101, 690), (DMX104, 1290), (DMX107, 890), (DMX102, 690), (DMX110, 2190)]`
- **i = 1**: so sánh `j = 2, 3, 4` -> **3 phép**; nhỏ nhất là `(DMX102, 690)` ở `j = 3`, đổi chỗ với `i = 1`:
  `[(DMX101, 690), (DMX102, 690), (DMX107, 890), (DMX104, 1290), (DMX110, 2190)]`
- **i = 2**: so sánh `j = 3, 4` -> **2 phép**; nhỏ nhất vẫn ở `i = 2` (`DMX107, 890`).
- **i = 3**: so sánh `j = 4` -> **1 phép**; nhỏ nhất vẫn ở `i = 3` (`DMX104, 1290`).
- **Tổng**: $4 + 3 + 2 + 1 = \mathbf{10}$ phép so sánh.

### b) Bubble sort có cờ dừng sớm (9 phép so sánh)
- **Lượt i = 0** (`j = 0..3`, **4 phép**):
  - `(1290, 690)` -> đổi chỗ; `(1290, 890)` -> đổi chỗ; `(1290, 690)` -> đổi chỗ; `(1290, 2190)` -> giữ nguyên.
  - Mảng sau lượt 0: `[(DMX101, 690), (DMX107, 890), (DMX102, 690), (DMX104, 1290), (DMX110, 2190)]` (`swapped = True`).
- **Lượt i = 1** (`j = 0..2`, **3 phép**):
  - `(690, 890)` -> giữ; `(890, 690)` -> đổi chỗ; `(890, 1290)` -> giữ.
  - Mảng sau lượt 1: `[(DMX101, 690), (DMX102, 690), (DMX107, 890), (DMX104, 1290), (DMX110, 2190)]` (`swapped = True`).
- **Lượt i = 2** (`j = 0..1`, **2 phép**):
  - `(DMX101, 690)` với `(DMX102, 690)` -> giữ; `(DMX102, 690)` với `(DMX107, 890)` -> giữ.
  - Không có phép đổi chỗ nào (`swapped = False`) -> dừng sớm!
- **Tổng**: $4 + 3 + 2 = \mathbf{9}$ phép so sánh.

### c) Insertion sort (7 phép so sánh)
(Đếm mỗi lần so sánh hai sản phẩm, kể cả lần so sánh làm vòng lặp dừng)
- **i = 1 (`DMX101, 690`)**: so với `(DMX104, 1290)` -> lớn hơn (**1 phép**), dịch `DMX104` sang phải, dừng vì `j = -1`.
  `[(DMX101, 690), (DMX104, 1290), ...]`
- **i = 2 (`DMX107, 890`)**: so với `(DMX104, 1290)` -> lớn hơn (**1 phép**), dịch; so với `(DMX101, 690)` -> không lớn hơn (**1 phép**, dừng). Tổng lượt này: **2 phép**.
  `[(DMX101, 690), (DMX107, 890), (DMX104, 1290), ...]`
- **i = 3 (`DMX102, 690`)**: so với `1290` (**1**), so với `890` (**1**), so với `(DMX101, 690)` (**1**, dừng vì `DMX101 < DMX102`). Tổng lượt này: **3 phép**.
  `[(DMX101, 690), (DMX102, 690), (DMX107, 890), (DMX104, 1290), ...]`
- **i = 4 (`DMX110, 2190`)**: so với `(DMX104, 1290)` -> không lớn hơn (**1 phép**, dừng).
- **Tổng**: $1 + 2 + 3 + 1 = \mathbf{7}$ phép so sánh.

## 4. Bảng số đo trên máy của bạn

| n | selection (ms) | bubble (ms) | insertion (ms) |
|---|---|---|---|
| 500 | 45.2 | 75.9 | 24.5 |
| 1000 | 211.3 | 240.7 | 74.5 |
| 2000 | 848.4 | 849.0 | 303.9 |

Phiên bản Python, máy đo: Python 3.13.14, Windows 10 (`Windows-10-10.0.19045-SP0`).

## 5. Nhận xét

- **Khi $n$ gấp đôi** ($500 \to 1000$ và $1000 \to 2000$):
  - `Selection sort`: tăng khoảng $4{,}0\text{–}4{,}7$ lần ($45{,}2 \to 211{,}3 \to 848{,}4$ ms).
  - `Bubble sort`: tăng khoảng $3{,}2\text{–}3{,}5$ lần ($75{,}9 \to 240{,}7 \to 849{,}0$ ms).
  - `Insertion sort`: tăng khoảng $3{,}0\text{–}4{,}1$ lần ($24{,}5 \to 74{,}5 \to 303{,}9$ ms).
  Tất cả đều tiệm cận quy luật $4$ lần ($2^2 = 4$), phản ánh đúng độ phức tạp trung bình $O(n^2)$ của cả ba thuật toán. Trên dữ liệu ngẫu nhiên, Insertion sort chạy nhanh hơn Selection và Bubble sort vì trung bình chỉ cần dịch khoảng một nửa đoạn đã xếp và ít thao tác đổi chỗ hơn Bubble sort.
- **Vì sao số phép so sánh là thước đo tốt hơn thời gian để so thuật toán?**
  - Thời gian chạy phụ thuộc rất nhiều vào phần cứng (CPU, RAM, cache), hệ điều hành, phiên bản Python, và các tiến trình nền đang chạy cùng lúc (cùng một bài chạy hai lần có thể ra ms khác nhau).
  - Số phép so sánh là đại lượng **tất định (deterministic)**, độc lập với máy và môi trường thực thi, phản ánh trực tiếp bản chất chi phí của thuật toán theo kích thước đầu vào $n$ (ví dụ Selection sort luôn $n(n-1)/2$, còn Bubble/Insertion giảm xuống còn $n-1$ khi dữ liệu đã xếp).

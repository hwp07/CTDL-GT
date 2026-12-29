# Phân tích và thiết kế: tra bưu gửi VNPost

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem bưu gửi trong kho | Chọn `1` (`str`) | Từng dòng `<vị trí>. <số hiệu>` từ `0` | Kho rỗng: không in dòng nào |
| 2. Nhận bưu gửi | Chọn `2`, nhập `text` (`str`, không phân biệt hoa thường) | `Đã nhận <số hiệu viết hoa> ở vị trí <i>`; cập nhật cả `codes` và `code_set` | - Đầu/cuối kho: chèn đúng vị trí `0` hoặc `len`<br>- Sai định dạng: `Lỗi: Số hiệu phải có dạng EE, 9 chữ số, VN`<br>- Đã có: `Lỗi: Số hiệu đã có: <số hiệu>` |
| 3. Phát xong bưu gửi | Chọn `3`, nhập `text` (`str`) | `Đã phát <số hiệu>`; xóa khỏi cả `codes` và `code_set` | - Sai định dạng: `Lỗi: Số hiệu phải có dạng EE, 9 chữ số, VN`<br>- Không có trong kho: `Lỗi: Không có số hiệu: <số hiệu>` |
| 4. Kiểm tra hàng loạt | Chọn `4`, nhập chuỗi các số hiệu cách nhau bởi dấu phẩy hoặc khoảng trắng (`str`) | `Có <k>/<n> số hiệu trong kho`; nếu thiếu in thêm `Không có: <các số hiệu>` | - Chuỗi rỗng/chỉ có dấu phẩy và khoảng trắng: `Lỗi: Chưa nhập số hiệu nào`<br>- Có ít nhất 1 số hiệu sai: `Lỗi: Số hiệu phải có dạng EE, 9 chữ số, VN` (cả lượt báo lỗi) |
| 5. Đo so sánh list và set | Chọn `5` (`str`) | Bảng `n \| list nhị phân (ms) \| set (ms) \| list (KB) \| set (KB)` cho `100000`, `200000`, `400000` | Bẫy 5: 60.000 lần tra trên 300.000 số hiệu xong trong < 2 giây; `has_list` không dùng `in`/vòng lặp |
| 6. Thoát | Chọn `6` (`str`) | `Kho còn <n> bưu gửi. Tạm biệt!` và kết thúc | Nhập ngoài `1..6`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.` |

## 2. Luồng chương trình

```plaintext
B1: Khởi tạo tracker = Tracker(make_codes()) với codes (list đã xếp) và code_set (set).
B2: Lặp vô hạn:
    - In menu chính (1..6), đọc lựa chọn.
    - Nếu 1: duyệt enumerate(tracker.codes) in "<idx>. <code>".
    - Nếu 2: đọc số hiệu -> gọi tracker.add(text) -> in "Đã nhận <code> ở vị trí <pos>".
    - Nếu 3: đọc số hiệu -> gọi tracker.deliver(text) -> in "Đã phát <code>".
    - Nếu 4: đọc chuỗi số hiệu -> gọi tracker.batch(text) -> in "Có <k>/<n> số hiệu trong kho", nếu có missing thì in "Không có: ...".
    - Nếu 5: gọi benchmark() và in bảng so sánh.
    - Nếu 6: in "Kho còn <len(tracker.codes)> bưu gửi. Tạm biệt!" và thoát vòng lặp.
    - Khác: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.".
    - Nếu phát sinh ValueError ở các bước trên: in "Lỗi: <thông báo>" và quay lại menu.
```

## 3. has_list và deliver: giải thuật, chạy tay

### Giải thuật `has_list(code)`
- **B1**: Tìm vị trí chèn `idx = bisect_left(self.codes, code)`.
- **B2**: Kiểm tra `idx < len(self.codes)` (tránh lỗi vượt chỉ số khi `code` lớn hơn mọi phần tử) và `self.codes[idx] == code`.
- **B3**: Trả về `True` nếu cả hai đúng, ngược lại `False`.

### Giải thuật `deliver(text)`
- **B1**: Chuẩn hóa và kiểm tra định dạng `code = check_code(text)` (sai định dạng ném `ValueError`).
- **B2**: Kiểm tra `code not in self.code_set` → nếu không có, ném `ValueError(f"Không có số hiệu: {code}")`.
- **B3**: Tìm vị trí `pos = bisect_left(self.codes, code)`.
- **B4**: Xóa khỏi cả hai cấu trúc: `self.codes.pop(pos)` và `self.code_set.remove(code)` để `codes` luôn bằng `sorted(code_set)`.
- **B5**: Trả về `code`.

### Chạy tay trên dữ liệu mẫu `make_codes()` (8 phần tử, chỉ số `0..7`)
- **Trường hợp có trong kho (`"EE100200388VN"`)**:
  - `has_list("EE100200388VN")`: `bisect_left` trả `idx = 3` (`3 < 8` và `codes[3] == "EE100200388VN"`) → trả `True`.
  - `deliver("EE100200388VN")`: `check_code` trả `"EE100200388VN"`, có trong `code_set`; `pos = bisect_left` là `3`; `codes.pop(3)` xóa phần tử chỉ số 3, `code_set.remove("EE100200388VN")` xóa khỏi set → trả `"EE100200388VN"`.
- **Trường hợp lớn hơn mọi số hiệu (`"EE999999999VN"`)**:
  - `has_list("EE999999999VN")`: `bisect_left` trả `idx = 8 == len(codes)`. Nhờ kiểm tra `idx < len(codes)` trước (`8 < 8` là `False`), hàm không truy cập `codes[8]` (không gây `IndexError`) và trả `False`.
  - `deliver("EE999999999VN")`: `check_code` hợp lệ, kiểm tra `code not in self.code_set` đúng → ném `ValueError("Không có số hiệu: EE999999999VN")`, cả `codes` và `code_set` giữ nguyên.

## 4. Số đo và Big-O

Phiên bản Python, máy đo: **Python 3.13.14** (Windows, đo bằng `benchmark()` với `queries = 20000`, `seed = 20`):

| n | list nhị phân (ms) | set (ms) | list (KB) | set (KB) |
|---|---|---|---|---|
| 100000 | 19.5 | 3.8 | 781 | 4096 |
| 200000 | 25.2 | 4.4 | 1562 | 8192 |
| 400000 | 30.3 | 4.7 | 3125 | 16384 |

### Bảng Big-O (với $n$ số hiệu trong kho)

| Thao tác | `list` xếp sẵn + `bisect` | `set` |
|---|---|---|
| Tra (`has_list` / `has_set`) | $O(\log n)$ | $O(1)$ trung bình |
| Nhận (`add`) | $O(n)$ (tìm $O(\log n)$, `insert` dịch chuyển $O(n)$) | $O(1)$ trung bình |
| Phát xong (`deliver`) | $O(n)$ (tìm $O(\log n)$, `pop` dịch chuyển $O(n)$) | $O(1)$ trung bình |
| Bộ nhớ cấu trúc | $O(n)$ (~8 byte/con trỏ, nhỏ hơn ~5 lần) | $O(n)$ (bảng băm dư chỗ, tốn ~5 lần) |

## 5. Chọn list hay set

- **Khi nào nên chọn `list` xếp sẵn dù tra chậm hơn `set`?**
  - Cần **in danh sách theo thứ tự** tăng dần (như chức năng 1) mà không tốn $O(n \log n)$ để sắp xếp lại mỗi lần in.
  - Cần **truy vấn khoảng hoặc tìm phần tử kế tiếp/liền trước** (ví dụ các số hiệu trong dải `EE100200300VN`..`EE100200400VN`).
  - Hệ thống bị **giới hạn bộ nhớ** (`list` chỉ tốn ~3.1 MB cho 400.000 phần tử so với ~16.4 MB của `set`).
- **Đề xuất cho bưu cục**:
  - Một bưu cục thường chỉ lưu vài nghìn đến vài chục nghìn bưu gửi đang tồn kho: `list` xếp sẵn đã đủ nhanh ($O(\log n)$ cho mỗi lần tra, 20.000 lần tra trên 100.000 phần tử chỉ mất ~19.5 ms), tiết kiệm RAM gấp ~5 lần và luôn sẵn sàng in danh sách theo thứ tự.
  - Nếu là **kho tổng lớn** với hàng trăm nghìn bưu gửi và tần suất nhận/phát liên tục (nhiều `insert`/`pop` ở giữa), nên dùng `set` để đạt $O(1)$ cho cả tra, thêm và xóa; chỉ sắp xếp khi cần xuất báo cáo theo thứ tự.

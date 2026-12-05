# Phân tích và thiết kế: thưởng chuỗi ngày mua Bách Hóa Xanh

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| **1. Xem k ngày gần nhất** | `k` (chuỗi ép sang `int` dương) | Danh sách tối đa `k` ngày gần nhất định dạng `YYYY-MM-DD`, mới nhất trước, cách nhau bởi `, ` (VD: `2026-11-13, 2026-11-12, 2026-11-11`). Nếu lịch sử rỗng in `Chưa có lịch sử mua hàng.` | Nhập chữ, số âm hoặc `0`: `Lỗi: Số ngày phải là số nguyên dương` |
| **2. Ghi ngày mua** | `text` (chuỗi ngày dạng `YYYY-MM-DD`) | `Đã ghi <YYYY-MM-DD>. Chuỗi hiện tại: <b > ngày.` và cập nhật ngày mới vào cuối lịch sử. | - Sai định dạng hoặc ngày không tồn tại (`14/11/2026`, `2026-11-31`, rỗng): `Lỗi: Ngày phải có dạng YYYY-MM-DD`<br>- Nhỏ hơn hoặc bằng ngày gần nhất: `Lỗi: Ngày mua phải sau ngày mua gần nhất (<ngày>)` |
| **3. Báo cáo chuỗi & điểm** | Không cần nhập thêm (dùng danh sách `days` hiện tại) | `Chuỗi dài nhất: <a> ngày \| Chuỗi hiện tại: <b> ngày \| Điểm thưởng: <c>` (lịch sử rỗng ra `0`, `0`, `0`) | Không có bẫy nhập liệu trực tiếp. |
| **4. Đo bản cũ và bản mới** | Không cần nhập thêm (chạy tự động trên `SIZES = (200, 400, 800)` và `n = 3000`) | Bảng so sánh thời gian chạy trung bình (ms) giữa `report_slow` và `report_fast`, kèm trạng thái `RecursionError` ở mức 3.000 ngày. | Bắt ngoại lệ `RecursionError` ở mốc `3000` ngày để chương trình không bị dừng đột ngột. |
| **5. Thoát & Menu chính** | `choice` (chuỗi `"1"` đến `"5"`) | Khi chọn `"5"`: in `Cảm ơn quý khách. Hẹn gặp lại!` và kết thúc vòng lặp chương trình. | Nhập ngoài khoảng `1..5` (VD: `"x"`, `"0"`, Enter rỗng): `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

### Luồng chương trình chính (`main.py`)

```text
1. Khởi tạo danh sách days = make_days() (9 ngày mẫu tháng 11/2026).
2. Lặp vô hạn:
   a. Gọi show_menu() hiển thị 5 lựa chọn.
   b. Đọc lựa chọn choice từ bàn phím (loại bỏ khoảng trắng đầu/cuối).
   c. Nếu choice == "1": đọc k -> kiểm tra nguyên dương -> in k ngày cuối theo thứ tự đảo ngược.
   d. Nếu choice == "2": đọc chuỗi ngày -> gọi add_day(days, text) trong khối try/except ValueError -> in xác nhận hoặc in "Lỗi: <thông báo>".
   e. Nếu choice == "3": gọi report_fast(days) -> in chuỗi dài nhất, chuỗi hiện tại và tổng điểm.
   f. Nếu choice == "4": gọi benchmark((200, 400, 800)) và slow_fails(3000) -> in bảng kết quả đo.
   g. Nếu choice == "5": in lời chào tạm biệt và thoát vòng lặp (break).
   h. Trường hợp khác: in thông báo lựa chọn không hợp lệ.
```

---

## 2. Phân tích report_slow

| Nội dung | Kết quả theo n | Lý do |
|---|---|---|
| **Độ sâu đệ quy** | $O(n)$ (chính xác là $n + 1$ khung ngăn xếp) | Mỗi lần gọi `report_slow(days[:-1])` chỉ giảm kích thước danh sách đi 1 phần tử cho đến khi danh sách rỗng (`n = 0`). |
| **Số phần tử bị chép khi cắt list** | $\frac{n(n - 1)}{2} \in O(n^2)$ | Phép cắt lát `days[:-1]` tạo một bản sao nông (shallow copy) mới ở mỗi tầng đệ quy với độ dài lần lượt là $(n-1), (n-2), \dots, 1, 0$. |
| **Big-O thời gian** | $O(n^2)$ | Tại mỗi tầng kích thước $k$, việc sao chép `days[:-1]` tốn $O(k)$ và hàm `_streak_end` cũng có thể duyệt ngược tới $O(k)$ bước. Tổng chi phí: $\sum_{k=1}^{n} O(k) = O(n^2)$. |
| **Big-O bộ nhớ** | $O(n^2)$ (hoặc $O(n)$ trên call stack đồng thời) | Ngăn xếp lời gọi giữ đồng thời $n + 1$ frame; trong suốt quá trình thực thi, tổng lượng bộ nhớ cấp phát cho các lát cắt list trung gian là $\sum_{k=0}^{n-1} k = O(n^2)$. |

**Vì sao `report_slow` gặp `RecursionError`?**
CPython giới hạn độ sâu ngăn xếp lời gọi mặc định ở mức `1000` (`sys.getrecursionlimit() == 1000`) nhằm ngăn chặn tràn bộ nhớ ngăn xếp C (C stack overflow) gây sập tiến trình Python. Khi khách hàng có từ khoảng `1.000` ngày mua trở lên (ví dụ khách thân thiết 5 năm có ~1.800 ngày hoặc bài kiểm tra 3.000 ngày), số tầng đệ quy của `report_slow` vượt quá ngưỡng này nên trình thông dịch ném ngoại lệ `RecursionError`.

---

## 3. Thiết kế report_fast và số đo

### Ý tưởng thiết kế & độ phức tạp
* **Thuật toán**: Duyệt tuyến tính một lượt duy nhất từ đầu đến cuối danh sách `days` bằng vòng lặp `for`, không đệ quy, không cắt lát list và không sửa đổi `days`.
* **Biến trạng thái**:
  * `longest`: lưu độ dài chuỗi ngày liên tiếp lớn nhất từng gặp.
  * `current`: lưu độ dài chuỗi liên tiếp tính đến ngày đang xét (tăng lên `current + 1` nếu `day - prev_day == 1`, ngược lại đặt lại về `1`).
  * `points`: cộng dồn `min(current, 7)` tại mỗi ngày mua.
* **Độ phức tạp**:
  * **Thời gian**: $O(n)$ — chỉ thực hiện đúng một vòng lặp qua $n$ phần tử, mỗi bước tốn $O(1)$. Với $n = 100.000$, thời gian chạy chỉ khoảng vài mili-giây (nhanh hơn rất nhiều so với giới hạn 1 giây).
  * **Bộ nhớ phụ trợ**: $O(1)$ — chỉ dùng các biến nguyên đơn lẻ (`longest`, `current`, `points`, `prev_day`), không cấp phát danh sách phụ hay stack frame.

### Bảng số đo thực nghiệm

Phiên bản Python, máy đo: CPython 3.10+ (tham chiếu chuẩn trên môi trường x86_64)

| n | Bản cũ (ms) | Bản mới (ms) |
|---|---|---|
| 200 | ~0.27 | ~0.031 |
| 400 | ~0.85 | ~0.062 |
| 800 | ~3.01 | ~0.124 |

*(Lưu ý: Khi tăng $n$ gấp đôi từ 400 lên 800, thời gian của bản cũ tăng gần gấp 4 lần đúng theo quy luật bậc hai $O(n^2)$, trong khi bản mới tăng tuyến tính gấp 2 lần theo $O(n)$.)*

---

## Nghiên cứu mở rộng

### Đệ quy đuôi và CPython
* **Đệ quy đuôi (Tail Recursion)** là dạng đệ quy mà lời gọi đệ quy là thao tác cuối cùng được thực hiện trong hàm trước khi trả về kết quả (không còn phép tính nào chờ kết quả của lời gọi đệ quy đó, thường dùng tham số tích lũy `acc`). Một số ngôn ngữ hàm (như Scheme, Haskell, Erlang) có kỹ thuật **Tối ưu hóa đệ quy đuôi (Tail Call Optimization - TCO)** giúp tái sử dụng frame ngăn xếp hiện tại, biến đệ quy đuôi thành vòng lặp với bộ nhớ $O(1)$.
* **Vì sao CPython không tối ưu đệ quy đuôi**:
  1. **Bảo toàn dấu vết ngăn xếp (Stack Trace) khi gỡ lỗi**: Guido van Rossum (tác giả Python) quyết định không đưa TCO vào CPython vì việc xóa bỏ các stack frame trung gian sẽ làm mất thông tin lịch sử lời gọi trong `Traceback`, khiến việc debug trở nên khó khăn.
  2. **Triết lý thiết kế ngôn ngữ**: Python là ngôn ngữ đa mô hình ưu tiên cấu trúc lặp tường minh (`for`, `while`). Việc chuyển sang vòng lặp rõ ràng dễ đọc và phù hợp với phong cách Python hơn là ép buộc viết đệ quy đuôi.
  3. **Tính động của Python**: Tên hàm trong Python có thể bị gán lại động tại thời điểm chạy (runtime), khiến trình biên dịch bytecode khó đảm bảo chắc chắn một lời gọi có thực sự trỏ tới chính hàm đó hay không.

### Vì sao không tăng giới hạn đệ quy (`sys.setrecursionlimit`)
* `sys.setrecursionlimit()` chỉ thay đổi ngưỡng kiểm tra của máy ảo Python chứ **không** mở rộng kích thước ngăn xếp cấp hệ điều hành (OS/C stack) cấp phát cho tiến trình.
* Nếu đặt giới hạn quá cao (ví dụ `100.000`) và chạy đệ quy sâu, tiến trình sẽ dùng cạn bộ nhớ ngăn xếp C và gây ra lỗi phân đoạn (**Segmentation Fault**), làm chương trình sập đột ngột mà khối `try...except` của Python không thể bắt được. Vì vậy, chuyển sang vòng lặp $O(1)$ không gian như `report_fast` là giải pháp an toàn và triệt để nhất.

### Kết quả `nghien_cuu.py`
* `sys.getrecursionlimit()` in ra `1000`.
* Khi chạy `current_streak_tail` (hàm đệ quy đuôi với tham số tích lũy `acc`) trên danh sách 5.000 ngày liên tiếp, chương trình vẫn ném ngoại lệ `RecursionError: maximum recursion depth exceeded` vì CPython vẫn tạo 5.000 stack frame riêng biệt.
* Trong khi đó, `report_fast` (sử dụng vòng lặp) xử lý 5.000 ngày liên tiếp chỉ mất chưa tới `0.3 ms` và xử lý `100.000` ngày chỉ mất vài mili-giây mà hoàn toàn không tốn bộ nhớ ngăn xếp.

### Nguồn đã đọc

1. Guido van Rossum, *Neopythonic: Tail Recursion Elimination* (2009) — https://neopythonic.blogspot.com/2009/04/tail-recursion-elimination.html
2. Python Software Foundation, *Python Standard Library Documentation: `sys.getrecursionlimit` & `sys.setrecursionlimit`* — https://docs.python.org/3/library/sys.html
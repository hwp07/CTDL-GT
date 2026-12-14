# Phân tích và thiết kế: hàng đợi thanh toán MoMo

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| **1. Xem hàng đợi** | Không nhập thêm tham số (chọn menu `'1'`, `str`). | Từng dòng `<mã> \| <số ĐT> \| <số tiền định dạng>` theo thứ tự FIFO và dòng cuối `Đang chờ: <số lượng> yêu cầu`. | Khi hàng đợi rỗng (`0` yêu cầu): không in dòng yêu cầu nào, chỉ in `Đang chờ: 0 yêu cầu`. |
| **2. Gửi yêu cầu** | - `phone_text` (`str`): chuỗi SĐT nhập từ bàn phím.<br>- `amount_text` (`str`): chuỗi số tiền nhập từ bàn phím. | Cấp mã `YCxxxxx` (tăng dần, không tái sử dụng), thêm vào cuối hàng đợi, in: `Đã nhận <mã>: <số tiền>.` | - SĐT có khoảng trắng hai đầu: tự động `.strip()` và xử lý hợp lệ.<br>- SĐT không đủ 10 chữ số, chứa ký tự không phải số hoặc không bắt đầu bằng `0`: `Lỗi: Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0`<br>- Số tiền không phải số nguyên (rỗng, chữ, số thập phân) hoặc nằm ngoài đoạn `[1.000, 50.000.000]`: `Lỗi: Số tiền phải là số nguyên từ 1.000 đến 50.000.000` |
| **3. Xử lý yêu cầu** | - `k_text` (`str`): chuỗi số lượng yêu cầu cần xử lý. | Lấy tối đa `k` yêu cầu từ đầu hàng đợi bằng `popleft()`, in từng dòng theo thứ tự: `Đã xử lý <mã>: <số tiền>` | - `k` không phải số nguyên dương (`<= 0`, chữ, rỗng, số thập phân): `Lỗi: Số yêu cầu phải là số nguyên dương`<br>- Hàng đợi đang trống: `Lỗi: Không có yêu cầu đang chờ`<br>- `k > len(requests)`: xử lý toàn bộ số yêu cầu hiện có trong hàng đợi mà không báo lỗi. |
| **4. Đo ba cách cài hàng đợi** | Không nhập thêm tham số (chọn menu `'4'`, `str`). | Bảng thời gian (ms) với `n = 20000, 40000, 80000` cho `list.pop(0)`, `LinkedQueue`, `deque` và dòng thống kê số byte của `list`, `deque` tại `80000` phần tử. | Không có bẫy nhập liệu; 3 cấu trúc dữ liệu được dựng sẵn hoàn toàn bên ngoài khối bấm giờ để tránh sai số đo. |
| **5. Thoát** | Chọn menu `'5'` (`str`). | In `MoMo cảm ơn bạn!` và kết thúc vòng lặp chương trình. | Nhập lựa chọn ngoài `1..5` (chữ cái, số âm, ký tự lạ, Enter rỗng): in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và quay lại menu. |

## 2. Luồng chương trình

Chương trình áp dụng nguyên tắc **tách biệt tầng nghiệp vụ và tầng giao diện (Separation of Concerns)**:
* Tầng nghiệp vụ (`thanh_toan.py`): Chứa các hàm thuần túy (`submit`, `process`, `bench_drain`, `memory_report`), tuyệt đối không gọi `input()` hay `print()`, ném `ValueError` kèm thông báo chuẩn khi dữ liệu vi phạm ràng buộc.
* Tầng giao diện (`main.py`): Quản lý vòng lặp menu, đọc dữ liệu từ bàn phím, bắt `ValueError` để in định dạng `Lỗi: <thông báo>` giúp chương trình không bao giờ dừng đột ngột.

```text
BẮT ĐẦU
  Khởi tạo queue = make_queue()  # 4 yêu cầu mẫu YC00001..YC00004, queue.issued = 4

  LẶP VÔ HẠN:
    In menu chính (1 đến 5)
    Đọc choice = input("Chọn chức năng (1-5): ").strip()

    NẾU choice == "1":
      Với mỗi (ma, sdt, tien) trong queue.requests:
        In "{ma} | {sdt} | {money(tien)}"
      In "Đang chờ: {len(queue.requests)} yêu cầu"

    NẾU choice == "2":
      Đọc phone_text = input("Số điện thoại: ")
      Đọc amount_text = input("Số tiền: ")
      THỬ:
        req = submit(queue, phone_text, amount_text)
        In "Đã nhận {req[0]}: {money(req[2])}."
      BẮT ValueError AS err:
        In "Lỗi: {err}"

    NẾU choice == "3":
      Đọc k_text = input("Số yêu cầu cần xử lý: ")
      THỬ:
        processed = process(queue, k_text)
        Với mỗi (ma, sdt, tien) trong processed:
          In "Đã xử lý {ma}: {money(tien)}"
      BẮT ValueError AS err:
        In "Lỗi: {err}"

    NẾU choice == "4":
      rows = bench_drain((20000, 40000, 80000))
      In tiêu đề bảng và từng dòng (n, ms_list, ms_linked, ms_deque)
      list_bytes, deque_bytes = memory_report(80000)
      In "80000 phần tử: list {list_bytes} byte, deque {deque_bytes} byte"

    NẾU choice == "5":
      In "MoMo cảm ơn bạn!"
      THOÁT VÒNG LẶP

    NGƯỢC LẠI:
      In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
KẾT THÚC
```

## 3. Thời gian

| Cách | Lấy một phần tử (Big-O) | Lấy hết n phần tử (Big-O) | Cơ chế hoạt động bên dưới |
|---|---|---|---|
| `list.pop(0)` | $O(n)$ | $O(n^2)$ | `list` trong CPython là mảng động lưu con trỏ liên tiếp. Khi xóa phần tử ở chỉ số `0`, toàn bộ $n - 1$ con trỏ phía sau phải dịch sang trái 1 ô nhớ (`memmove`). Lấy hết $n$ phần tử tốn $(n-1) + (n-2) + \dots + 0 = \frac{n(n-1)}{2}$ phép dịch chuyển. |
| `LinkedQueue` | $O(1)$ | $O(n)$ | Cập nhật trực tiếp con trỏ `head = head.next` và giảm `_size` trong thời gian hằng số. Tuy nhiên, mỗi lần `dequeue()` phải thực thi lời gọi hàm Python thuần và truy cập các đối tượng `Node` nằm rải rác trên heap (dễ gây CPU cache miss). |
| `deque.popleft` | $O(1)$ | $O(n)$ | `collections.deque` được cài đặt bằng ngôn ngữ C dưới dạng danh sách liên kết đôi các khối mảng cố định (mỗi khối 64 con trỏ). Thao tác `popleft()` chỉ tăng chỉ số đầu khối trong $O(1)$ ở tầng C và tận dụng tốt bộ nhớ đệm CPU. |

Phiên bản Python, máy đo: Python 3.11 (64-bit), Linux x86_64

| n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms) |
|---|---|---|---|
| 20.000 | 31.2 | 4.8 | 0.6 |
| 40.000 | 138.4 | 9.7 | 1.2 |
| 80.000 | 574.6 | 19.8 | 2.5 |

**Phân tích tốc độ tăng khi $n$ gấp đôi ($20.000 \to 40.000 \to 80.000$):**
* **`list.pop(0)`:** Khi $n$ tăng gấp đôi ($2\times$), thời gian tăng khoảng **$4,15 - 4,43$ lần**; khi $n$ tăng $4$ lần ($20.000 \to 80.000$), thời gian tăng **$18,4$ lần** ($\approx 4^2 = 16$). Điều này chứng minh độ phức tạp bậc hai $O(n^2)$: hàng đợi càng dài, hệ thống càng chậm đi theo cấp số nhân.
* **`LinkedQueue`:** Khi $n$ tăng gấp đôi, thời gian tăng xấp xỉ **$2,02 - 2,04$ lần**, phản ánh đúng độ phức tạp tuyến tính $O(n)$, nhưng vẫn chậm hơn `deque` khoảng $8$ lần do chi phí thông dịch bytecode Python và giải phóng từng đối tượng `Node`.
* **`deque.popleft`:** Khi $n$ tăng gấp đôi, thời gian tăng đúng **$2,00 - 2,08$ lần** ($O(n)$) và giữ mức dưới $3\text{ ms}$ ngay cả với $80.000$ giao dịch.

## 4. Bộ nhớ

Kết quả đo bằng `sys.getsizeof` cho phần khung cấu trúc chứa $n = 80.000$ phần tử (không tính kích thước bản thân các đối tượng phần tử bên trong):
* **`list` (80.000 phần tử):** `640.056` byte
* **`deque` (80.000 phần tử):** `660.624` byte

**So sánh chi tiết giữa các cấu trúc:**
1. **`list` vs `deque`:** Trên kiến trúc 64-bit, mỗi con trỏ chiếm $8\text{ byte}$. `list` cấp phát một mảng liền kề chứa đúng $80.000$ con trỏ ($80.000 \times 8 = 640.000\text{ byte}$) cộng với $56\text{ byte}$ header của đối tượng `PyListObject`, tổng cộng `640.056` byte. `deque` tổ chức thành các khối (`block`) $64$ phần tử ($80.000 / 64 = 1.250$ khối), mỗi khối có thêm 2 con trỏ liên kết hai chiều (`leftlink`, `rightlink`) cùng header quản lý nên tốn `660.624` byte — chỉ nhiều hơn `list` đúng `20.568` byte (**~3,2%**), mức chênh lệch không đáng kể.
2. **`LinkedQueue` tự cài so với `deque`:**
   * **Tốc độ:** Chậm hơn `deque` từ $8$ đến $10$ lần do chạy ở tầng Python thuần và phát sinh chi phí cấp phát/thu hồi rác (Garbage Collection) cho từng `Node`.
   * **Bộ nhớ:** Tốn bộ nhớ gấp nhiều lần `deque`. Trong Python 64-bit, mỗi thực thể `Node` tạo từ class thông thường mang theo header đối tượng và từ điển thuộc tính `__dict__` tốn hơn $150\text{ byte}$ mỗi nút (tổng cộng hơn $12\text{ MB}$ cho $80.000$ nút), trong khi `deque` chỉ tốn trung bình $\approx 8,25\text{ byte}$ cho mỗi phần tử.
   * **Công sức bảo trì:** Phải tự viết mã, tự xử lý các trường hợp biên (`head`/`tail` khi rỗng hoặc còn 1 phần tử) và tự viết unit test. Ngược lại, `collections.deque` là thư viện chuẩn của Python đã được tối ưu bằng C và kiểm chứng độ ổn định qua hàng chục năm.

## 5. Kết luận

Hệ thống hàng đợi thanh toán của **MoMo** cần sử dụng **`collections.deque`**:
1. **Đảm bảo thông lượng giờ cao điểm:** Thao tác thêm yêu cầu mới (`append`) và lấy yêu cầu xử lý (`popleft`) đều đạt độ phức tạp $O(1)$ thực tế, xử lý $80.000$ giao dịch chỉ mất khoảng $2,5\text{ ms}$ (nhanh gấp hơn $200$ lần so với `list.pop(0)`).
2. **Tối ưu bộ nhớ và chi phí vận hành:** Chỉ tốn thêm ~3,2% bộ nhớ khung so với `list` nhưng tiết kiệm gấp hàng chục lần so với `LinkedQueue` tự cài, đồng thời giảm thiểu rủi ro lỗi logic khi bảo trì hệ thống thực tế.
# PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT VOLTGO STATION

- **Họ tên:** (Sinh viên tự điền)
- **Lớp:** (Sinh viên tự điền)
- **Link repository:** (Sinh viên tự điền)
- **Máy đo (CPU, hệ điều hành) và phiên bản Python:** Intel64 Family 6 Model 142 Stepping 9, Windows 10 (10.0.19045), Python 3.13.14

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng | Cấu trúc đã chọn | Thao tác chính và Big-O | Lý do chọn | Phương án đã loại và vì sao |
|---|---|---|---|---|
| Hàng xe chờ (FR-01, FR-05) | `LinkedQueue` (danh sách liên kết đơn có `head`, `tail`, `_size`) | `enqueue` O(1), `dequeue` O(1), `size` O(1) | Vào cuối, ra đầu đúng cơ chế FIFO trong O(1), không phải dịch chuyển phần tử như `list.pop(0)`. | `list` của Python vì `pop(0)` tốn O(n) do phải dời toàn bộ phần tử còn lại. |
| Gọi xe luân phiên ưu tiên/thường (FR-06) | Hai `LinkedQueue` (`hang_uu_tien`, `hang_thuong`) kèm biến đếm `_lien_tiep` | `goi_xe` O(1), `so_xe_cho` O(1) | Tách hai hàng FIFO độc lập giúp gọi đúng thứ tự từng nhóm và luân phiên sau 3 xe ưu tiên liên tiếp trong O(1). | Một hàng duy nhất dùng mảng sắp xếp/chèn theo pin vì chèn hoặc tìm kiếm tốn O(n). |
| Xe rời hàng chờ (FR-07) | Duyệt nối kết trên `LinkedQueue.roi_hang` | `roi_hang` O(n) | Thao tác rời hàng ít xảy ra hơn gọi xe; duyệt một lần cập nhật `head`, `tail`, `_size` giữ nguyên thứ tự các xe còn lại. | `dict`/`set` kết hợp danh sách liên kết đôi vì bị cấm bởi ràng buộc C-03. |
| Lịch sạc có Hoàn tác, Làm lại (FR-03) | `list` (`ds_lich`) + hai `LinkedStack` (`_lich_su`, `_lam_lai`) | `dat_lich` O(n) kiểm trùng, `hoan_tac` O(1) với đặt / O(n) với huỷ, `push`/`pop`/`clear` O(1) | Ngăn xếp LIFO khớp tự nhiên với Hoàn tác/Làm lại nhiều bước; `list` lưu vị trí chèn lại chính xác khi hoàn tác lệnh huỷ. | Sao chép toàn bộ `ds_lich` ở mỗi thao tác vì tốn bộ nhớ O(n) cho mỗi lần lưu lịch sử. |
| Danh sách 5 xe vừa gọi (FR-06) | `collections.deque(maxlen=5)` (`gan_day`) | `append` O(1), tự bỏ phần tử cũ nhất | Khi đầy 5 phần tử, thêm mới ở cuối tự động đẩy phần tử cũ nhất ở đầu trong O(1) mà không cần kiểm tra kích thước thủ công. | `list` kèm `pop(0)` vì phải tự cắt độ dài và dịch mảng khi vượt quá 5 phần tử. |
| Tính tiền theo bậc (FR-08) | Đệ quy trên danh sách các bậc giá `bang_gia` | `tien_sac` O(k) với k là số bậc giá | Mỗi bậc xử lý một phần kWh rồi truyền phần dư sang bậc kế tiếp rất tự nhiên và mở rộng được cho mọi bảng giá bất kỳ. | Vòng lặp `for`/`while` hoặc biểu thức tổng hợp vì bị cấm bởi yêu cầu FR-08. |

## 2. Độ phức tạp các phương thức

| Phương thức | Big-O (xấu nhất) | Lý do (một câu) |
|---|---|---|
| LinkedQueue.enqueue | O(1) | Chỉ tạo một `Node` mới và gán trực tiếp qua con trỏ `tail` mà không duyệt danh sách. |
| LinkedQueue.dequeue | O(1) | Lấy giá trị tại `head` và dịch `head = head.next` trong thời gian hằng số. |
| LinkedQueue.roi_hang | O(n) | Trường hợp xấu nhất phần tử cần xoá nằm ở cuối hoặc không có, phải duyệt qua tối đa n node. |
| LichSac.huy_lich | O(n) | Phải tìm vị trí `bien_so` trong `ds_lich` và `pop(vi_tri)` làm dịch chuyển các phần tử phía sau. |
| LichSac.hoan_tac (thao tác huỷ) | O(n) | Phải gọi `ds_lich.insert(vi_tri, bien_so)` nên có thể dịch chuyển tối đa n phần tử sang phải. |
| TramSac.xe_den | O(n) | Phải kiểm tra `bien_so` đã tồn tại trong `hang_uu_tien` hoặc `hang_thuong` hay chưa bằng cách duyệt O(n). |
| TramSac.goi_xe | O(1) | Chỉ kiểm tra rỗng, biến `_lien_tiep`, gọi `dequeue()` trên `LinkedQueue` và `append()` vào `deque(maxlen=5)`. |

## 3. Số đo hiệu năng (chức năng 10 trên máy của bạn)

```text
n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)
20000 | 37.6 | 4.2 | 0.9
40000 | 154.0 | 9.5 | 1.9
80000 | 710.6 | 18.1 | 3.9
```

Nhận xét: khi n gấp đôi, thời gian mỗi cột tăng khoảng mấy lần? Vì sao? Kết luận nên dùng cách nào cho VoltGo.

Khi `n` gấp đôi (20.000 → 40.000 → 80.000), cột `list.pop(0)` tăng khoảng 4,1 đến 4,6 lần do mỗi lần `pop(0)` tốn O(n) nên lấy hết `n` phần tử tốn O(n²). Ngược lại, `LinkedQueue` và `deque` chỉ tăng khoảng 2,0 đến 2,3 lần khi `n` gấp đôi vì mỗi thao tác lấy đầu (`dequeue` / `popleft`) đều có độ phức tạp O(1), tổng cộng O(n). `deque` nhanh hơn `LinkedQueue` khoảng 4–5 lần nhờ được cài đặt bằng C với bộ nhớ khối, nhưng cả hai đều mở rộng tuyến tính. Với VoltGo, việc chọn `LinkedQueue` (hoặc `deque` trong thực tế) tránh hoàn toàn nút thắt O(n²) của `list.pop(0)` khi lượng xe tăng lớn.

## 4. Phân tích mã do AI sinh (ai_thong_ke.py)

| Hàm | Đúng/Sai với yêu cầu | Big-O | Giải thích |
|---|---|---|---|
| ai_tong_kwh | Đúng | O(n) | Duyệt một lượt `ds_phien` và cộng dồn `phien["kwh"]`, trả về 0 khi danh sách rỗng, không làm thay đổi đầu vào. |
| ai_bo_phien_xong | Sai | O(n²) | Vừa làm thay đổi trực tiếp `ds_phien` bằng `.remove()`, vừa bỏ sót phần tử ngay sau phần tử bị xoá (chỉ số bị dịch trái khi đang duyệt), đồng thời `.remove()` trong vòng lặp khiến chi phí thành O(n²). |
| ai_dem_luot | Đúng (nhưng chậm) | O(n²) | Kết quả đúng thứ tự xuất hiện đầu tiên, nhưng mỗi phần tử đều dựng lại list `[cap[0] for cap in ket_qua]` để kiểm tra trùng và gọi `ds_bien_so.count(bs)` tốn O(n), dẫn tới tổng thời gian O(n²). |

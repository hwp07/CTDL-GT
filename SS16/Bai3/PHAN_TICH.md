# Phân tích và thiết kế: đơn thuốc An Khang

## 1. Input / Output

| Chức năng | Input | Output khi hợp lệ | Trường hợp lỗi |
|---|---|---|---|
| Tạo đơn | Số điện thoại; chuỗi dòng thuốc | Mã đơn `DTxxxx` | Sai điện thoại; dòng thuốc sai dạng; thuốc lặp |
| Tra danh sách đơn | Số điện thoại | Các mã đơn theo thứ tự tạo | `Khách <số> chưa có đơn` |
| Tra thuốc mua nhiều nhất | Số điện thoại | Mã thuốc và tổng số lượng | `Khách <số> chưa có đơn` |
| Hủy đơn | Mã đơn | Số điện thoại của khách sở hữu đơn | `Không có đơn <MÃ>` |
| Thoát | Lựa chọn 4 | Số đơn còn lưu và lời chào | Lựa chọn ngoài 1–4 được báo lỗi |

Quy tắc dữ liệu:
- Điện thoại được bỏ khoảng trắng, sau đó phải gồm đúng 10 chữ số và bắt đầu bằng `0`.
- Mỗi dòng thuốc có dạng `MÃ xSỐ_LƯỢNG`; mã gồm 2–8 chữ cái/chữ số, không phân biệt hoa thường.
- Số lượng nằm trong khoảng 1–10.
- Không cho phép một mã thuốc xuất hiện hai lần trong cùng đơn.
- Các lỗi dòng thuốc dùng tiền tố `Dòng thuốc sai dạng: `; thuốc lặp dùng `Thuốc lặp trong đơn: `.

## 2. Luồng chương trình

1. Tạo sổ mẫu bằng `make_book()`.
2. In menu và nhận lựa chọn.
3. Nếu chọn tạo đơn: nhận điện thoại và thuốc; kiểm tra toàn bộ dữ liệu; chỉ khi hợp lệ mới cấp mã và cập nhật dữ liệu.
4. Nếu chọn tra cứu: nhận điện thoại, sau đó chọn danh sách đơn hoặc thuốc mua nhiều nhất.
5. Nếu chọn hủy: nhận mã đơn, xóa đơn khỏi `orders` và xóa mã tương ứng khỏi `by_phone`.
6. Nếu chọn thoát: in số đơn còn lại và kết thúc.
7. Mọi `ValueError` nghiệp vụ được bắt tại menu, in `Lỗi: ...` rồi quay lại menu.

## 3. Cấu trúc hai dict

- `orders`: ánh xạ mã đơn tới dữ liệu đơn, ví dụ `{"DT0001": {"phone": "0912345678", "items": [("PARA", 2), ("VITC", 1)]}}`.
- `by_phone`: ánh xạ số điện thoại tới danh sách mã đơn theo thứ tự tạo, ví dụ `{"0912345678": ["DT0001", "DT0003"]}`.

Trạng thái sau các thao tác của màn hình mẫu:

| Thao tác | `orders` (mã đơn → khách, thuốc) | `by_phone` (khách → mã đơn) |
|---|---|---|
| Khởi tạo | DT0001: 0912345678, PARA×2/VITC×1; DT0002: 0987654321, AMOX×1; DT0003: 0912345678, VITC×3 | 0912345678: [DT0001, DT0003]; 0987654321: [DT0002] |
| Tra danh sách khách 0912345678 | Không đổi | Không đổi |
| Tra thuốc mua nhiều nhất | Không đổi | Không đổi |
| Tạo đơn bị lỗi do thuốc lặp | Không đổi; `next` không tăng | Không đổi |
| Tạo đơn bị lỗi do dòng `AMOX 2` | Không đổi; `next` không tăng | Không đổi |
| Tạo đơn hợp lệ cho 0987654321: AMOX×2 | Thêm DT0004: 0987654321, AMOX×2 | 0912345678: [DT0001, DT0003]; 0987654321: [DT0002, DT0004] |
| Hủy DT0001 | Xóa DT0001; còn DT0002, DT0003, DT0004 | 0912345678: [DT0003]; 0987654321: [DT0002, DT0004] |
| Hủy mã không tồn tại | Không đổi | Không đổi |

Lưu ý: thao tác hủy chỉ xóa đơn khỏi hai dict; bộ đếm `next` không giảm và không tái sử dụng mã đã cấp.

## 4. Thời điểm tạo mã đơn và Big-O

Phải kiểm tra điện thoại và phân tích toàn bộ chuỗi thuốc trước khi tăng `next` hoặc ghi dữ liệu. Nếu cấp mã trước khi kiểm tra, đơn không hợp lệ sẽ làm mã bị nhảy, trái yêu cầu đề bài. Vì vậy, `add_order()` chỉ tạo mã sau khi tất cả kiểm tra thành công.

Gọi:
- `N` là tổng số đơn của toàn nhà thuốc.
- `K` là số đơn của một khách.
- `M` là tổng số dòng thuốc trong các đơn của khách đó.

Độ phức tạp:
- Tra danh sách đơn qua `by_phone`: trung bình O(1) để tìm khách, sau đó O(K) để trả danh sách mã.
- Tìm thuốc mua nhiều nhất: O(K + M), vì chỉ duyệt đơn và dòng thuốc của khách.
- Nếu lưu tất cả đơn trong một list rồi lọc theo khách: O(N) cho mỗi lần tra.
- Thêm đơn: trung bình O(1) cho thao tác dict, chưa tính độ dài chuỗi thuốc cần phân tích.
- Hủy đơn: trung bình O(1) để tìm đơn trong `orders`, cộng O(K) ở bước xóa mã khỏi danh sách đơn của khách.

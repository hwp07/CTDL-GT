# NHẬT KÝ DÙNG AI – MINI PROJECT VOLTGO STATION

## 1. Các cuộc trò chuyện với AI (Phần 2)

| STT | Công cụ | Link chia sẻ | Dùng cho mục nào |
|---|---|---|---|
| 1 | (Sinh viên tự điền) | (Sinh viên tự điền) | Phần 2 (FR-05 – FR-11) |

## 2. Giữ – sửa – loại bỏ (ai_thong_ke.py)

| Hàm | Quyết định (giữ / sửa / loại bỏ) | Dữ liệu thử chứng minh | Lý do |
|---|---|---|---|
| ai_tong_kwh | Giữ | `[{"bien_so": "51K-111.11", "kwh": 10, "trang_thai": "xong"}, {"bien_so": "51K-222.22", "kwh": 20, "trang_thai": "dang_sac"}]` → `30`; `[]` → `0` | Logic đúng yêu cầu, độ phức tạp O(n), không làm biến đổi danh sách đầu vào. |
| ai_bo_phien_xong | Sửa | `[{"bien_so": "51K-111.11", "kwh": 10, "trang_thai": "xong"}, {"bien_so": "51K-222.22", "kwh": 20, "trang_thai": "xong"}, {"bien_so": "51K-333.33", "kwh": 15, "trang_thai": "dang_sac"}]` → trả về sai cả `"51K-222.22"` (vẫn đang `"xong"`) và làm rỗng/thay đổi `ds_phien` gốc | Xoá phần tử bằng `remove()` trong khi đang duyệt `for` làm nhảy cóc phần tử kế tiếp, vi phạm yêu cầu không sửa đầu vào và độ phức tạp lên O(n²). Đã sửa bằng hàm `bo_phien_xong` tạo list mới trong O(n). |
| ai_dem_luot | Loại bỏ (hoặc sửa nếu cần mở rộng quy mô) | Danh sách n = 20.000 biển số khác nhau chạy rất chậm vì lặp lồng O(n²) | Dù trả đúng kết quả với dữ liệu nhỏ, mỗi lần lặp đều tạo list mới `[cap[0] for cap in ket_qua]` và gọi `.count(bs)` gây chi phí O(n²); chức năng đếm lượt cũng không nằm trong menu của trạm. |

## 3. Mã AI viết cho bạn ở Phần 2: một chỗ AI viết sai hoặc chưa đủ và cách bạn phát hiện

Các trường hợp biên đã kiểm chứng cho Phần 2:
- **`TramSac.goi_xe` khi hàng thường từng rỗng trước đó:** Nếu gọi hơn 3 xe ưu tiên liên tiếp trong lúc hàng thường trống (`_lien_tiep` > 3), sau đó mới có xe thường và xe ưu tiên đến cùng lúc, điều kiện `self._lien_tiep == TOI_DA_UU_TIEN_LIEN_TIEP` sẽ bị bỏ qua không gọi xe thường. Sử dụng `>=` đảm bảo xe thường vẫn được gọi ngay ở lượt tiếp theo.
- **`TramSac.xe_den` với giá trị `pin_text` biên và bất thường:** Đã kiểm chứng biên `0`, `19` (vào `uu_tien`), `20`, `100` (vào `thuong`), và các đầu vào sai như `"abc"`, `"-1"`, `"101"`, `"15.5"`, `""`, `True` (vì `bool` là lớp con của `int` trong Python) đều báo `ValueError("Pin phải là số nguyên từ 0 đến 100")`.
- **Giao diện chức năng 6 (`main.py`):** Khi huỷ lịch của xe không tồn tại, chương trình báo `Lỗi: Không có lịch của xe này` và vẫn phải in dòng `Lịch sạc: <ds>`, khác với lỗi biển số không hợp lệ hoặc đặt trùng lịch (không in `Lịch sạc: ...`).

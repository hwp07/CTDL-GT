# BÁO CÁO DUYỆT MÃ: BÁO CÁO KHÁCH HÀNG THÂN THIẾT

**Kết luận duyệt mã:** **KHÔNG ĐƯA VÀO SỬ DỤNG NGAY.** Mã do AI sinh vượt qua 3 kiểm thử đơn giản nhưng mắc **3 lỗi logic nghiệp vụ** và **1 lỗi nghiêm trọng về hiệu năng** (trái ngược hoàn toàn với tuyên bố độ phức tạp $O(n)$ của AI).

---

## (1) Bảng tổng hợp các bộ dữ liệu kiểm thử

| STT | Bộ dữ liệu thử (`buyers`, `min_orders`) | Kết quả đúng (Kỳ vọng) | Kết quả thực tế (Mã AI) | Đúng / Sai | Sau khi sửa (`loyal_customers` & `_fast`) |
|---|---|---|---|---|---|
| 1 | `(["KH01", "KH02", "KH01"], 2)` | `["KH01"]` | `[]` | **Sai** (Lỗi ngưỡng) | `["KH01"]` (Đúng) |
| 2 | `(["KH03", "KH01", "kh03 ", "KH02", " kh01", "KH03"], 2)` | `["KH01", "KH03"]` | `["KH03"]` | **Sai** (Lỗi chuẩn hóa & thứ tự) | `["KH01", "KH03"]` (Đúng) |
| 3 | `(["KH09", "KH02", "KH09", "KH02"], 2)` *(với `min_orders=1` ở mã AI)* -> `(["KH09", "KH02", "KH09", "KH09", "KH02", "KH02"], 2)` | `["KH02", "KH09"]` | `["KH09", "KH02"]` | **Sai** (Lỗi thứ tự sắp xếp) | `["KH02", "KH09"]` (Đúng) |
| 4 | `([" kh05", "KH01 ", "KH05", "kh01"], 2)` | `["KH01", "KH05"]` | `[]` | **Sai** (Gộp cả 3 lỗi) | `["KH01", "KH05"]` (Đúng) |
| 5 | `(["KH02", "KH01"], 1)` | `["KH01", "KH02"]` | `[]` | **Sai** (Lỗi ngưỡng & thứ tự) | `["KH01", "KH02"]` (Đúng) |
| 6 | `(["KH01", "KH02", "KH03"], 2)` | `[]` | `[]` | **Đúng** | `[]` (Đúng) |
| 7 | `([], 2)` | `[]` | `[]` | **Đúng** | `[]` (Đúng) |

---

## (2) Phân tích chi tiết lỗi, độ phức tạp và giải pháp

### A. Phân tích 3 lỗi logic nghiệp vụ

#### Lỗi 1: Sai điều kiện ngưỡng (`>` thay vì `>=`)
* **Dòng lệnh gây lỗi:**
  ```python
  if buyers.count(b) > min_orders and b not in result:
# Phân tích lỗi: gom chuyến theo quận

## 1. Chạy tay kịch bản (mã hiện tại)

| Chuyến | groups sau chuyến |
| --- | --- |
| `("CX101", "Ba Đình")` | `{'Ba Đình': ['CX101'], 'Cầu Giấy': ['CX101'], 'Hai Bà Trưng': ['CX101']}` |
| `("CX102", "Cầu Giấy")` | `{'Ba Đình': ['CX101', 'CX102'], 'Cầu Giấy': ['CX101', 'CX102'], 'Hai Bà Trưng': ['CX101', 'CX102']}` |
| `("CX103", "Ba Đình")` | `{'Ba Đình': ['CX101', 'CX102', 'CX103'], 'Cầu Giấy': ['CX101', 'CX102', 'CX103'], 'Hai Bà Trưng': ['CX101', 'CX102', 'CX103']}` |
| `("CX104", "Long Biên")` | `{'Ba Đình': ['CX101', 'CX102', 'CX103'], 'Cầu Giấy': ['CX101', 'CX102', 'CX103'], 'Hai Bà Trưng': ['CX101', 'CX102', 'CX103'], 'Khác': ['CX104']}` |
| `("CX105", "Cầu Giấy")` | `{'Ba Đình': ['CX101', 'CX102', 'CX103', 'CX105'], 'Cầu Giấy': ['CX101', 'CX102', 'CX103', 'CX105'], 'Hai Bà Trưng': ['CX101', 'CX102', 'CX103', 'CX105'], 'Khác': ['CX104']}` |
| `("CX106", "Ba Đình")` | `{'Ba Đình': ['CX101', 'CX102', 'CX103', 'CX105', 'CX106'], 'Cầu Giấy': ['CX101', 'CX102', 'CX103', 'CX105', 'CX106'], 'Hai Bà Trưng': ['CX101', 'CX102', 'CX103', 'CX105', 'CX106'], 'Khác': ['CX104']}` |
| `("CX107", "Gia Lâm")` | `{'Ba Đình': ['CX101', 'CX102', 'CX103', 'CX105', 'CX106'], 'Cầu Giấy': ['CX101', 'CX102', 'CX103', 'CX105', 'CX106'], 'Hai Bà Trưng': ['CX101', 'CX102', 'CX103', 'CX105', 'CX106'], 'Khác': ['CX107']}` |

* **Số đối tượng list khác nhau trong `groups`**: chỉ có **2** đối tượng list khác nhau.
* **Kiểm chứng bằng `id(...)`**:
  * `id(groups["Ba Đình"]) == id(groups["Cầu Giấy"]) == id(groups["Hai Bà Trưng"])` (cùng trỏ đến một địa chỉ bộ nhớ duy nhất).
  * `id(groups["Khác"])` khác với địa chỉ của ba quận trên.

## 2. Vì sao các quận dùng chung list

* `dict.fromkeys(districts, [])` chỉ tạo **một** đối tượng list rỗng `[]` duy nhất tại thời điểm gọi hàm, sau đó gán cùng tham chiếu đó làm giá trị cho tất cả các khóa trong `districts`.
* Vì `list` là kiểu dữ liệu có thể thay đổi tại chỗ (mutable), khi gọi `groups[district].append(code)`, thao tác này sửa trực tiếp đối tượng list dùng chung nên mọi quận đều hiển thị cùng một danh sách chuyến.
* **Cách viết lại phần khởi tạo để mỗi quận có list riêng**:

  ```python
  groups = {d: [] for d in districts}
  ```

## 3. Lỗi của khóa "Khác"

* Dòng gây lỗi khiến `"Khác"` chỉ còn chuyến cuối:

  ```python
  groups["Khác"] = [code]
  ```

  Mỗi lần gặp chuyến ở quận ngoài danh sách, câu lệnh này **ghi đè** khóa `"Khác"` bằng một list mới chỉ chứa mã chuyến vừa xét, làm mất toàn bộ các chuyến `"Khác"` trước đó (nên cuối cùng chỉ còn `CX107`).
* **Hai cách sửa**:
  * Cách 1 (dùng `setdefault`):

    ```python
    groups.setdefault("Khác", []).append(code)
    ```
  * Cách 2 (dùng `if` kiểm tra khóa):

    ```python
    if "Khác" not in groups:
        groups["Khác"] = []
    groups["Khác"].append(code)
    ```
* **So sánh độ phức tạp**: Hai cách có **cùng độ phức tạp** trung bình $O(1)$ cho mỗi lần xử lý một chuyến (vì thao tác tra cứu/gán trên `dict` là $O(1)$ và `append` vào cuối `list` là $O(1)$).

## 4. max(groups, key=len) so sánh gì

* Khi duyệt `groups`, hàm `max` duyệt qua các **khóa** (tên quận là chuỗi `str`), nên `key=len` gọi `len(tên_quận)` để so sánh **độ dài chuỗi tên quận**, không phải số lượng chuyến trong list giá trị.
* Với kịch bản mẫu:
  * `len("Ba Đình") = 7`
  * `len("Cầu Giấy") = 8`
  * `len("Hai Bà Trưng") = 12`
  * `len("Khác") = 4` Vì `"Hai Bà Trưng"` có 12 ký tự (dài nhất) nên kết quả trả về là `"Hai Bà Trưng"` dù quận này không có chuyến nào.
* **Viết lại `busiest` bằng một vòng lặp**:

  ```python
  def busiest(groups):
      if not groups:
          return None
      best_district = None
      best_count = -1
      for district, codes in groups.items():
          if len(codes) > best_count:
              best_count = len(codes)
              best_district = district
      return best_district
  ```

  Điều kiện `>` nghiêm ngặt đảm bảo đúng quy tắc: bằng nhau thì giữ quận đứng trước.

## 5. Quy tắc khi bằng nhau

* Nếu đổi điều kiện trong `busiest` từ `>` sang `>=`, khi hai quận có cùng số chuyến lớn nhất, hàm sẽ cập nhật sang và chọn quận **đứng sau** (gặp sau khi duyệt `dict`).
* **Vì sao đặc tả cần quy tắc rõ ràng cho trường hợp bằng nhau**: để đảm bảo kết quả luôn tất định (deterministic), nhất quán giữa các cách cài đặt khác nhau, giúp kiểm thử tự động và nghiệp vụ điều phối xe dự phòng không bị mập mờ khi xảy ra hòa số chuyến.

## 6. Độ phức tạp

Với $n$ chuyến (`trips`) và $k$ quận theo dõi (`districts`):

* Khởi tạo `groups = {d: [] for d in districts}`: tốn $O(k)$.
* Vòng lặp duyệt $n$ chuyến: mỗi bước kiểm tra `district in groups` tốn trung bình $O(1)$, `append`/`setdefault` tốn trung bình $O(1)$, tổng cộng $O(n)$.
* **Tổng độ phức tạp của `group_by_district` sau khi sửa**: $O(n + k)$ thời gian và $O(n + k)$ bộ nhớ.
* **Vì sao kiểm tra `district in groups` mà không kiểm tra `district in districts`**:
  * `groups` là `dict` (cài đặt bằng bảng băm) nên `district in groups` có độ phức tạp trung bình $O(1)$.
  * `districts` là `list` nên `district in districts` phải duyệt tuyến tính, tốn $O(k)$ cho mỗi chuyến, khiến toàn bộ vòng lặp tăng lên thành $O(n \cdot k)$ (rất chậm khi $n$ và $k$ lớn).

## 7. Thứ tự khóa

* Thứ tự khóa của `dict` trả về sau khi sửa: các quận theo **đúng thứ tự trong `districts`** đứng trước, và khóa `"Khác"` (nếu có ít nhất một chuyến ngoài danh sách) luôn đứng **cuối cùng**.
* **Vì sao `"Khác"` luôn đứng cuối mà không cần sắp xếp**: Từ Python 3.7+, `dict` bảo toàn thứ tự chèn khóa (insertion order). Toàn bộ khóa trong `districts` được chèn trước khi vào vòng lặp; khóa `"Khác"` chỉ được chèn khi gặp chuyến đầu tiên không thuộc `districts` nên tự nhiên nằm ở cuối.

## 8. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Sau khi sửa |
| --- | --- | --- |
| Không có chuyến: `trips = []`, `districts = ["Ba Đình", "Cầu Giấy"]` | `{'Ba Đình': [], 'Cầu Giấy': []}`, `busiest` $\rightarrow$ `'Ba Đình'` | Khớp |
| Mọi chuyến đều ở quận ngoài danh sách: `trips = [("C1", "Long Biên"), ("C2", "Gia Lâm")]`, `districts = ["Ba Đình"]` | `{'Ba Đình': [], 'Khác': ['C1', 'C2']}`, `busiest` $\rightarrow$ `'Khác'` | Khớp |
| Danh sách quận rỗng: `trips = [("C1", "Ba Đình")]`, `districts = []` | `{'Khác': ['C1']}`, `busiest` $\rightarrow$ `'Khác'` (nếu `trips = []` thì `{}` và `busiest` $\rightarrow$ `None`) | Khớp |
| Hai quận bằng số chuyến: `trips = [("C1", "Tây Hồ"), ("C2", "Hoàn Kiếm")]`, `districts = ["Tây Hồ", "Hoàn Kiếm"]` | `{'Tây Hồ': ['C1'], 'Hoàn Kiếm': ['C2']}`, `busiest` $\rightarrow$ `'Tây Hồ'` | Khớp |
| Quận có tên dài nhất nhưng ít chuyến nhất: `trips = [("C1", "Ba Đình"), ("C2", "Ba Đình")]`, `districts = ["Bắc Từ Liêm", "Ba Đình"]` | `{'Bắc Từ Liêm': [], 'Ba Đình': ['C1', 'C2']}`, `busiest` $\rightarrow$ `'Ba Đình'` | Khớp |
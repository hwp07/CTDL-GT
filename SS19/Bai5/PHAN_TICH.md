# Phân tích lỗi: thứ tự gọi khách lên xe

## 1. Chạy tay mã hiện tại

Dữ liệu đầu vào:
- `app = [("07:05", "V512"), ("07:20", "V430"), ("08:00", "V601")]`
- `counter = [("07:05", "V108"), ("07:40", "V220"), ("09:10", "V305")]`

| Vòng | app còn lại | counter còn lại | Cặp so sánh | result |
|---|---|---|---|---|
| Khởi tạo | `[("07:05","V512"), ("07:20","V430"), ("08:00","V601")]` | `[("07:05","V108"), ("07:40","V220"), ("09:10","V305")]` | — | `[]` |
| 1 | `[("07:20","V430"), ("08:00","V601")]` *(sai: thực tế giữ nguyên `app`, rút `counter`)* -> `[("07:05","V512"), ("07:20","V430"), ("08:00","V601")]` | `[("07:40","V220"), ("09:10","V305")]` | `("07:05","V512") <= ("07:05","V108")` → `False` | `["V108"]` |
| 2 | `[("07:20","V430"), ("08:00","V601")]` | `[("07:40","V220"), ("09:10","V305")]` | `("07:05","V512") <= ("07:40","V220")` → `True` | `["V108", "V512"]` |
| 3 | `[("08:00","V601")]` | `[("07:40","V220"), ("09:10","V305")]` | `("07:20","V430") <= ("07:40","V220")` → `True` | `["V108", "V512", "V430"]` |
| 4 | `[("08:00","V601")]` | `[("09:10","V305")]` | `("08:00","V601") <= ("07:40","V220")` → `False` | `["V108", "V512", "V430", "V220"]` |
| 5 | `[]` | `[("09:10","V305")]` | `("08:00","V601") <= ("09:10","V305")` → `True` | `["V108", "V512", "V430", "V220", "V601"]` |

Hai vòng `for` cuối sau khi thoát `while`:
- Vòng `for time, code in app:` (lần 1): `app` đang rỗng (`[]`) nên không lặp lần nào.
- Vòng `for time, code in app:` (lần 2, viết nhầm `app` thay vì `counter`): `app` vẫn rỗng nên không lặp lần nào; phần tử còn lại trong `counter` là `("09:10", "V305")` bị bỏ qua.
- Kết quả trả về: `["V108", "V512", "V430", "V220", "V601"]`.

## 2. Lỗi cùng giờ đặt

- Trong Python, phép so sánh hai tuple `("07:05", "V512") <= ("07:05", "V108")` so sánh phần tử đầu tiên trước (`"07:05" == "07:05"`). Vì hai giờ đặt bằng nhau, Python tiếp tục so phần tử thứ hai là mã vé: `"V512" <= "V108"`. Do `'1' < '5'` theo thứ tự từ điển, phép so sánh trả về `False`, khiến hàm rẽ nhánh `else` và đưa khách quầy `V108` lên trước `V512`.
- Để chỉ so giờ đặt, cần sửa điều kiện thành chỉ so phần tử chỉ số `0` (giờ đặt): `app[i][0] <= counter[j][0]`.

## 3. Lỗi bỏ sót khách

- Dòng làm `V305` bị bỏ lại là vòng lặp thứ hai: `for time, code in app:` (dòng 12 trong mã nguồn ban đầu, lẽ ra phải duyệt `counter`).
- Lỗi này không lộ ra khi `counter` hết vé trước `app` vì lúc thoát vòng `while`, `counter` đã rỗng (không còn vé nào ở quầy bị sót). Toàn bộ vé dư nằm ở `app` đã được vòng `for` thứ nhất thêm vào `result`, còn vòng `for` thứ hai lặp lại `app` (lúc này đã rỗng do `pop(0)`) nên không ảnh hưởng đến kết quả.

## 4. Lỗi sửa list vào và cách dùng chỉ số

- Dòng in cuối ra `0` và `1` vì mã cũ dùng `app.pop(0)` và `counter.pop(0)`, rút trực tiếp phần tử khỏi hai list đầu vào. Sau vòng 5, cả 3 phần tử của `app` đã bị rút hết (còn `0`), còn `counter` mới bị rút 2 phần tử (`V108`, `V220`) nên còn lại đúng 1 phần tử cuối cùng là `("09:10", "V305")`.
- Viết lại vòng lặp bằng hai chỉ số `i`, `j` (không sửa list vào):

```python
i = 0
j = 0
while i < len(app) and j < len(counter):
    if app[i][0] <= counter[j][0]:
        result.append(app[i][1])
        i += 1
    else:
        result.append(counter[j][1])
        j += 1
while i < len(app):
    result.append(app[i][1])
    i += 1
while j < len(counter):
    result.append(counter[j][1])
    j += 1
```

- Cách dùng `pop(0)` chậm vì `list` trong Python lưu trữ các phần tử liên tiếp trong bộ nhớ. Mỗi lần `pop(0)` trên list dài $n$, Python phải dịch toàn bộ $n - 1$ phần tử còn lại sang trái 1 vị trí, tốn $O(n)$ bước (khoảng $n$ thao tác). Khi trộn hai list có tổng $N$ phần tử, nhiều lần `pop(0)` sẽ đẩy độ phức tạp lên $O(N^2)$ thay vì $O(N)$.

## 5. Lỗi ứng với bước nào

| Bước giải thuật trộn | Nội dung bước | Lỗi tương ứng trong mã cũ |
|---|---|---|
| **B1** | Khởi tạo `result = []` và chỉ số `i = 0, j = 0` | Không dùng chỉ số, thao tác trực tiếp trên `app`, `counter` |
| **B2** | Lặp khi cả hai list còn phần tử | Dùng `while app and counter:` kết hợp `pop(0)` làm biến đổi list đầu vào |
| **B3** | So sánh phần tử hiện tại theo giờ đặt (`<=`), thêm phần tử nhỏ hơn và tăng chỉ số | Dùng `app[0] <= counter[0]` so cả mã vé khi cùng giờ đặt |
| **B4** | Nối phần còn lại của `app` vào `result` | Đúng (nhưng phụ thuộc `pop(0)`) |
| **B5** | Nối phần còn lại của `counter` vào `result` | Viết nhầm thành `for time, code in app:`, bỏ sót `counter` |

## 6. Số phép so sánh và độ phức tạp

- Trên kịch bản của đề sau khi sửa, vòng `while` thực hiện **5 phép so sánh** giờ đặt:
  1. `"07:05" <= "07:05"` (`True` → `V512`, `i = 1`)
  2. `"07:20" <= "07:05"` (`False` → `V108`, `j = 1`)
  3. `"07:20" <= "07:40"` (`True` → `V430`, `i = 2`)
  4. `"08:00" <= "07:40"` (`False` → `V220`, `j = 2`)
  5. `"08:00" <= "09:10"` (`True` → `V601`, `i = 3`, thoát `while` và nối `V305`)
- Độ phức tạp thời gian theo số vé hai nguồn ($m = |app|$, $k = |counter|$): **$O(m + k)$**.

## 7. Nếu đổi quy định cùng giờ

- Nếu đổi quy định thành "cùng giờ thì khách quầy lên trước", cần sửa đúng một ký tự ở điều kiện so sánh: đổi `<=` thành `<` (xóa dấu `=` trong `app[i][0] <= counter[j][0]` thành `app[i][0] < counter[j][0]`). Khi giờ bằng nhau, điều kiện trả về `False` nên chọn `counter[j][1]`.

## 8. Bộ dữ liệu thử

| Trường hợp | Dữ liệu (`app`, `counter`) | Kết quả mong đợi | Kết quả sau khi sửa |
|---|---|---|---|
| Một nguồn rỗng | `app = []`, `counter = [("06:00", "V1"), ("07:00", "V2")]` | `['V1', 'V2']` | `['V1', 'V2']` |
| Cùng giờ ở đầu hai list | `app = [("06:00", "V900"), ("07:00", "V901")]`, `counter = [("06:00", "V001"), ("06:30", "V002")]` | `['V900', 'V001', 'V002', 'V901']` | `['V900', 'V001', 'V002', 'V901']` |
| Quầy còn nhiều vé khi ứng dụng hết | `app = [("05:00", "V1")]`, `counter = [("06:00", "V2"), ("07:00", "V3"), ("08:00", "V4")]` | `['V1', 'V2', 'V3', 'V4']` | `['V1', 'V2', 'V3', 'V4']` |
| Ứng dụng còn nhiều vé khi quầy hết | `app = [("05:00", "V1"), ("06:00", "V2"), ("07:00", "V3")]`, `counter = [("05:30", "V4")]` | `['V1', 'V4', 'V2', 'V3']` | `['V1', 'V4', 'V2', 'V3']` |

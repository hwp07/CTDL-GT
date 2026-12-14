# Phân tích lỗi: hàng yêu cầu hỗ trợ dùng deque

## 1. Chạy tay kịch bản (mã hiện tại)

| Thao tác | waiting (trái → phải) | Trả về |
|---|---|---|
| `add("YC01")` | `['YC01']` | `None` |
| `add("YC02")` | `['YC01', 'YC02']` | `None` |
| `add("YC03")` | `['YC01', 'YC02', 'YC03']` | `None` |
| `add_urgent("GAP1")` | `['YC01', 'YC02', 'YC03', 'GAP1']` | `None` |
| `serve()` (lượt 1) | `['YC01', 'YC02', 'YC03']` | `'GAP1'` |
| `serve()` (lượt 2) | `['YC01', 'YC02']` | `'YC03'` |
| `serve()` (lượt 3) | `['YC01']` | `'YC02'` |
| `add("YC04")` | `['YC01', 'YC04']` | `None` |
| `serve()` (lượt 4) | `['YC01']` | `'YC04'` |
| `serve()` (lượt 5) | `[]` | `'YC01'` |
| `serve()` (lượt 6) | `[]` | Lỗi `IndexError: pop from an empty deque` |

ADT đang hoạt động: **Stack (Ngăn xếp - LIFO)**, vì cả `add()`, `add_urgent()` đều thêm vào đầu phải (`append`) và `serve()` cũng lấy ra từ chính đầu phải (`pop`).

## 2. Vì sao GAP1 vẫn ra đầu tiên

- Ở mã hiện tại, `GAP1` là yêu cầu được đưa vào **sau cùng** ngay trước lần gọi `serve()` đầu tiên nên nó nằm ở vị trí ngoài cùng bên phải. Do `serve()` dùng `pop()` (lấy phần tử ngoài cùng bên phải), `GAP1` vô tình được lấy ra đầu tiên theo cơ chế LIFO của Stack chứ không phải do được ưu tiên lên đầu hàng.
- Nếu thêm một yêu cầu thường sau `GAP1` (ví dụ `add("YC_MOI")`), yêu cầu này sẽ nằm ở cuối bên phải (`['YC01', 'YC02', 'YC03', 'GAP1', 'YC_MOI']`). Khi gọi `serve()`, `YC_MOI` sẽ bị lấy ra trước `GAP1`, làm sai hoàn toàn quy tắc ưu tiên yêu cầu gấp.

## 3. Sửa serve, add_urgent; hai yêu cầu gấp

- **Cách sửa:** Quy ước đầu trái của `deque` là **đầu hàng** (nơi phục vụ), đầu phải là **cuối hàng**:
  - Trong `add_urgent(self, code)`: đổi `self.waiting.append(code)` thành `self.waiting.appendleft(code)` để đưa yêu cầu gấp lên đầu hàng (bên trái).
  - Trong `serve(self)`: đổi `self.waiting.pop()` thành `self.waiting.popleft()` để luôn phục vụ người đứng đầu hàng (bên trái).
- **Trường hợp có hai yêu cầu gấp `G1` rồi `G2`:**
  1. `add_urgent("G1")` chèn `G1` vào đầu trái: `['G1', ...]`.
  2. `add_urgent("G2")` chèn `G2` vào đầu trái (trước `G1`): `['G2', 'G1', ...]`.
  3. Khi gọi `serve()`, **`G2` được phục vụ trước**, sau đó mới đến `G1`.
- **Đối chiếu đặc tả:** **Đúng đặc tả**, vì yêu cầu bài toán quy định: *"yêu cầu gấp lên đầu hàng (nhiều yêu cầu gấp thì cái đến sau đứng trước)"*.

## 4. Hàng rỗng

- **Cách sửa:** Kiểm tra điều kiện hàng rỗng trước khi lấy phần tử trong `serve()` bằng câu lệnh `if not self.waiting: return None`.
- **Có nên ghi `None` vào danh sách gần nhất (`recent`) không?** **Không.** Danh sách `recent` dùng để lưu mã các yêu cầu thực tế đã phục vụ cho trưởng ca kiểm tra. Nếu ghi `None` vào sẽ đẩy các mã yêu cầu hợp lệ trước đó ra khỏi bộ nhớ đệm `maxlen=3` và hiển thị dữ liệu sai lệch.

## 5. recent với maxlen

- **Khi đã đủ 3 mã và dùng `appendleft`:** Phần tử mới được chèn vào đầu bên trái, nên phần tử nằm ở **ngoài cùng bên phải** (tức yêu cầu cũ nhất trong 3 yêu cầu đang lưu) sẽ tự động bị đẩy ra ngoài và loại bỏ.
- **Nếu đổi sang dùng `append`:** Các yêu cầu mới phục vụ sẽ được nối vào cuối bên phải (thứ tự trong `recent` từ trái sang phải là: cũ nhất → mới nhất). Để `recent_list()` vẫn trả về đúng thứ tự **mới nhất trước**, cần sửa thành `return list(reversed(self.recent))`.

## 6. Bộ dữ liệu thử

| Chuỗi thao tác | Kết quả mong đợi | Sau khi sửa |
|---|---|---|
| **Hàng rỗng:** `d = SupportDesk()`, `d.serve()`, `d.recent_list()` | `serve()` trả về `None`, `recent_list()` trả về `[]` | `None`, `[]` |
| **Chỉ có yêu cầu gấp:** `add_urgent("G1")`, `add_urgent("G2")`, `add_urgent("G3")`, gọi `serve()` 3 lần | Lần lượt trả về: `'G3'`, `'G2'`, `'G1'` | `['G3', 'G2', 'G1']` |
| **Phục vụ 5 lượt rồi xem gần nhất:** Thêm `A, B, C, D, E` bằng `add()`, gọi `serve()` 5 lần, gọi `recent_list()` | Phục vụ: `'A', 'B', 'C', 'D', 'E'`, `recent_list()` trả về `['E', 'D', 'C']` | `['E', 'D', 'C']` |
| **Xen kẽ thêm và phục vụ:** `add("A")`, `add_urgent("G1")`, `serve()`, `add("B")`, `add_urgent("G2")`, gọi `serve()` 3 lần, gọi `recent_list()` | Phục vụ: `'G1'`, `'G2'`, `'A'`, `'B'`, `recent_list()` trả về `['B', 'A', 'G2']` | Phục vụ: `['G1', 'G2', 'A', 'B']`, `recent_list()`: `['B', 'A', 'G2']` |

**Độ phức tạp thời gian (Big-O) của 4 thao tác sau khi sửa:**
- `add(code)`: $O(1)$ (dùng `deque.append`)
- `add_urgent(code)`: $O(1)$ (dùng `deque.appendleft`)
- `serve()`: $O(1)$ (dùng `deque.popleft` và `deque.appendleft`)
- `recent_list()`: $O(1)$ (chuyển `deque` tối đa $3$ phần tử sang `list` tốn tối đa $3$ bước, là hằng số)
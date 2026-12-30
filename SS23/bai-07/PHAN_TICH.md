# Phân tích lỗi: bộ đối chiếu của tính năng ghép hai dịch vụ

## 1. brute với bộ 2

- Với bộ 2 (`prices = [480]`, `budget = 960`), `brute` hiện tại trả về **`(0, 0)`** (sai, vì chỉ có một dịch vụ không thể ghép hai lần).
- **Chạy tay hai vòng lặp**:
  - `len(prices) = 1`, vòng ngoài `i = 0`.
  - Vòng trong `for j in range(i, len(prices))` chạy với `j = 0`.
  - Kiểm tra `prices[0] + prices[0] == 480 + 480 == 960` (đúng) → trả về `(0, 0)`.
- **Dòng sai**: `for j in range(i, len(prices)):` (dòng 24), đáng lẽ phải là `for j in range(i + 1, len(prices)):` để đảm bảo `i < j` (hai dịch vụ khác nhau).
- **Vì sao bản đối chiếu sai lại nguy hiểm hơn hàm cần kiểm tra sai?**: Bản đối chiếu đóng vai trò "chuẩn đúng" (ground truth). Nếu bản đối chiếu sai, mọi kết quả đối chiếu đều lệch theo: nó có thể **loại nhầm hàm đúng** (báo `find_hash` sai dù trả `None` đúng) hoặc **duyệt nhầm hàm sai** cùng mắc lỗi ghép một phần tử với chính nó.

## 2. Bộ 5: hai cặp đúng

Với bộ 5 (`prices = [400, 100, 500, 200]`, `budget = 600`):
- `brute` trả về **`(0, 3)`** (`400 + 200 = 600`).
- `find_hash` trả về **`(1, 2)`** (`100 + 500 = 600`).
- **Cả hai đều đúng** vì đề bài chỉ yêu cầu tìm một cặp vị trí `i < j` bất kỳ có tổng bằng `budget`.
- **Dòng làm `find_hash` bị báo sai**: `return result == brute(prices, budget)` trong `is_valid`. Do so sánh bằng `==` cứng nhắc với một đáp án duy nhất của `brute`, `(1, 2) == (0, 3)` ra `False`.

## 3. Ba điều kiện của một cặp hợp lệ

Khi tồn tại ít nhất một cặp hợp lệ, `result = (i, j)` hợp lệ khi thỏa cả ba điều kiện:

| Điều kiện | Kết quả sai bị loại (ví dụ) |
|---|---|
| 1. Hai vị trí nằm trong phạm vi list và không âm (`0 <= i` và `j < len(prices)`) | Vị trí âm hoặc vượt quá độ dài list, ví dụ `(-1, 1)` hay `(1, 4)` với list 4 phần tử |
| 2. Vị trí đầu nhỏ hơn hẳn vị trí sau (`i < j`) | Ghép một giá với chính nó như `(0, 0)` hoặc trả thứ tự ngược như `(3, 0)` |
| 3. Tổng giá tại hai vị trí đúng bằng ngân sách (`prices[i] + prices[j] == budget`) | Cặp có tổng sai, ví dụ `(0, 1)` trên `[400, 100, 500, 200]` với `budget = 600` (tổng 500) |

## 4. Trường hợp không có cặp

- **Vì sao `is_valid` vẫn phải gọi `brute` khi không có cặp?**: Khi hàm cần kiểm tra trả về `None` (hoặc trả về một cặp bất kỳ), `is_valid` không tự biết được trong `prices` có thực sự tồn tại cặp nào hay không nếu không kiểm tra toàn bộ. Gọi `brute(prices, budget)` để xác định chắc chắn có tồn tại đáp án nào không: nếu `brute` trả `None`, đáp án đúng duy nhất là `None`.
- **Hàm trả `(0, 1)` cho list rỗng bị bắt ở nhánh nào?**: Với list rỗng `[]`, `brute([], 500)` trả `None`, nên `is_valid` đi vào nhánh `if brute(prices, budget) is None: return result is None`, kiểm tra `(0, 1) is None` cho kết quả `False` (không cần kiểm tra chỉ số `0, 1`).

## 5. adjacent_only sau khi sửa

- **Vì sao `adjacent_only` qua được bộ 4 và bộ 5?**
  - Bộ 4 (`[150, 320, 480, 250, 600, 410]`, `730`): cặp `(1, 2)` (`320 + 480 = 800`, không phải) và `(2, 3)` (`480 + 250 = 730`) vô tình đứng **kề nhau**.
  - Bộ 5 (`[400, 100, 500, 200]`, `600`): ngoài cặp `(0, 3)` còn có cặp `(1, 2)` (`100 + 500 = 600`) đứng **kề nhau**, nên `adjacent_only` trả `(1, 2)` và vẫn hợp lệ.
- **Nếu bỏ bộ 6 khỏi danh sách thì điều gì xảy ra?**: `adjacent_only` sẽ đạt cả 5 bộ còn lại (`adjacent_only: đạt mọi bộ`), khiến bộ đối chiếu **không bắt được** hàm sai này và lầm tưởng thuật toán chỉ xét hai phần tử kề nhau là đúng.

## 6. Hai bộ dữ liệu bổ sung

- **Bắt hàm trả thứ tự ngược `(j, i)`**: `([100, 300], 400)` (chỉ có một cặp `(0, 1)`, nếu hàm trả `(1, 0)` sẽ vi phạm `i < j`).
- **Bắt hàm ghép một giá với chính nó**: `([250, 100], 500)` (không có cặp hai phần tử khác nhau nào bằng 500, nếu hàm trả `(0, 0)` sẽ bị bắt).

## 7. Chi phí của bộ đối chiếu

- Với $m$ bộ dữ liệu, mỗi bộ có $n$ giá: `brute` tốn $O(n^2)$ cho mỗi bộ, nên `cross_check` tốn tổng cộng $O(m \cdot n^2)$ (chưa kể chi phí chạy `func`).
- **Vì sao bộ đối chiếu chỉ dùng dữ liệu nhỏ?**: Vì thuật toán vét cạn `brute` có độ phức tạp bậc hai $O(n^2)$; dùng dữ liệu nhỏ (vài đến vài chục phần tử) giúp `cross_check` chạy tức thì khi kiểm tra tính đúng đắn, trong khi dữ liệu lớn được kiểm tra riêng về hiệu năng bằng test thời gian trên hàm tối ưu.

## 8. Kết quả cross_check sau khi sửa

| Hàm | Các bộ sai |
|---|---|
| `find_hash` | `[]` (`find_hash: đạt mọi bộ`) |
| `adjacent_only` | `[6]` (`adjacent_only: sai ở bộ 6`) |
| Hàm luôn trả `None` | `[3, 4, 5, 6]` (sai ở các bộ có đáp án, đạt bộ 1 và bộ 2) |

# PHÂN TÍCH VÀ THIẾT KẾ: CÔNG CỤ ĐO SỐ PHÉP SO SÁNH

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `make_data` | `kind`: chuỗi; `n`: số nguyên không âm; `seed`: số nguyên | List gồm n số nguyên khác nhau, thuộc loại dữ liệu yêu cầu | Loại sai: `ValueError("Loại dữ liệu không hợp lệ: <loại>")` |
| `count` | `algorithm`: chuỗi; `data`: list | Số phép so sánh hai phần tử khi thuật toán sắp xếp bản sao | Tên thuật toán sai: `ValueError("Thuật toán không hợp lệ: <tên>")`; list rỗng/1 phần tử: `0` |
| `growth` | `algorithm`, `kind`, `n` | Chuỗi số đếm ở n và 2n cùng tỉ lệ | `n < 2`: `"Không đủ dữ liệu"` |
| `recommend` | `n`: số phần tử | List 4 dòng, mỗi loại dữ liệu có ba số đếm và gợi ý | Trường hợp hòa: nối tên bằng ` hoặc `; cả ba hòa: `như nhau` |

## 2. Quy trình đo từng bước và hàm tương ứng

1. **B1 – Chọn thước đo:** dùng số phép so sánh giữa hai phần tử, không dùng thời gian chạy. Đây là phần việc của `count`.
2. **B2 – Chuẩn bị dữ liệu:** tạo đủ bốn loại dữ liệu với cùng kích thước. `make_data` tạo dữ liệu lặp lại được theo seed.
3. **B3 – Đo từng thuật toán:** gọi `count` lần lượt với Selection, Bubble và Insertion. Hàm này luôn sắp xếp bản sao để không phá dữ liệu đầu vào.
4. **B4 – So sánh các thuật toán:** `recommend` tổng hợp ba số đếm, tìm số nhỏ nhất và xử lý trường hợp hòa.
5. **B5 – Kiểm tra khi tăng kích thước:** `growth` đo ở n và 2n rồi tính tỉ lệ số phép so sánh.
6. **B6 – Kết luận:** dựa vào số đo ở đủ bốn loại dữ liệu và tỉ lệ khi gấp đôi n để đề xuất thuật toán phù hợp; không kết luận chỉ từ một loại dữ liệu.

## 3. Hạt giống riêng và bản chép

`random.Random(seed)` tạo một bộ sinh số ngẫu nhiên riêng cho lần tạo dữ liệu. Cùng `seed` và cùng tham số sẽ tạo cùng kết quả, đồng thời không làm thay đổi trạng thái bộ sinh ngẫu nhiên dùng chung của chương trình. Với loại gần xếp xong, dùng thêm `random.Random(seed + 1)` riêng để chọn các cặp đổi chỗ một cách lặp lại được.

`count` phải dùng `data.copy()` vì các thuật toán sắp xếp thay đổi thứ tự phần tử. Nếu sắp xếp trực tiếp `data`, lần đo tiếp theo sẽ không còn dùng cùng dữ liệu ban đầu, làm kết quả so sánh thiếu công bằng.

## 4. Chạy tay count trên [13, 10, 14]

### Selection sort

- So sánh `10 < 13`: đúng, cập nhật phần tử nhỏ nhất.
- So sánh `14 < 10`: sai.
- Đổi chỗ 13 và 10: list thành `[10, 13, 14]`.
- So sánh `14 < 13`: sai.

Tổng: **3 phép so sánh**.

### Bubble sort có cờ dừng sớm

- So sánh `13 > 10`: đúng, đổi chỗ → `[10, 13, 14]`.
- So sánh `13 > 14`: sai.
- Lượt tiếp theo so sánh `10 > 13`: sai.
- Không có đổi chỗ trong lượt này nên thuật toán dừng.

Tổng: **3 phép so sánh**.

### Insertion sort

- Lấy `10` làm key, so sánh `13 > 10`: đúng, dịch 13 sang phải.
- Lấy `14` làm key, so sánh `13 > 14`: sai, dừng vòng dịch.

Tổng: **2 phép so sánh**.

## 5. Kết luận gửi nhóm

Kết quả `recommend(100)`:

| Loại dữ liệu | Selection | Bubble | Insertion | Gợi ý |
|---|---:|---:|---:|---|
| Xáo trộn | 4950 | 4830 | 2388 | Insertion |
| Gần xếp xong | 4950 | 294 | 104 | Insertion |
| Đã xếp | 4950 | 99 | 99 | Bubble hoặc Insertion |
| Xếp ngược | 4950 | 4950 | 4950 | Như nhau |

- Selection luôn có `n(n-1)/2` phép so sánh, không phụ thuộc dữ liệu đầu vào.
- Bubble có cờ dừng sớm và Insertion có thể rất hiệu quả khi dữ liệu đã hoặc gần được sắp xếp.
- Với dữ liệu xáo trộn ở n = 100, Insertion có số phép so sánh thấp nhất trong ba thuật toán.
- Với dữ liệu đã xếp, Bubble và Insertion cùng có 99 phép so sánh.
- Với dữ liệu xếp ngược, cả ba đều có 4950 phép so sánh.

Hai phép đo tăng trưởng:

- Insertion, gần xếp xong: `104 -> 204 (×1.96)`. Khi n tăng gấp đôi, số phép so sánh gần gấp đôi, cho thấy hành vi gần O(n) trên loại dữ liệu gần xếp xong này.
- Selection, đã xếp: `4950 -> 19900 (×4.02)`. Tỉ lệ gần 4 khi n gấp đôi, phù hợp với O(n²).

Đề xuất: không chọn thuật toán chỉ dựa vào tên hoặc cảm giác. Cần xét đặc điểm dữ liệu thực tế; Insertion phù hợp với dữ liệu nhỏ, đã/gần xếp, còn Selection có số so sánh ổn định nhưng vẫn bậc hai.

## 6. Bộ dữ liệu thử

| Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| `make_data("xáo trộn", 100)` gọi hai lần cùng seed | Hai list giống nhau, có 100 giá khác nhau | Hai list giống nhau, có 100 giá khác nhau |
| `count("selection", [])` | `0` | `0` |
| `count("bubble", [7])` | `0` | `0` |
| `count("selection", make_data("xáo trộn", 100))` | `4950` | `4950` |
| `recommend(100)` | Bốn dòng số đếm đúng như mục 5 | Đúng như mục 5 |
| `growth("selection", "đã xếp", 100)` | `4950 -> 19900 (×4.02)` | `4950 -> 19900 (×4.02)` |
| `count("heap", [3, 1, 2])` | `ValueError: Thuật toán không hợp lệ: heap` | Đúng thông báo |
| `make_data("ngẫu nhiên", 5)` | `ValueError: Loại dữ liệu không hợp lệ: ngẫu nhiên` | Đúng thông báo |

## 7. Độ phức tạp

Gọi n là số phần tử:

| Thuật toán | Tốt nhất (phép so sánh) | Xấu nhất (phép so sánh) |
|---|---:|---:|
| Selection sort | O(n²) | O(n²) |
| Bubble sort có cờ dừng sớm | O(n) | O(n²) |
| Insertion sort | O(n) | O(n²) |

`recommend(n)` tạo bốn bộ dữ liệu và đếm ba thuật toán trên mỗi bộ. Mỗi lần `count` có thể tốn O(n²), vì vậy tổng thời gian của `recommend(n)` là **O(n²)** (hệ số hằng số gồm bốn loại dữ liệu và ba thuật toán). Việc tạo dữ liệu và sắp xếp để dựng các loại dữ liệu cũng không vượt quá O(n²).

`count` sao chép list nên dùng O(n) bộ nhớ phụ; các vòng lặp đếm dùng O(1) bộ nhớ phụ ngoài bản sao.

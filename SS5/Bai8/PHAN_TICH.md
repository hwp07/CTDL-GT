# Phân tích và thiết kế: gợi ý combo GrabFood

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem thực đơn | Không có | `<mã> \| <tên món> \| <giá>` từng dòng | Không có |
| 2. Gợi ý combo sát ngân sách | `str` (ngân sách đồng) | `Combo <tổng> (<k> món): <tên món>, ...` hoặc `Không có món nào vừa ngân sách.` | Ngân sách sai: `Lỗi: Ngân sách phải là số nguyên từ 10.000 đến 2.000.000` |
| 3. Đếm số combo trong ngân sách | `str` (giải pháp `1` hoặc `2`), `str` (ngân sách đồng) | `Có <số> combo trong <ngân_sách>.` | Menu phụ sai: `Lựa chọn không hợp lệ.`<br>Ngân sách sai: `Lỗi: Ngân sách phải là số nguyên từ 10.000 đến 2.000.000` |
| 4. Đo so sánh hai giải pháp | Không có | Bảng `số món \| giải pháp 1 (ms) \| giải pháp 2 (ms)` với `16, 18, 20` | Không có |
| 5. Thoát / Menu chính | `str` (lựa chọn `1`–`5`) | `Chúc ngon miệng!` | Menu chính sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo `menu = make_menu()`.
2. Lặp vô hạn menu chính: gọi `show_menu()`, đọc `choice = input("Chọn chức năng (1-5): ").strip()`.
3. Nếu `choice == "1"`: in từng món trong `menu` dạng `<mã> | <tên món> | <giá>`.
4. Nếu `choice == "2"`: đọc ngân sách qua `parse_budget()`, gọi `best_combo(menu, budget)`, in kết quả combo hoặc `Không có món nào vừa ngân sách.`.
5. Nếu `choice == "3"`: in menu phụ, đọc lựa chọn `1` hoặc `2` (sai in `Lựa chọn không hợp lệ.`), đọc ngân sách qua `parse_budget()`, gọi `count_combos_v1` hoặc `count_combos_v2` và in số combo.
6. Nếu `choice == "4"`: gọi `benchmark(SIZES, budget=150000, number=1)` và in bảng với `16, 18, 20` món.
7. Nếu `choice == "5"`: in `Chúc ngon miệng!` và thoát vòng lặp.
8. Khác: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`.
9. Bắt `ValueError` và in `Lỗi: <thông báo>`.

## 3. Hai giải pháp đếm combo

### Giải pháp 1 (cây lời gọi với 3 món)

Duyệt đệ quy nhị phân từng món (`không chọn` / `chọn`), dừng nhánh khi `current_sum > budget`, xét tối đa $2^n$ tập con với $n$ món.

Ví dụ 3 món `[10, 20, 30]`, ngân sách `30`:

```text
dfs(0, 0, False)
├── bỏ 10 -> dfs(1, 0, False)
│   ├── bỏ 20 -> dfs(2, 0, False)
│   │   ├── bỏ 30 -> dfs(3, 0, False) -> 0
│   │   └── lấy 30 -> dfs(3, 30, True) -> 1
│   └── lấy 20 -> dfs(2, 20, True)
│       ├── bỏ 30 -> dfs(3, 20, True) -> 1
│       └── lấy 30 -> dfs(3, 50, True) -> 0
└── lấy 10 -> dfs(1, 10, True)
    ├── bỏ 20 -> dfs(2, 10, True)
    │   ├── bỏ 30 -> dfs(3, 10, True) -> 1
    │   └── lấy 30 -> dfs(3, 40, True) -> 0
    └── lấy 20 -> dfs(2, 30, True)
        ├── bỏ 30 -> dfs(3, 30, True) -> 1
        └── lấy 30 -> dfs(3, 60, True) -> 0
```

### Giải pháp 2 (nhánh được bỏ qua, vì sao vẫn đúng)

Lọc món giá `<= budget`, sắp xếp tăng dần, dùng đệ quy có ghi nhớ `(idx, rem)` và dừng khi `items[idx] > rem`.

- Nhánh bị bỏ qua: món có giá `> budget`; các món từ `idx` trở đi khi `items[idx] > rem` (mọi món sau đều lớn hơn `rem` nên chỉ giữ nguyên tập hiện tại, đóng góp `1` cách); trạng thái `(idx, rem)` đã tính.
- Vì sao vẫn đúng: tổng giá món không âm nên món vượt ngân sách không thể tạo combo hợp lệ, và số tập con hợp lệ không phụ thuộc thứ tự duyệt.

## 4. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ (số đo) | Chậm hơn khi `n` tăng (`0.71 ms`, `1.00 ms`, `1.40 ms` với `n = 16, 18, 20`) | Nhanh hơn (`0.22 ms`, `0.27 ms`, `0.39 ms` với `n = 16, 18, 20`) |
| Bộ nhớ phụ | $\mathcal{O}(n)$ cho call stack | $\mathcal{O}(n \cdot \text{rem})$ cho bảng nhớ `memo` và call stack |
| Độ sâu đệ quy | Tối đa $n$ | Tối đa $\text{len(items)} \le n$ |
| Độ dễ đọc | Trực quan, dễ bám theo duyệt tập con | Cần thêm bước lọc, sắp xếp và ghi nhớ trạng thái |
| Phù hợp thực đơn 40 món | Không phù hợp khi $2^n$ lớn | Phù hợp khi ngân sách nhỏ/vừa so với thực đơn ($< 1\text{s}$ với 40 món, ngân sách `200.000đ`) |


| Số món | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---|---|
| 16 | 0.71 | 0.22 |
| 18 | 1.00 | 0.27 |
| 20 | 1.40 | 0.39 |

Lựa chọn và lý do: Chọn Giải pháp 2 vì cắt nhánh sớm và ghi nhớ trạng thái giảm nhiều lời gọi lặp, chạy nhanh trên thực đơn lớn khi ngân sách giới hạn.
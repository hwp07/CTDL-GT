# Nhật ký giữ – sửa – loại bỏ (Phần C, Mức AI: AI-2)

Họ tên: ...............................  Mã sinh viên: ...............

Quyết định: **giữ** (đúng ở mọi trường hợp biên, giữ nguyên), **sửa** (giữ cách làm của AI, thêm hoặc thay vài dòng), **loại bỏ** (bỏ cách làm của AI, viết lại).
Bằng chứng: tên test `test_em_` em viết, kết quả của test đó với bản của AI (xanh hay đỏ, dòng thông báo của pytest) và với bản em đã sửa.

| Hàm | Trường hợp biên em thử | Test em viết | Kết quả với bản AI | Quyết định | Dòng gây lỗi và cách sửa | Kết quả sau khi sửa |
|---|---|---|---|---|---|---|
| `remove_all` | Bảng rỗng; 2 phần tử trùng đứng liền nhau; phần tử khớp nằm ở cuối (`tail`); mọi phần tử đều khớp | `test_em_remove_all_adjacent`, `test_em_remove_all_at_tail` | Đỏ (`AssertionError: assert 'TB1 -> KT1 -> TB2 -> None' == 'TB1 -> TB2 -> None'` và `AssertionError: assert 'KT9' == 'TB2'`) | **sửa** | Dòng 24 (`prev = prev.next` chạy cả khi vừa xóa nút khiến bỏ sót nút trùng kế tiếp) và thiếu cập nhật `board.tail` sau vòng lặp. Cách sửa: đưa `prev = prev.next` vào nhánh `else:` và gán `board.tail = prev` trước khi `return`. | Xanh (`passed`) |
| `count_with_prefix` | Danh sách rỗng, không phần tử nào khớp, tất cả phần tử đều khớp | `test_em_count_with_prefix_all_match` | Xanh (`passed`) | **giữ** | Không có lỗi; vòng lặp duyệt từ `head` đến `None` xử lý đúng mọi trường hợp biên. | Xanh (`passed`) |
| `oldest` | Bảng tin rỗng (`head` và `tail` đều là `None`); bảng có 1 phần tử | `test_em_oldest_empty` | Đỏ (`AttributeError: 'NoneType' object has no attribute 'value'`) | **sửa** | Dòng 39 (`return board.tail.value` truy cập `.value` trực tiếp khi `board.tail` là `None`). Cách sửa: thêm `if board.tail is None: return None` trước khi truy cập `.value`. | Xanh (`passed`) |

Kết quả cuối cùng của `python -m pytest -q test_ai_bang_tin.py`: 11 passed

Vì sao 4 test AI viết sẵn đều xanh mà module vẫn sai? Trả lời trong 1-2 câu:

Bộ 4 test của AI chỉ kiểm tra các kịch bản thông thường (happy path): trong `remove_all`, các phần tử cần xóa nằm cách nhau và không ở cuối danh sách nên không kích hoạt lỗi nhảy qua nút liền kề hay lỗi sai con trỏ `tail`; còn ở `oldest`, AI chỉ thử trên danh sách có 3 phần tử mà bỏ qua trường hợp biên bảng tin rỗng.

Nếu em dùng AI trong phần này, ghi lại câu lệnh đã gửi và chỗ em không đồng ý với câu trả lời:

- Câu lệnh: "Đọc mã nguồn bang_tin.py, ai_bang_tin.py, test_ai_bang_tin.py và phân tích các trường hợp biên làm hàm của AI bị sai."
- Chỗ không đồng ý và bằng chứng: AI tự khẳng định trong docstring của `ai_bang_tin.py` rằng "chạy test_ai_bang_tin.py đều xanh" nên hàm đã hoàn thiện. Thực tế, bằng chứng qua 3 test `test_em_remove_all_adjacent`, `test_em_remove_all_at_tail` và `test_em_oldest_empty` cho thấy bản gốc của AI bị lỗi `AssertionError` (sót nút trùng liền kề, sai `board.tail` khi xóa cuối) và `AttributeError` (khi gọi `oldest` trên bảng rỗng).
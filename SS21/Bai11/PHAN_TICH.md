# Phân tích và thiết kế: cước theo vùng và khối lượng

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `table_error` | `limits: list[int \| float]`, `fees: list[int]` | `None` | - Thiếu/thừa mức cước (`len(fees) != len(limits) + 1`): `"số mức cước phải nhiều hơn số ngưỡng một"`<br>- Ngưỡng `<= 0` hoặc trùng/không tăng ngặt: `"ngưỡng phải dương và tăng dần"` |
| `quote` | `zone: str`, `weight: int \| float`, `tables: dict[str, tuple[list, list]]` | `int` (cước của kiện; đúng ngưỡng tính mức của ngưỡng đó, ngưỡng + 1 tính mức trên) | - Tên vùng khác kiểu chữ/khoảng trắng: vẫn chuẩn hóa và trả `int`<br>- Vùng lạ: `"Vùng không hợp lệ: <vùng>"`<br>- Khối lượng `<= 0`: `"Khối lượng không hợp lệ: <weight>"`<br>- Bảng lỗi: `"Bảng cước lỗi (<vùng>): <lý do>"` |
| `quote_many` | `orders: list[tuple[str, str, int \| float]]`, `tables: dict` | `list[str]` gồm các dòng `"<mã> \| <vùng chuẩn> \| <gam> g \| <cước>"` và dòng cuối `"Tổng cước: <tổng>"` | - Đơn lỗi: `"<mã> \| lỗi: <thông báo của quote>"` và không cộng vào tổng<br>- `orders` rỗng `[]`: `["Tổng cước: 0"]`<br>- Không sửa `tables`; 100.000 đơn xong trong < 2 giây |

## 2. Chọn bisect_left hay bisect_right

Chọn **`bisect_left`** vì quy tắc **"đến"** bao gồm cả ngưỡng (`weight <= limits[i]` tính mức `fees[i]`). `bisect_left(limits, weight)` trả về vị trí đầu tiên thỏa `limits[idx] >= weight`, nên khi `weight == limits[i]` sẽ trả đúng `i` (`fees[i]`), còn khi `weight == limits[i] + 1` sẽ trả `i + 1` (`fees[i + 1]`). Nếu dùng `bisect_right`, kiện đúng bằng ngưỡng sẽ bị đẩy sang `i + 1` (tính nhầm lên mức cước trên).

Bảng đối chiếu vùng **liên tỉnh** (`limits = [500, 1000, 2000, 3000, 5000]`, `fees = [32000, 37000, 45000, 52000, 68000, 90000]`):

| Gam (liên tỉnh) | `bisect_left` | `bisect_right` | Cước đúng |
|---|---|---|---|
| 500 | `0` (`32000`) | `1` (`37000`) | `32000` |
| 501 | `1` (`37000`) | `1` (`37000`) | `37000` |
| 3000 | `3` (`52000`) | `4` (`68000`) | `52000` |
| 3001 | `4` (`68000`) | `4` (`68000`) | `68000` |

## 3. Bảng lỗi [500, 500, 2000]

Giả sử `limits = [500, 500, 2000]` và `fees = [22000, 27000, 33000, 45000]`:
- **Với `500` g**: `bisect_left([500, 500, 2000], 500)` tìm phần tử đầu tiên `>= 500`:
  - `lo = 0, hi = 3` → `mid = 1`, `limits[1] = 500 >= 500` → `hi = 1`.
  - `lo = 0, hi = 1` → `mid = 0`, `limits[0] = 500 >= 500` → `hi = 0`.
  - Trả về `0` → `fees[0] = 22000`.
- **Với `700` g**: `bisect_left([500, 500, 2000], 700)`:
  - `lo = 0, hi = 3` → `mid = 1`, `limits[1] = 500 < 700` → `lo = 2`.
  - `lo = 2, hi = 3` → `mid = 2`, `limits[2] = 2000 >= 700` → `hi = 2`.
  - Trả về `2` → `fees[2] = 33000`.
- **Vì sao tra vẫn ra số mà sai ý nghĩa?**: `bisect_left` chỉ dựa vào tính không giảm của mảng để trả về một chỉ số trong `[0, len(limits)]`, nên `fees[idx]` vẫn truy cập được và trả ra một con số mà không báo lỗi. Tuy nhiên, ngưỡng `500` bị lặp khiến mức `fees[1] = 27000` ứng với khoảng rỗng `(500, 500]` (không bao giờ dùng tới), còn kiện `700` g (nằm trong `(500, 2000]`) lại bị nhảy cóc lên `fees[2] = 33000`.

## 4. Thiết kế quote và lưu đồ

Các bước của `quote(zone, weight, tables)`:
- **B1**: Chuẩn hóa tên vùng: `norm_zone = normalize(zone)`.
- **B2**: Nếu `norm_zone` không có trong `tables`, trả về `f"Vùng không hợp lệ: {norm_zone}"`.
- **B3**: Nếu `weight <= 0`, trả về `f"Khối lượng không hợp lệ: {weight}"`.
- **B4**: Lấy `(limits, fees) = tables[norm_zone]`, kiểm tra `err = table_error(limits, fees)`. Nếu `err` khác `None`, trả về `f"Bảng cước lỗi ({norm_zone}): {err}"`.
- **B5**: Tính `idx = bisect_left(limits, weight)` và trả về `fees[idx]`.

```mermaid
flowchart TD
    A["B1: norm_zone = normalize(zone)"] --> B{"norm_zone in tables?"}
    B -- "Không" --> C["Trả về: Vùng không hợp lệ: norm_zone"]
    B -- "Có" --> D{"weight <= 0?"}
    D -- "Có" --> E["Trả về: Khối lượng không hợp lệ: weight"]
    D -- "Không" --> F["err = table_error(limits, fees)"]
    F --> G{"err is not None?"}
    G -- "Có" --> H["Trả về: Bảng cước lỗi (norm_zone): err"]
    G -- "Không" --> I["idx = bisect_left(limits, weight)"]
    I --> J["Trả về fees[idx]"]
```

## 5. Bộ dữ liệu thử

| Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| `quote("nội thành", 500, TABLES)` & `quote("nội thành", 501, TABLES)` (Bẫy 1: đúng ngưỡng & ngưỡng + 1) | `22000` & `27000` | `22000` & `27000` |
| `quote(" ngoại thành ", 3000, TABLES)` & `quote("LIÊN TỈNH", 120, TABLES)` (Bẫy 2: khác kiểu chữ/khoảng trắng) | `42000` & `32000` | `42000` & `32000` |
| `quote("hải đảo", 800, TABLES)` (Bẫy 2: vùng lạ) | `"Vùng không hợp lệ: hải đảo"` | `"Vùng không hợp lệ: hải đảo"` |
| `quote("nội thành", 700, {"nội thành": ([500, 500, 2000], [22000, 27000, 33000, 45000])})` (Bẫy 3: ngưỡng trùng) | `"Bảng cước lỗi (nội thành): ngưỡng phải dương và tăng dần"` | `"Bảng cước lỗi (nội thành): ngưỡng phải dương và tăng dần"` |
| `quote("nội thành", 700, {"nội thành": ([500, 1000], [22000, 27000])})` (Bẫy 3: thiếu mức cước) | `"Bảng cước lỗi (nội thành): số mức cước phải nhiều hơn số ngưỡng một"` | `"Bảng cước lỗi (nội thành): số mức cước phải nhiều hơn số ngưỡng một"` |
| `quote("nội thành", 0, TABLES)` & `quote_many([], TABLES)` (Bẫy 4: khối lượng <= 0 & list rỗng) | `"Khối lượng không hợp lệ: 0"` & `["Tổng cước: 0"]` | `"Khối lượng không hợp lệ: 0"` & `["Tổng cước: 0"]` |
| `quote_many` với 100.000 đơn ngẫu nhiên trên 3 vùng (Bẫy 5: dữ liệu lớn) | Xong trong < 2 giây, tổng khớp | Đạt (toàn bộ 5 test `pytest -q` chạy trong 0.48 giây) |

## 6. Độ phức tạp và kiểm tra bảng một lần

- **Độ phức tạp**: Với $m$ đơn hàng và $k$ ngưỡng mỗi bảng:
  - Mỗi lần `table_error` duyệt $k$ ngưỡng tốn $O(k)$.
  - Mỗi lần `bisect_left` tốn $O(\log k)$.
  - Nếu mỗi đơn trong `quote_many` đều gọi lại `table_error`, tổng thời gian là $O(m \cdot (k + \log k)) = O(m \cdot k)$. Với $m = 100\,000$, việc kiểm tra lặp lại cùng một bảng $100\,000$ lần là dư thừa và làm chậm hệ thống (đặc biệt khi $k$ lớn).
- **Đề xuất kiểm tra mỗi bảng một lần**: Trong `quote_many`, sử dụng một từ điển `error_cache` lưu kết quả `table_error` theo từng vùng đã chuẩn hóa (hoặc kiểm tra mỗi vùng một lần khi gặp lần đầu). Khi đó mỗi bảng chỉ bị kiểm tra tối đa 1 lần, đưa độ phức tạp xuống $O(V \cdot k + m \log k)$ (với $V$ là số vùng), đảm bảo 100.000 đơn chạy mượt mà dưới 2 giây.

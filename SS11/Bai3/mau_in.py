"""Nghiệp vụ kiểm tra mẫu in hóa đơn trên Sapo.

Mẫu in chứa biến trong ngoặc như {ten_khach}, [ma_don], (tong_tien).
Các cặp ngoặc phải mở, đóng đúng cặp và đúng thứ tự.
Phần nằm giữa hai dấu nháy kép là văn bản in nguyên văn.
"""

PAIRS = {")": "(", "]": "[", "}": "{"}


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class LinkedStack:
    """Ngăn xếp cài bằng danh sách liên kết: đỉnh là head."""

    def __init__(self):
        self.head = None
        self._size = 0

    def push(self, value):
        """Đặt value lên đỉnh."""
        node = Node(value)
        node.next = self.head
        self.head = node
        self._size += 1

    def pop(self):
        """Lấy và trả về phần tử ở đỉnh."""
        if self.head is None:
            raise IndexError("ngăn xếp rỗng")

        value = self.head.value
        self.head = self.head.next
        self._size -= 1
        return value

    def peek(self):
        """Xem phần tử ở đỉnh mà không lấy ra."""
        if self.head is None:
            raise IndexError("ngăn xếp rỗng")

        return self.head.value

    def is_empty(self):
        """True nếu ngăn xếp rỗng."""
        return self.head is None

    def size(self):
        """Trả về số phần tử, không cần duyệt."""
        return self._size


def check_template(text):
    """Kiểm tra mẫu in; vị trí được đếm từ 1.

    Trả về None nếu hợp lệ, nếu không trả về thông báo lỗi đầu tiên.
    """
    stack = LinkedStack()
    in_quote = False
    quote_position = 0

    for position, char in enumerate(text, start=1):
        # Dấu nháy kép dùng để bật/tắt chế độ văn bản nguyên văn.
        if char == '"':
            if not in_quote:
                in_quote = True
                quote_position = position
            else:
                in_quote = False
            continue

        # Bỏ qua mọi dấu ngoặc nằm trong cặp nháy kép.
        if in_quote:
            continue

        # Gặp dấu ngoặc mở: đưa ký tự và vị trí vào ngăn xếp.
        if char in "([{":
            stack.push((char, position))

        # Gặp dấu ngoặc đóng: kiểm tra với ngoặc mở gần nhất.
        elif char in ")]}":
            if stack.is_empty():
                return f"Vị trí {position}: dấu '{char}' không có dấu mở"

            opening_char, opening_position = stack.peek()

            if opening_char != PAIRS[char]:
                return (
                    f"Vị trí {position}: dấu '{char}' không khớp với "
                    f"'{opening_char}' ở vị trí {opening_position}"
                )

            stack.pop()

    # Ưu tiên báo lỗi nháy kép chưa đóng.
    if in_quote:
        return f"Vị trí {quote_position}: dấu nháy kép chưa được đóng"

    # Nếu còn ngoặc mở, báo ngoặc mở gần cuối nhất.
    if not stack.is_empty():
        opening_char, opening_position = stack.pop()
        return f"Vị trí {opening_position}: dấu '{opening_char}' chưa được đóng"

    return None


def is_balanced(text):
    """True nếu mẫu in hợp lệ."""
    return check_template(text) is None


def clean(text):
    """Bỏ khoảng trắng hai đầu; kiểm tra độ dài mẫu."""
    text = text.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError("Mẫu in phải có từ 1 đến 200 ký tự")
    return text


def add_template(templates, text):
    """Thêm mẫu hợp lệ vào danh sách và trả về mẫu vừa thêm."""
    text = clean(text)
    error = check_template(text)

    if error is not None:
        raise ValueError(error)

    templates.append(text)
    return text


def make_templates():
    """Các mẫu đang dùng."""
    return [
        "Khách: {ten_khach} - Đơn [ma_don]",
        "Tổng tiền: (tong_tien) đồng",
        'Ghi chú: "(không xuất hóa đơn đỏ" {ghi_chu}'
    ]

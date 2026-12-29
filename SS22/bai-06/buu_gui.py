"""Tra số hiệu bưu gửi EMS của Bưu điện Việt Nam (VNPost): list xếp sẵn + tìm kiếm nhị phân và set; đo thời gian, bộ nhớ."""
from bisect import bisect_left
import random
import sys
import timeit


def make_codes():
    """Có sẵn. Dữ liệu mẫu: các số hiệu đang lưu kho, đã xếp tăng dần."""
    return ["EE100200301VN", "EE100200315VN", "EE100200342VN", "EE100200388VN", "EE100200410VN",
            "EE100200457VN", "EE100200493VN", "EE100200520VN"]


def check_code(text):
    """Số hiệu dạng EE + 9 chữ số + VN (không phân biệt hoa thường); trả chuỗi viết hoa."""
    code = text.strip().upper()
    if len(code) != 13 or not code.startswith("EE") or not code.endswith("VN") or not code[2:11].isdigit():
        raise ValueError("Số hiệu phải có dạng EE, 9 chữ số, VN")
    return code


class Tracker:
    """Kho bưu gửi: codes là list luôn xếp tăng dần, code_set là set cùng nội dung (hai cấu trúc luôn khớp)."""

    def __init__(self, codes=()):
        self.codes = sorted(codes)
        self.code_set = set(self.codes)

    def has_list(self, code):
        """Có số hiệu trong list không: tìm vị trí bằng bisect rồi so một phần tử; không dùng in trên list."""
        idx = bisect_left(self.codes, code)
        # bisect_left có thể trả về len(self.codes) nếu code lớn hơn mọi phần tử, nên phải kiểm tra biên.
        return idx < len(self.codes) and self.codes[idx] == code

    def has_set(self, code):
        """Có số hiệu trong set không."""
        return code in self.code_set

    def add(self, text):
        """Nhận bưu gửi vào kho; trả (số hiệu, vị trí trong list)."""
        code = check_code(text)
        if code in self.code_set:
            raise ValueError(f"Số hiệu đã có: {code}")
        pos = bisect_left(self.codes, code)
        self.codes.insert(pos, code)
        self.code_set.add(code)
        return code, pos

    def deliver(self, text):
        """Phát xong: bỏ số hiệu khỏi cả list và set; trả số hiệu."""
        code = check_code(text)
        if code not in self.code_set:
            raise ValueError(f"Không có số hiệu: {code}")
        pos = bisect_left(self.codes, code)
        self.codes.pop(pos)
        self.code_set.remove(code)
        return code

    def batch(self, text):
        """Kiểm tra nhiều số hiệu (cách nhau bởi khoảng trắng hoặc dấu phẩy); trả (list có, list không có) theo thứ tự nhập."""
        tokens = text.replace(",", " ").split()
        if not tokens:
            raise ValueError("Chưa nhập số hiệu nào")
        # Kiểm tra hợp lệ toàn bộ trước khi phân loại để một số hiệu sai làm cả lượt báo lỗi.
        checked_codes = [check_code(tok) for tok in tokens]
        found = []
        missing = []
        for code in checked_codes:
            if self.has_list(code):
                found.append(code)
            else:
                missing.append(code)
        return found, missing


def benchmark(sizes=(100000, 200000, 400000), queries=20000):
    """Mỗi n một dòng (n, ms list nhị phân, ms set, KB list, KB set) cho cùng queries số hiệu ngẫu nhiên; hạt giống 20."""
    rng = random.Random(20)
    rows = []
    for n in sizes:
        pool = [f"EE{k:09d}VN" for k in rng.sample(range(10 ** 9), n)]
        tracker = Tracker(pool)
        half = queries // 2
        qs = [f"EE{rng.randrange(10 ** 9):09d}VN" for _ in range(half)] + rng.choices(tracker.codes, k=queries - half)
        ms_list = timeit.timeit(lambda: [tracker.has_list(q) for q in qs], number=1) * 1000
        ms_set = timeit.timeit(lambda: [tracker.has_set(q) for q in qs], number=1) * 1000
        kb_list = sys.getsizeof(tracker.codes) // 1024
        kb_set = sys.getsizeof(tracker.code_set) // 1024
        rows.append((n, round(ms_list, 1), round(ms_set, 1), kb_list, kb_set))
    return rows

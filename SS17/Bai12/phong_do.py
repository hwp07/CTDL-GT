"""Công cụ đo số phép so sánh của ba thuật toán sắp xếp cho nhóm hạ tầng Lazada."""
import random

KINDS = ["xáo trộn", "gần xếp xong", "đã xếp", "xếp ngược"]
NAMES = {"selection": "Selection", "bubble": "Bubble", "insertion": "Insertion"}


def make_data(kind, n, seed=15):
    """Tạo n giá khác nhau theo loại dữ liệu; cùng tham số luôn cho cùng kết quả."""
    if kind not in KINDS:
        raise ValueError(f"Loại dữ liệu không hợp lệ: {kind}")
    if n < 0:
        raise ValueError("n phải không âm")

    rng = random.Random(seed)
    base = rng.sample(range(max(1000, 10 * n)), n)

    if kind == "xáo trộn":
        return base

    ordered = base.copy()
    # Sắp xếp tăng dần bằng Selection sort, không dùng sort()/sorted().
    for i in range(len(ordered)):
        min_index = i
        for j in range(i + 1, len(ordered)):
            if ordered[j] < ordered[min_index]:
                min_index = j
        ordered[i], ordered[min_index] = ordered[min_index], ordered[i]

    if kind == "đã xếp":
        return ordered
    if kind == "xếp ngược":
        return ordered[::-1]

    # Gần xếp xong: đổi chỗ 5 cặp kề nhau bằng bộ sinh ngẫu nhiên riêng.
    if n >= 2:
        swap_rng = random.Random(seed + 1)
        for _ in range(5):
            k = swap_rng.randrange(n - 1)
            ordered[k], ordered[k + 1] = ordered[k + 1], ordered[k]
    return ordered


def count(algorithm, data):
    """Đếm phép so sánh hai phần tử khi sắp xếp bản sao của data."""
    if algorithm not in NAMES:
        raise ValueError(f"Thuật toán không hợp lệ: {algorithm}")

    arr = data.copy()
    comparisons = 0
    n = len(arr)

    if algorithm == "selection":
        for i in range(n - 1):
            min_index = i
            for j in range(i + 1, n):
                comparisons += 1
                if arr[j] < arr[min_index]:
                    min_index = j
            arr[i], arr[min_index] = arr[min_index], arr[i]

    elif algorithm == "bubble":
        for i in range(n - 1):
            swapped = False
            for j in range(n - i - 1):
                comparisons += 1
                if arr[j] > arr[j + 1]:
                    arr[j], arr[j + 1] = arr[j + 1], arr[j]
                    swapped = True
            if not swapped:
                break

    else:  # insertion
        for i in range(1, n):
            key = arr[i]
            j = i - 1
            while j >= 0:
                comparisons += 1
                if arr[j] > key:
                    arr[j + 1] = arr[j]
                    j -= 1
                else:
                    break
            arr[j + 1] = key

    return comparisons


def growth(algorithm, kind, n):
    """So sánh số phép so sánh ở n và 2n."""
    if n < 2:
        return "Không đủ dữ liệu"
    first = count(algorithm, make_data(kind, n))
    second = count(algorithm, make_data(kind, 2 * n))
    ratio = second / first if first else 0
    return f"{first} -> {second} (×{ratio:.2f})"


def recommend(n):
    """Báo số phép so sánh và thuật toán có số đếm thấp nhất cho từng loại."""
    lines = []
    for kind in KINDS:
        counts = [count(algorithm, make_data(kind, n))
                  for algorithm in ("selection", "bubble", "insertion")]
        minimum = min(counts)
        winners = [NAMES[algorithm]
                   for algorithm, value in zip(
                       ("selection", "bubble", "insertion"), counts
                   ) if value == minimum]

        if len(winners) == 3:
            suggestion = "như nhau"
        else:
            suggestion = " hoặc ".join(winners)

        lines.append(
            f"{kind}: {counts[0]} / {counts[1]} / {counts[2]} -> {suggestion}"
        )
    return lines


if __name__ == "__main__":
    print("\\n".join(recommend(100)))
    print("Insertion, gần xếp xong:", growth("insertion", "gần xếp xong", 100))
    print("Selection, đã xếp:", growth("selection", "đã xếp", 100))
    print("n = 1:", growth("bubble", "xáo trộn", 1))
    data = make_data("xáo trộn", 5)
    print(data, count("bubble", data), data)
    for bad in (("heap", data), ("insertion", None)):
        try:
            print(count(*bad) if bad[1] is not None else make_data("ngẫu nhiên", 5))
        except ValueError as error:
            print(error)

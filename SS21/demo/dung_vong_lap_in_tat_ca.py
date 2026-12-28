def binary_search(a, value):
    low, step = 0, 0
    high = len(a) - 1

    while low <= high:
        mid = (low + high) // 2
        step += 1

        if a[mid] == value:
            index_left, index_right = mid, mid

            while index_left >= 0 and a[index_left] == value:
                index_left = -1

            while index_right < len(a) and a[index_right] == value:
                index_right += 1

            return mid, step
        elif a[mid] > value:
            high = mid - 1
        else:
            low = mid + 1

    return None, step

a = [1, 4, 3, 7, 8, 2, 5, 6]
a.sort()
print(a)
value = 6
index_left, index_right, step = binary_search(a, value)

if value is not None:
    print(f"Tim thay phan tu {value} tron mang tai cac vi tri: ")

    for i in range(index_left + 1, index_right):
        print(i, end=" ")

    print(f"\nSau {step} buoc tim kiem")
else:
    print(f"Khong tim thay phan tu {value} sau {step} buoc tim kiem")
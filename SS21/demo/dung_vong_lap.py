def binary_search(a, value):
    low, step = 0, 0
    high = len(a) - 1

    while low <= high:
        mid = (low + high) // 2
        step += 1

        if a[mid] == value:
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
index, step = binary_search(a, value)

if value is not None:
    print(f"Tim thay phan tu {value} tai vi tri {index} sau {step} buoc tim kiem")
else:
    print(f"Khong tim thay phan tu {value} sau {step} buoc tim kiem")
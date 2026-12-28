def binary_search(a, value, low, high):
    if low <= high:
        mid = (low + high) // 2

        if a[mid] == value:
            return mid
        elif a[mid] > value:
            return binary_search(a, value, low, mid - 1)
            
        else:
            return binary_search(a, value, mid + 1, high)
    return None

a = ["Cường", "Tiến", "Đức","Nam", "Công", "Hạnh"]
a.sort()
print(a)

value = "Đức"

index = binary_search(a, value, 0, len(a) - 1)
if index is not None:
    print(f"Tim thay phan tu {value} tai vi tri {index}")
else:
    print(f"Khong tim thay phan tu {value}")

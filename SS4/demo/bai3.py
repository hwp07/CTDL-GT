# Viết hàm đệ quy đếm số lần xuất hiện của x trong mảng.
def dem_x(a, x):
    if len(a) == 0:
        return 0

    if a[0] == x:
        return 1 + dem_x(a[1:], x)

    return dem_x(a[1:], x)


a = [1, 2, 3, 2, 4, 2, 5]
x = 2

print("So lan xuat hien:", dem_x(a, x))
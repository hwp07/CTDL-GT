# Viết hàm đệ quy tính tích các chữ số của một số nguyên.
def tich_chu_so(n):
    n = abs(n)

    if n < 10:
        return n

    return (n % 10) * tich_chu_so(n // 10)


n = int(input("Nhap n: "))
print("Tich cac chu so:", tich_chu_so(n))
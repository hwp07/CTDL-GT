# Viết hàm đệ quy tính tổng các số chẵn từ 1 đến n.
def sum_de_quy(n):
    if n < 2:
        return 0

    if n % 2 == 0:
        return n + sum(n - 1)

    return sum_de_quy(n - 1)

n = int(input("Nhap n: "))
print("Tong cac so chan la:", sum_de_quy(n))
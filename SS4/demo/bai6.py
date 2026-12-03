def nhi_phan(n):
    if n < 2:
        return str(n)

    return nhi_phan(n // 2) + str(n % 2)


n = int(input("Nhap n: "))

print("So nhi phan:", nhi_phan(n))
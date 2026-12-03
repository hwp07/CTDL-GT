def giaithua(n):
    if n < 2:
        return 1
    return n * giaithua(n - 1)

number = int(input("nhap so: "))
print(f"tinh tong tu 1 den {number}: {giaithua(number)}")
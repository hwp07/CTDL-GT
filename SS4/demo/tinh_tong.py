def tinhtong(n):
    if n < 1:
        return 0
    return n + tinhtong(n - 1)

number = int(input("nhap so: "))
print(f"tinh tong tu 1 den {number}: {tinhtong(number)}")
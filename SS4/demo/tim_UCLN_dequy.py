def gcd(a, b):
    if a % b == 0:
        return b
    return gcd(b, a%b)

number1 = int(input("nhap so thu 1: "))
number2 = int(input("nhao si thu 2: "))

print(f'UCLN({number1}, {number2}) = {gcd(number1, number2)}')
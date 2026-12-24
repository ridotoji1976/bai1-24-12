import math

n = int(input("Nhap mot so nguyen: "))

if n < 2:
    print(f"{n} khong phai la so nguyen to.")
else:
    la_nt = True
    for i in range(2, int(math.isqrt(n)) + 1):
        if n % i == 0:
            la_nt = False
            break
    if la_nt:
        print(f"{n} la so nguyen to.")
    else:
        print(f"{n} khong phai la so nguyen to.")

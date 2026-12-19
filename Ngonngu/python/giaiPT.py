# Giai phuong trinh bac nhat ax + b = 0

a = float(input("Nhap a: "))
b = float(input("Nhap b: "))

if a != 0:
    x = -b / a
    print("Phuong trinh co nghiem x =", x)
elif b == 0:
    print("Phuong trinh co vo so nghiem")
else:
    print("Phuong trinh vo nghiem")

import math
a, b, c = map(int, input().split())
if a>0 and b>0 and c>0 and (a+b)>c and (a+c)>b and (b+c)>a:
    p = (a+b+c) / 2
    cv = a+b+c
    s = math.sqrt(p * (p-a) * (p-b) * (p-c))
    print("Đo là ba canh cua tam giac")
    print(cv, s)
else:
    print("Đo khong phai ba canh tam giac")
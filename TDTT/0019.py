a = int(input())
d = a % 10
c = (a // 10) % 10
t = (a // 100) % 10
n = (a // 1000) % 10
cn = a // 10000
tong = d + c + t + n + cn
nut = tong % 10
print(nut)
if nut in [9]:
   print("may man")
else:
   print("chua may man")
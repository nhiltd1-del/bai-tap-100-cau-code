n = int(input())
if n == 1:
    so_tien = 12000
elif n <= 30:
    so_tien = 12000 + (n-1) * 10000
else:
    so_tien = 12000 + 29 * 10000 + (n-30) * 9000
print(so_tien)
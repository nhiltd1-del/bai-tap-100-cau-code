t, n = map(int, input().split())
if t in [1, 3, 5, 7, 8, 10, 12]:
    ngay = 31
elif t in [4, 6, 9, 11]:
    ngay = 30
elif t in [2]:
    if n % 400 == 0 or ( n % 4 ==0 and n % 100 != 0):
        ngay = 29
    else:
        ngay = 28
print(ngay)
   

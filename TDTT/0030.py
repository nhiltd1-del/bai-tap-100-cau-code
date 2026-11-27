import math 
n = int(input())
count = 0
limit = math.isqrt(n)
for i in range(1, limit +1):
    if n % i == 0:
        count += 1
        if i != n//i:
            count += 1
if count ==2:
    print("YEs")
else:
    print('No')
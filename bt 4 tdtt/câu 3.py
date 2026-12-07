#Viết chương trình tính giai thừa của một số nguyên n cho trước (n!=1×2×…×n)
#với 0 < n < 100.
n = int(input())
result = 1
if 0<n<100:
    for x in range(1, n+1):
        result *=x
print(result)
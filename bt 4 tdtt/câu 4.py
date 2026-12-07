#Viết chương trình nhập vào một số nguyên n và in ra màn hình số chữ số (trừ dấu)
#của số đó. Không dùng kiểu dữ liệu string
n = int(input())
count = 0
if n == 0:
    count = 1
else:
    n = abs(n)
    while n > 0:
        n //= 10
        count +=1
print(count)
n = int(input())
a = n // 5000
# lấy phần dư còn lại sau khi đổi ra số tờ 5000
n %= 5000
b = n // 2000
#Lấy phần dư còn lại sau khi đổi ra số tờ 1000
n %= 2000
c = n // 1000
print(a, b, c)

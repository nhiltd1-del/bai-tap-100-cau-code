n = int(input())
if 100<=  n < = 999:
    a = n // 100
    b = (n// 10) % 10
    c = n %10
    reversed_n = c *100 + b *10 + a
print(reversed_n)
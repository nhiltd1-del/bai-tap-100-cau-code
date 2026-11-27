# cho ngày tháng năm và in ra ngày thyangs năm tiếp theo với dạng đ/mm/yy
d, m, y = map(int, input().split())
A = [1, 3, 5, 7, 8, 10]
B = [ 4, 6, 9, 11]
if m in A: mx = 31
elif m in B: mx = 30
else:
    if y % 400 == 0 or ( y % 4 == 0 and y % 100 != 0):
        mx = 29
    else:
        mx = 28
d += 1
if d > mx:
    d = 1
    m += 1
if m == 12:
    m = 1
    y += 1
print(f'{d:02d}/{m:02d}/{y}')


# tìm ngày tiếp theo khi cho ngày tháng năm 
d, m, y  = map(int, input().split())
A = [ 1, 3, 5, 7, 8, 10 , 12] 
B = [ 4, 6, 9, 11]
if m in A: mx = 31
elif m in B: mx = 30
else:
    if y % 400 == 0: mx = 29 
    else; mx = 29 if y % 4 == 0 and y % 100 else*28
d += 1
if d > mx:
    d = 1
    m += 1
if 
  
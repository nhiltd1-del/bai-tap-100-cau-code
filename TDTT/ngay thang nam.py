#  nhập vào ngày tháng năm và in ra ngày  tiếp theo liền kề với ngày ấy
d, m, y = map(int, input().split())
# Xác định số ngày  tối đa của tháng m (lưu ý tháng 2 của năm nhuận)
# cho vào 1 list
A = [1, 3, 5, 7 , 8, 10, 12]
B = [4, 6, 9, 11]
if m in A: mx = 31
elif m in B: mx = 30
else:
    if y % 400 == 0: mx = 29
    else: mx = 29 if y % 4 == 0 and y % 100 != 0 else 28
# Cập nhật ngày tháng năm tiếp theo và in ra màn hình theo dạng dd/mm/yy
d += 1
if d > mx:
    d = 1
    m += 1
if m > 12:
    m = 1
    y +=1
print(f"{d:02d}/{m:02d}/{y}")
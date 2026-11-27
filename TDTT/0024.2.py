n = int(input())
dem = 0
# cho biến i chạy từ 1 đến kia
for i in range(1, n+1):
    # nếu biến i chia hết cho 3 thì tự giác cộng đồn cho 1
    if i % 3 == 0:
       dem += 1
print(dem)

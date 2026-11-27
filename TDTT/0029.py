import math # Bài 28 theo cách của AI chỉ 
n = int(input())
count = 0
limit = math.isqrt(n) #lấy phân nguyên căn bậc 2 của n
for i in range(1, limit + 1):# Cho chạy từ 1 đến căn bậc 2 của n
    if n % i == 0:
        count += 1
        if i != n//i:
           count +=1
print(count)
# Tối ưu về tốc độ và chạy nhanh hơn cách kia
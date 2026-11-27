n = int(input())
tong = 0
# cho biến i chạy từ số chẵn 2 đến n với bước nhảy là 2
for i in range(2, n+1, 2):
    # tính tổng bằng cách cộng thêm cách phần tử mà biến i chạy qua
    tong += i
print(tong)
        

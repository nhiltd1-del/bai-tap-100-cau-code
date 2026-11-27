n = int(input())
# chia điều kiện
if n < 3:
    print("-")
else:
    # cho chạy từ 3 và bước nhảy là 3
    for i in range(3, n+1, 3):
        # in ra số chạy từ 3 đến hết theo hàm 
        print(i, end=" ")
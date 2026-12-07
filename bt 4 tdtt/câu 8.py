n = int(input().strip())

ket_qua = 1
i = 2

# Thử chia n cho từng số i từ 2 trở đi
while i * i <= n:
  # Cứ chia hết cho i thì chia mãi cho đến khi hết chia hết
  while n % i == 0:
    ket_qua = i  # Lưu lại ước nguyên tố hiện tại
    n = n // i  # Thu nhỏ n lại
  i += 1  # Sang số tiếp theo

# Nếu sau khi chia xong mà n vẫn > 1 thì n chính là ước nguyên tố lớn nhất
if n > 1:
  ket_qua = n

print(ket_qua)

# Nhập hai số nguyên dương a, b (a ≤ b). Hãy tính tổng các số nguyên tố trong đoạn
# [a, b]. Mỗi dòng là một bộ test (a b).
import math
def is_prime(x):
    if x < 2:
        return False
    for i in range(3, int(math.isqrt(x)) +1, 2):
        if x % i == 0:
            return False
        return True
    
    
while True:
    try:
        dong = input().strip()
        if not dong:
            continue
        a, b = map(int, dong.split())
        total = 0
        for i in range(a, b +1):
            if is_prime(i):
                total += i
        print(total)
    except EOFError:
        break
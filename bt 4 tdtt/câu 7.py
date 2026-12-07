import math 
def is_prime(x):
    if x < 2 :
        return False
    for i in range(3, math.isqrt(x) +1, 2):
        if x % i == 0:
            return False
        return True
    
total = 0    
a = int(input())
for i in range(1, a+1):
    if is_prime(i):
        total+=i
print(total)
    
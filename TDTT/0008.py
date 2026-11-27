import math
a, b, c = map(int, input().split())
q = (a + b + c) / 2
s = math.sqrt(q * (q-a) * (q-b) * (q-c))
r = (a * b * c) / (4 * s)
print(f"{r:.3f}")
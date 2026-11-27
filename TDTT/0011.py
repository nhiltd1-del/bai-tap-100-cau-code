t = int(input())
h = t // (60 * 60)
m = (t - h * 3600) // 60
s = (t - h *3600 - m * 60)
print(h, m, s)
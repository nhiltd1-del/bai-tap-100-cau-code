a, b = map(float, input().split())
s = (a+b*2) / 3
print(f"{s:.1f}")
if s >=8:
    print("Gioi")
elif 6.5 <= s:
    print("Kha")
elif 5 <= s:
    print("Trung binh")
elif 3.5 <= s:
    print("Yeu")
else:
    print("Kem")
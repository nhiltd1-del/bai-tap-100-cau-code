# input.strip là liệt kê chuỗi và loại bỏ các khoảng trống giữa các số
a = input().strip()
# hàm sum là tính tổng , và cho nó chạy chuỗi và ép về số nguyên để tính tổng của số đã cho
nut = sum(int(ch) for ch in a) % 10
print(nut)
print("may man" if nut == 9 else 'chua may man')
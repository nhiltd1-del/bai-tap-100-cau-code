#VIết chương trình nhập vào một số tới khi được một số nguyên dương thì thôi.
#Kiểm tra số này có phải là số nguyên tố hay không? 
while True:
    n = int(input())
    count = 0
    if n > 0:
       break
print(n)


count = 0
for x in range(1, n+1):
    if n % x == 0:
        count +=1
if count ==2:
    print("YES")
    
            
num = 121
temp = num
total = 0

while temp > 0:
    digit = temp % 10
    total = total * 10 + digit
    temp = temp // 10
if total == num:
    print("palindrome")
else:
    print("not palindomre")
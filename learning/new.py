# n = 5
# fact = 1
# for i in range(1,n+1):
#     fact = fact * i
# print(fact)


# n = int(input("Enter a number : "))
# a=0
# b=1
# for i in range(n):
#     print(a)
    
#     c = a+b
#     a = b
#     b = c
    
    
n = 123
temp = n
count = 0
digits = len(str(n))
while temp > 0:
    digit = temp % 10
    count = count + digit ** digits
    temp = temp // 10
    
if count == n:
    print("amstrong")
else:
    print("not amstrong")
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
    
    
    
# n = 153
# temp = n
# total = 0
# digits = len(str(n))

# while temp > 0:
#     digit = temp % 10
#     total = total + digit ** digits
#     temp = temp // 10
    
# if total == n:
#     print("Amstrong Number")
# else:
#     print("Not amstrong")



# n = "Helloworld"
# count = 0
# constant = 0
# for i in n.lower():
#     if i in "aeiou":
#         count = count + 1
#     else:
#         constant = constant + 1
        
# print(count)
# print(constant)

# n = "python"
# rev = " "
# for i in n:
#     rev = i + rev
# print(rev)


# n = "python"
# rev = ""
# for i in n.lower():
#     rev = i + rev
# if rev == n:
#     print("palindrome")
# else:
#     print("Not palindrome")


# num = 1234
# count = 0
# while num > 0:
#     digit = num % 10
#     count = count * 10 + digit
#     num = num // 10
    
# print(count)


# n = 1234
# total = 0
# count = 0
# while n > 0:
#     digit = n % 10
#     total = total + digit
#     n = n // 10

# print(total)



# num = 1234
# count = 0
# while num > 0:
#     count = count + 1
#     num = num // 10
# print(count)


# numbers = [12, 45, 23, 67, 34]
# largest = numbers[0]
# for i in numbers:
#     if i > largest:
#         largest = i
# print(largest)

# numbers = [12, 45, 23, 67, 34]
# smallest = numbers[0]
# for i in numbers:
#     if i < smallest:
#         smallest = i
# print(smallest)



# numbers = [12, 45, 23, 67, 34]
# largest = numbers[0]
# second_largest = 0
# for i in numbers:
#     if i > largest:
#         second_largest = largest
#         largest = i
#     elif i > second_largest and i != largest:
#         second_largest = i
# print(second_largest)

# rows = 6
# for i in range(1,rows+1):
#     print(" " * (rows - i),end=" ")
#     for j in range(i):
#         print("*",end=" ")
#     print()


# row = 6
# for i in range(row,0,-1):
#     print(" " * (row-i),end=" ")
#     for j in range(i):
#         print("*",end="")
#     print()

# row=6
# for i in range(1,row+1):
#     print(" " * (row-i),end="")
#     for j in range(i):
#         print("*",end=" ")
#     print()


row = 6
for i in range(1,row+1):
    print("" * (row-1),end="")
    for j in range(1,i+1):
        print(j,end="")
    print()
word = "python"
rev = ""
for i in word:
    rev = i + rev
print(rev)

number = int(input())
for i in range(1):
    if number % 2 != 0:
        print("Its an prime number")
    else:
        print("Its not a prime number")
        
        
li = [1,2,3,4,5,6,7]
largest = li[0]
second = None
for i in li:
    if i >  largest:
        second = largest
        largest = i
    elif second == None and i != largest:
        second = i
print(second)

word1 = "malayalam"
temp = word1
rev = ""
for i in temp:
    rev = i + rev
    
if word1 == rev:
    print("Its an palindrome")
else:
    print("Its not a palindrome")
    
    
    
word2 = "helloworld"
character = "o"
count = 0
for i in word2:
    if i in character:
        count = count + 1
print(count)
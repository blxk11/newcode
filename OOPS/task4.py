with open("input.txt", "r") as file:
    lines = file.readlines()

with open("output.txt", "w") as file:
    for line in lines:
        if line.strip():
            file.write(line)

print("Blank lines removed successfully!")



with open("file1.txt", "r") as file:
    data1 = file.read()

with open("file2.txt", "r") as file:
    data2 = file.read()

with open("merged.txt", "w") as file:
    file.write(data1)
    file.write("\n")
    file.write(data2)

print("Files merged successfully!")



with open("input.txt", "r") as file:
    content = file.read()

words = content.split()

words.sort(key=str.lower)

with open("sorted.txt", "w") as file:
    for word in words:
        file.write(word + "\n")

print("Words sorted alphabetically!")




import re

with open("input.txt", "r") as file:
    content = file.read()

emails = re.findall(r'[\w.+-]+@[\w.-]+\.[a-zA-Z]{2,}', content)

with open("emails.txt", "w") as file:
    for email in emails:
        file.write(email + "\n")

print("Email addresses extracted successfully!")

for email in emails:
    print(email)
    
    


import re
from collections import Counter

with open("input.txt", "r") as file:
    content = file.read()

words = re.findall(r'\b\w+\b', content.lower())

word_count = Counter(words)

most_common = word_count.most_common(1)

if most_common:
    print("Most frequent word:", most_common[0][0])
    print("Frequency:", most_common[0][1])
else:
    print("The file is empty.")
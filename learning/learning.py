# for i in range(1,6):
#     for j in range(i):
#         print("*",end=" ")
#     print()
    
# rows = 6
# for i in range(rows,0,-1):
#     for j in range(i):
#         print("*",end=" ")
#     print()

# row = 6
# for i in range(1,row+1):
#     print(" " * (row-i),end="")
#     for j in range(i):
#         print("*", end=" ")
#     print()
    
# rows = 5

# for i in range(1, rows + 1):
#     print("  " * (rows - i), end="")

#     for j in range(i):
#         print("*", end=" ")

#     print()


# row = 5
# for i in range(1,row+1):
#     print("" * (row - i),end="")
#     for j in range(1,i+1):
#         print(j,end="")
#     print()

# rows = 5
# for i in range(rows,0,-1):
#     print("" * (rows+i),end="")
#     for j in range(1,i+1):
#         print(j,end="")
#     print()

# row = 5
# for i in range(1,row+1):
#     for j in range(i):
#         print(i,end="")
#     print()

# row = 5
# for i in range(row,0,-1):
#     for j in range(i):
#         print(i,end="")
#     print()


row = 5
for i in range(1,row+1):
    for j in range(i + 1):
        print(i,end="")
    print()
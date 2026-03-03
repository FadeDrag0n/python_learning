expression = input("Please enter your expression: ")
list1 = []
for char in expression:
    list1.append(int(char))
print(sum(list1))
print(list1)
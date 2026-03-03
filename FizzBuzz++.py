for i in range(1,121):
    res = ""
    if i % 4 == 0: res += "Quad"
    if i % 6 == 0: res += "Hex"
    if "7" in str(i):
        res = (res or str(i)) + "Seven"
    print(res or i)

for i in range(1, 101):
    result = "Fizz" * (i % 3 == 0) + "Buzz" * (i % 5 == 0)
    print(result or i)
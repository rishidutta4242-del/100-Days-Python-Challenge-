num = int(input("Enter a number :"))
steps = 0
while num > 0:
    if num % 2 == 0:
        num = num // 2
    else:
        num -= 1
    steps += 1
print(f"Total number of steps required to reduce the given number to zero is : {steps}")

l1 = [20,31,35,13,67,83]
n = len(l1)
largest = l1[0]
for i in range (0,n):
    if(l1[i] > largest):
        largest = l1[i]
print("Largest element in the list:", largest)
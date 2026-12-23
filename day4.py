print("Smallest even multiple")
class Solution(object):
    def smallestEvenMultiple(self, n):
        arr = []
        for i in range (1,2*n+1):
            if i % 2 == 0 and i % n == 0:
                arr.append(i)
        min_even_num = min(arr)
        return min_even_num
solution = Solution()
n = int(input("Enter a number:"))
smallest_even_multiple = solution.smallestEvenMultiple(n)
print(F"The smallest even multiple of {n} is : {smallest_even_multiple}")



class Solution(object):
    def subtractProductAndSum(self, n):
        n = abs(n)
        total = 0
        product = 1
        while n > 0 :
            digit = n % 10 
            total = total + digit 
            product = product * digit 
            n = n // 10
        print("Total of digits:", total)
        print("Product of digits:", product)
        return product - total
n = int(input("Enter a number:"))
solution = Solution()
result = solution.subtractProductAndSum(n)
print("The result of subtracting the sum of digits from the product of digits is:", result)
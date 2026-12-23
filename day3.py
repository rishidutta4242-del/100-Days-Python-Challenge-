print("SUM OF NUMBERS")
class Solution(object):
    def sum(self, num1, num2):
        sum_1 = num1 + num2
        return sum_1
solution = Solution()
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
result = solution.sum(num1, num2)
print(f"The sum of {num1} and {num2} is: {result}")

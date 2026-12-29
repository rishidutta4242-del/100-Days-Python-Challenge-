class Solution(object):
    def isPalindrome(self, x):
        original = x
        rev = 0
        while x > 0:
            digit = x%10
            rev = (rev * 10)+digit
            x //= 10
        if (rev ==  original):
            return True
        else:
            return False
x = int(input("Enter a number to check if it is a palindrome:"))
Solution = Solution()
ans = Solution.isPalindrome(x)
print("The number is a palindrome:", ans)
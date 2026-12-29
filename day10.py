class Solution(object):
    def isPowerOfTwo(self, n):
        for i in range(100):
            if n == pow(2,i):
                return True 
        return False    
n = int(input("Enter a number: "))
Solution = Solution()
ans = Solution.isPowerOfTwo(n)
print("Result:", ans)
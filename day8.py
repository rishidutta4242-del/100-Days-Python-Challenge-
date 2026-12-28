class Solution(object):
    def numberOfMatches(self, n):
        count = 0
        while n > 1:
            rev = n // 2
            count += rev
            n -= rev
        return count 
n = int(input("Enter the number of teams:"))
Solution = Solution()
result = Solution.numberOfMatches(n)
print("The total number of matches played in the tournament is:", result)
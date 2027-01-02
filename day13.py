class Solution(object):
    def runningSum(self, nums):
        for i in range (1,len(nums)):
            nums[i] += nums[i-1]
        return nums         
n = int(input("Enter the number of elements:"))
nums = []
for i in range(0,n):
    print("Enter the elements:")
    nums.append(int(input()))
Solution = Solution()
print(Solution.runningSum(nums))
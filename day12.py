class Solution(object):
    def plusOne(self, digits):
        for i in range(len(digits)-1,-1,-1):
            if digits[i] == 9:
                digits[i] = 0
            else:
                digits[i] += 1
                return digits
        return [1] + digits  
n = int(input("Enter the number of digits:")) 
digits = []
for i in range(0,n):
    print("Enter the digits:")
    digits.append(int(input()))
Solution = Solution()
print(Solution.plusOne(digits))
class Solution(object):
    def maximumWealth(self, accounts):
        maximum = []
        for i in range (0,len(accounts)):
            total = sum(accounts[i])
            maximum.append(total)
            richest = max(maximum)
        return richest
n = int(input("Enter the number of customers:"))
accounts = []
for i in range(0,n):
    print("Enter the number of accounts for customer",i+1,":")
    m = int(input())
    account = []
    for j in range(0,m):
        print("Enter the balance for account",j+1,":")
        account.append(int(input()))
    accounts.append(account)
Solution = Solution()
print(Solution.maximumWealth(accounts))
# https://leetcode.com/problems/richest-customer-wealth/description/

# Leetcode1672
class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
       max_wealth=0
       for i in range(len(accounts)):
           total=0
           for j in range(len(accounts[i])):
               total=total+accounts[i][j]

           if total>max_wealth:
               max_wealth=total

       return max_wealth

class Solution2:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        max_wealth = 0
        for customer in accounts:
            max_wealth = max(max_wealth, sum(customer))
        return max_wealth

class Solution3:
    def  maximumWealth(self, accounts: list[list[int]]) -> int:
        return max(sum(customer) for customer in accounts)
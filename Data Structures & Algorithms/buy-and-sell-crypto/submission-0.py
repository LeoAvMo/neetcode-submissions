class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l = 0 #left is buying price
        r = 1 #right is selling price
        maxProfit = 0
        while r < len(prices):
            profit = prices[r] - prices[l]
            if profit > 0:
                maxProfit = max(maxProfit,profit)
                r += 1
            else:
                l = r
                r += 1
        return maxProfit
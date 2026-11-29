class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        min_price = prices[0]
        for i in range(1,len(prices)):
            min_price=min(min_price,prices[i])
            difference=prices[i]-min_price
            profit = max(profit,difference)
        return profit


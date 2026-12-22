class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        n = len(prices)
        buy = 0

        max_profit = 0
        for sell in range(1, n): 
            if prices[sell] < prices[buy]: 
                buy = sell 

            else: 
                profit = prices[sell] - prices[buy]
                max_profit = max(profit, max_profit)

        return max_profit
        
class Solution:
    def maxProfit(self, prices: list[int]) -> int:

        profit = 0
        left = 0

        for right in range(len(prices)):
            if prices[right] < prices[left]:
                left = right
            else:
                profit = max(profit, prices[right] - prices[left])
        return profit
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        left, right = 0, 1
        max_profit, curr_profit = 0, 0

        while right < len(prices):
            if prices[left] > prices[right]:
                left = right
            else:
                curr_profit = prices[right] - prices[left]
                if curr_profit >= max_profit:
                    max_profit = curr_profit
            right += 1       
            
        return max_profit
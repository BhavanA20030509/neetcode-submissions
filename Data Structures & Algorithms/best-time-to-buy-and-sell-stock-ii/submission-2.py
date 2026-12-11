class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit=0
        prev_price=prices[0]
        for i in range(1,len(prices)):
            profit=prices[i]-prev_price
            if prices[i]>prev_price:
                max_profit+=profit
            prev_price=prices[i]
        return max_profit
        
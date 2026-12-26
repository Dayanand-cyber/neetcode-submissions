class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        minn=max(prices)
        profit=0
        for i in range(len(prices)):
            if minn>prices[i]:
                minn=prices[i]
            profit=max(profit,prices[i]-minn)
        return profit
                   
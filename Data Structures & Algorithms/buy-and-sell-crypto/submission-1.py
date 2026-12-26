class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        minn=max(prices)
        profit=0
        for i in prices:
            if minn>i:
                minn=i
            profit=max(profit,i-minn)
        return profit
                   
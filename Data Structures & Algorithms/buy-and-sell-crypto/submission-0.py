class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l = len(prices)
        max = 0
        diff  = 0
        for i in range (0, l - 1):
            for j in range (i + 1, l):
                diff = prices[j] - prices[i]
                if diff > max:
                    max = diff
        return max
                
        
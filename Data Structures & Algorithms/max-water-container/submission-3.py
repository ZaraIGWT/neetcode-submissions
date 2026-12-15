class Solution:
    def maxArea(self, heights: List[int]) -> int:
        best, area = 0, 0
        n = len(heights)
        i, j = 0, n - 1
        while i < j:
            area = (j-i) * min(heights[i], heights[j])
            best = max(best, area)
            if heights[i] < heights[j]:
                i+=1
            else:
                j-=1
        return best



        
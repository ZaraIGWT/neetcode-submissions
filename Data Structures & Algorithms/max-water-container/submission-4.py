class Solution:
    def maxArea(self, heights: List[int]) -> int:
        i = 0
        best, area = 0, 0
        j = len(heights) -1 
        while i < j: 
            area = (j - i) * min(heights[i], heights[j])
            best = max(best, area)
            if heights[i] == min(heights[i], heights[j]):
                i +=1
            else: 
                j-=1
        return best


        
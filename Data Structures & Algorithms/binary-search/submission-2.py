class Solution:
    def search(self, nums: List[int], target: int) -> int:
        i = 0
        j = len(nums) - 1
        m = 0
        while i <= j: 
            m = i + (j - i + 1)//2
            if nums[m] == target:
                return m
            elif nums[m] > target: 
                j = m - 1
            else:
                i = m + 1
        return -1


        
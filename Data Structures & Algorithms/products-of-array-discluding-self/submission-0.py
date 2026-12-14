class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        before, after = [1 for num in nums], [1 for num in nums]
        before[0] = 1
        for i in range (1, len(nums)):
            before[i] = before [i - 1] * nums[i - 1]
        after [len(nums) - 1] = 1
        j = len(nums) - 2
        while j >= 0:
            after[j] = after[j+1] * nums[j+1]
            j -=1
        result = [1 for num in nums]
        for i in range(len(nums)):
            result[i] = before[i] * after [i]
        return result







        
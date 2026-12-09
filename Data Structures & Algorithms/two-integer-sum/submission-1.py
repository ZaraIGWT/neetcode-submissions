class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        result = []
        diff = 0
        result = []
        for i in range(len(nums) -1):
            diff = target - nums[i]
            for j in range (i + 1, len(nums)):
                if nums[j] == diff:
                    result.append(i)
                    result.append(j)
                    return result 




        
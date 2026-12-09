class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        diff = 0
        result = []
        for i in range(len(nums)): 
            diff = target - nums[i]
            if diff in seen:
                result.append(seen[diff])
                result.append(i)
                return result
            seen[nums[i]] = i


 




        
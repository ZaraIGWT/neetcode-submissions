class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        diff = 0
        result = []
        for index, num in enumerate(nums):
            diff = target - num
            if diff in seen:
                result.append(seen.get(diff))
                result.append(index)
                return result
            else: 
                seen[num] = index


 




        
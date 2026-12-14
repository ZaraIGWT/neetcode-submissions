class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums)
        result = []
        n = len(nums)
        seen = set()
        for i in range (n - 2):
            if nums[i] not in seen:
                j = i + 1
                k = n - 1
                target = - nums[i]
                seen_ = set()
                while  j < k:
                    if nums[j] + nums[k] < target:
                        j +=1
                    elif nums[j] + nums[k] > target: 
                        k -=1
                    else: 
                        if nums[j] not in seen_:
                            result.append([nums[i], nums[j], nums[k]])
                            seen_.add(nums[j])
                        k -= 1
                        j += 1
                seen.add(nums[i])
        return result
            






        
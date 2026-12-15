class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums)
        result = []
        n = len(nums)
        for i in range (n - 2):
            if nums[i] == nums[i-1] and i!= 0:
                continue
            j = i + 1
            k = n - 1
            target = - nums[i]
            while  j < k:
                if nums[j] + nums[k] < target:
                    j +=1
                elif nums[j] + nums[k] > target: 
                    k -=1
                else: 
                    result.append([nums[i], nums[j], nums[k]])
                    k -= 1
                    j += 1
                    while nums[k] == nums[k + 1] and k > i:
                        k -=1
                    while nums[j] == nums[j - 1] and j < k:
                        j +=1
        return result
            






        
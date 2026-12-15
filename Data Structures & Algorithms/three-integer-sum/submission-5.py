class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums)
        i, j, k = 0, 0, 0
        result = []
        n = len(nums)
        for i in range(n):
            if i != 0 and nums[i] == nums[i-1]:
                continue
            j = i + 1
            k = n - 1
            target = - nums[i]
            while j < k:
                sum = nums[j] + nums[k]
                if sum < target: 
                    j +=1
                elif sum > target:
                    k -=1
                else:
                    result.append([nums[i], nums[j], nums[k]])
                    k -=1
                    j +=1
                    while nums[j] == nums[j-1] and j < k:
                        j +=1
                    while nums[k] == nums[k+1] and k > j:
                        k -=1
        return result

        
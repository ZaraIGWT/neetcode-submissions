class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums)
        i, j, k, total = 0, 0, 0, 0
        result = []
        n = len(nums)
        for i in range(n):
            if i!= 0 and nums[i] == nums[i-1]:
                continue
            j = i + 1
            k = n - 1
            target = - nums[i]
            while j < k:
                total = nums[j] + nums[k]
                if total < target: 
                    j+=1
                elif total > target: 
                    k-=1
                else:
                    result.append([nums[i], nums[j], nums[k]])
                    j+=1
                    k-=1
                    while j < n and nums[j] == nums[j-1] :
                        j+=1
                    while k > 0 and nums[k] == nums[k+1]:
                        k-=1
        return result
        
class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums)
        n = len(nums)
        result = []
        for i in range(n - 2):
            if nums[i] == nums[i-1] and i != 0:
                continue
            j, k= i + 1, n - 1
            sum, target = 0, - nums[i]
            while j < k:
                sum = nums[j] + nums[k]
                if sum < target: 
                    j+=1
                elif sum > target: 
                    k -=1
                else: 
                    result.append([nums[i], nums[j], nums[k]])
                    k -=1
                    j +=1
                    while nums[j] == nums[j - 1] and j < k:
                        j +=1
                    while nums[k] == nums[k + 1] and k > j: 
                        k -=1
        return result

                    

    

            






        
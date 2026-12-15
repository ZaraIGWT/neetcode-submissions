class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        result = []
        product = 1
        for i in range(len(nums)):
            result.append(product)
            product *= nums[i]
        j = len(nums) - 1
        product = 1
        while j >= 0: 
            result[j] *= product
            product *= nums[j]
            j -=1
        return result
        
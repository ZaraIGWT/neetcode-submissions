class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        result = [1] * n
        product = 1
        for i in range(n):
            result[i] = product
            product *= nums[i]
        i, product = n - 1, 1
        while i>= 0:
            result[i] *= product 
            product *= nums[i]
            i-=1
        return result
            

            








        
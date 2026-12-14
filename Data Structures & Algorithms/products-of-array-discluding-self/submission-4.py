class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        before, after, result = [1] * n, [1] * n, [1] * n
        b_product, a_product = 1, 1
        for i in range(n):
            before[i] = b_product
            b_product *= nums[i]
            after[n - i - 1] = a_product
            a_product *= nums[n - i - 1]
        for i in range(n):
            result[i] = before[i] * after[i]
        return result
            

            








        
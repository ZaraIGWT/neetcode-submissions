class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        i = 0
        j = len(numbers) - 1
        result = []
        sum = 0
        while i <= j:
            sum = numbers[i] + numbers[j]
            if sum == target:
                result.append(i + 1)
                result.append(j + 1)
                return result
            elif sum > target:
                j -= 1
            else:
                i += 1


        




        
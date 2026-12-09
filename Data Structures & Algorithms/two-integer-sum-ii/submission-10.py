class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        l = len(numbers)
        i = 0
        j = l - 1
        result = []
        while i < j:
            sum = numbers[i] + numbers[j]
            if sum == target:
                result.append(i+1)
                result.append(j+1)
                return result
            elif sum < target:
                i +=1
            else: 
                j -=1
        return result
        




        
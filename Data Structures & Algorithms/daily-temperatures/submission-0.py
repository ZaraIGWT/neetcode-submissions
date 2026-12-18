class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        result = [0 for t in temperatures]
        for index in range(len(temperatures)):
            while stack and temperatures[stack[-1]] < temperatures[index]:
                result[stack[-1]] = index - stack[-1]
                stack.pop()
            stack.append(index)
        return result 
        


        
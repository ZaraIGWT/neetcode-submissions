class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) % 2 == 1:
            return False
        dic = {"(" : ")", "{" : "}", "[" : "]"}
        stack = []
        for c in s: 
            if c in dic:
                stack.append(c)
            elif len(stack) <= 0 or c != dic[stack.pop()]:
                return False
        return not stack

        
        
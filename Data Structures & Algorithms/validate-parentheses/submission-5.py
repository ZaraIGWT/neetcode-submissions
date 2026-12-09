class Solution:
    def isValid(self, s: str) -> bool:
        dic = {"{": "}", "(": ")", "[": "]"}
        temp = []
        for c in s: 
            if c in dic: 
                temp.append(c)
            elif len(temp) == 0 or dic[temp.pop()] != c: 
                return False
        return not temp
                

        
        
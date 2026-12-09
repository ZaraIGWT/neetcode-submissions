class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_len = len(s) 
        t_len = len(t)
        if s_len != t_len:
            return False
        counts = {}
        for ch in s:
            counts[ch] = counts.get(ch, 0) + 1

        for ch in t:
            counts[ch] = counts.get(ch, 0) - 1
        
        for key in counts: 
            if counts[key] != 0:
                return False
        return True


    def isAnagram2(self, s: str, t: str) -> bool:
        return sorted(s) == sorted(t)



        
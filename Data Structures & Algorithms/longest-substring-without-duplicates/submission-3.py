class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        n = len(s)
        dic = {}
        best = 0
        left = 0
        substring = ''
        for i in range(n):
            if s[i] in dic:
                left = max(left, dic[s[i]] + 1)
                substring = s[left : i + 1]

            else: 
                substring += s[i]
            dic[s[i]] = i
            best = max(best, len(substring))
        return best



        
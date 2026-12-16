class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        n = len(s)
        sequence, best, left= 0, 0, 0
        index = {}
        seen = set()
        for i in range(n):
            if s[i] in seen:
                last_seen = index.get(s[i])
                left = max(last_seen + 1, left)
                index[s[i]] = i
                best = max(best, sequence)
                sequence = i - left + 1
            else: 
                sequence +=1 
                index[s[i]] = i
                seen.add(s[i])
        best = max(best, sequence)
        return best



        
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        seen = {}
        left = 0
        best = 0
        for current in range(len(s)):
            seen[s[current]] = seen.get(s[current], 0) + 1
            max_count = max(seen.values())
            while (current - left + 1) > max_count + k: #invalid window
                seen[s[left]] -=1
                max_count = max(seen.values())
                left += 1
            best = max(best, current - left + 1)
        return best 






            




        
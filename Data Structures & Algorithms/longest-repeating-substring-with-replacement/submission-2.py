class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        seen = {}
        left, current, max_count, best= 0, 0, 0, 0
        n = len(s)
        for current in range(n):
            seen[s[current]] = seen.get(s[current], 0) + 1
            max_count = max(list(seen.values()))
            while max_count + k < current - left + 1:
                seen[s[left]] -=1
                # max_count = max(seen.values())
                left +=1
            best = max(best, current - left + 1)
        return best




        
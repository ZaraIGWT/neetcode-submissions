class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        target = {}
        for c in s1:
            target[c] = target.get(c, 0) + 1
        seen = {}
        left = 0
        count = len(s1)
        for current in range(len(s2)):
            seen[s2[current]] = seen.get(s2[current], 0) + 1
            if current - left + 1 > count:
                seen[s2[left]] = seen.get(s2[left]) - 1
                if seen[s2[left]] == 0:
                    del seen[s2[left]]
                left += 1
            if (current - left + 1) == count and seen == target: 
                return True
        return False

            
        
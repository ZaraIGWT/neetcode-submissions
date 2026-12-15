class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen = set()
        seen.update(nums)

        sequence, best = 0, 0
        for num in seen:
            if num-1 in seen:
                continue
            sequence = 1
            while num+1 in seen: 
                sequence += 1
                num +=1
            best = max(best, sequence)
        return best
                

        
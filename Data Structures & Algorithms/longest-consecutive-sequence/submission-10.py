class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen = set()
        seen.update(nums)
        sequence, best = 0, 0
        for num in seen:
            if num-1 in seen:
                continue
            current = num
            while current in seen: 
                sequence +=1
                current +=1
            best = max(best, sequence)
            sequence = 0
        return best
                

        
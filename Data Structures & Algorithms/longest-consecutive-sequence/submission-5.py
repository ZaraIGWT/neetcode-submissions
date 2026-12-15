class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        starts = []
        seen = set()
        seen.update(nums)
        for num in nums: 
            if num-1 not in seen:
                starts.append(num)
        sequence, best = 0, 0
        for start in starts:
            sequence = 0
            num = start
            while num in seen: 
                sequence += 1
                num +=1
            best = max(best, sequence)
        return best
                

        
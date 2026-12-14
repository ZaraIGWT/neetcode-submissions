class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        seen = {}
        for num in nums:
            seen[num] = seen.get(num, 0) - 1
        result = list(seen.items())
        result = [(count, num) for (num, count) in result]
        heapq.heapify(result)
        my_result = []
        for i in range(k):
            my_result.append(heapq.heappop(result)[1])
        return my_result



        
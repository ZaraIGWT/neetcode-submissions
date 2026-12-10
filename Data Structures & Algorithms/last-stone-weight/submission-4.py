class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        stones = [-1 * x for x in stones]
        heapq.heapify(stones)
        h = stones
        while len(h) > 1:
            self.smash(h)
        if not h:
            return 0
        return - h[0]

    def smash(self, h: List[int]) -> None:
        x, y = -1 * heapq.heappop(h), -1 * heapq.heappop(h)
        if x != y:
            heapq.heappush(h, -(max(x, y) - min(x, y)))
        
        


        
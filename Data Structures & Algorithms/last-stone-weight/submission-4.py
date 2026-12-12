import heapq

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heapq.heapify_max(stones)
        while len(stones) > 1:
            heaviest = heapq.heappop_max(stones)
            second_heaviest = heapq.heappop_max(stones)

            remainder = heaviest - second_heaviest
            if remainder:
                heapq.heappush_max(stones, remainder)
        
        if stones:
            return stones[0]
        return 0
        
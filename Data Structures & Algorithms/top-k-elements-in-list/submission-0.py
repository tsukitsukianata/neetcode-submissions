import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        counts = {}
        heap = []

        for num in nums:
            counts[num] = counts.get(num, 0) + 1

        for num in counts:

            heapq.heappush(heap, (counts[num], num))

            if len(heap) > k:
                heapq.heappop(heap)

        return [num for freq, num in heap]


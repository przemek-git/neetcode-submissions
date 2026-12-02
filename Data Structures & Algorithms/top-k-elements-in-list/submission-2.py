from _heapq import heapify
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = Counter(nums)
        heap = [(count, num) for num, count in freq.items()]
        heapq.heapify_max(heap)
        res = []
        for i in range(k):
            most_frequent = heapq.heappop_max(heap)
            res.append(most_frequent[1])
        return res
from heapq import heapify, heappush, heappop

class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.k = k
        self.heapq = nums
        heapify(self.heapq)
        while len(self.heapq) > k:
            heappop(self.heapq)

    def add(self, val: int) -> int:
        heappush(self.heapq, val)
        if len(self.heapq) > self.k:
            heappop(self.heapq)
        return self.heapq[0]

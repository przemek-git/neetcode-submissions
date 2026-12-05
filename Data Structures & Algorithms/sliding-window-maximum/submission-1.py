class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        output = []

        windowNums = []
        heapq.heapify_max(windowNums)


        l = 0
        for r in range(len(nums)):
            heapq.heappush_max(windowNums, (nums[r], r))
            if r - l + 1 == k:
                while windowNums[0][1] < l:
                    heapq.heappop_max(windowNums)
                output.append(windowNums[0][0])
                l += 1

        return output
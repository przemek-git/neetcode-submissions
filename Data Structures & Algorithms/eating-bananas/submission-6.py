class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        maxSpeed = max(piles)
        minSpeed = 1

        currentBest = maxSpeed

        while minSpeed <= maxSpeed:
            mid = (minSpeed + maxSpeed) // 2

            totalTime = 0
            for bananas in piles:
                totalTime += math.ceil(float(bananas) / mid)
            if totalTime <= h:
                currentBest = mid
                maxSpeed = mid - 1
            else:
                minSpeed = mid + 1

        return currentBest
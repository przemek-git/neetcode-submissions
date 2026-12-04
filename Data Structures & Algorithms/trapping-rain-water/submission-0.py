class Solution:
    def trap(self, height: List[int]) -> int:
        maxLeft, maxRight, trapped = 0, 0, 0

        leftBoundries = [0] * len(height)
        for i in range(1, len(height)):
            maxLeft = max(height[i - 1], maxLeft)
            leftBoundries[i] = maxLeft

        boundries = [0] * len(height)
        for i in range(len(height) - 2, -1, -1):
            maxRight = max(height[i + 1], maxRight)
            boundries[i] = min(leftBoundries[i], maxRight)

        for i in range(len(boundries)):
            trapped += max(0, boundries[i] - height[i])

        return trapped 
              
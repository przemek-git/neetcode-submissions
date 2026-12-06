class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = [] # [(index, height)]
        maxArea = 0

        for i, h in enumerate(heights):
            lastIndex = i
            while stack and stack[-1][1] > h:
                index, height = stack.pop()
                maxArea = max(maxArea, height * (i - index))
                lastIndex = index
            stack.append((lastIndex, h))
         
        while stack:
            index, height = stack.pop()
            maxArea = max(maxArea, height * (len(heights) - index))
        
        return maxArea
        
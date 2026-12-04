class Solution:
    def trap(self, height: List[int]) -> int:
        maxLeft = []
        maxRight = [0] * len(height)
        minLR = []
        maxHeight = 0
        for i in range(len(height)):
            maxLeft.append(maxHeight)
            maxHeight = max(maxHeight, height[i])

        maxHeight = 0
        for i in range(len(height) - 1, -1, -1):
            maxRight[i] = maxHeight
            maxHeight = max(maxHeight, height[i])
        
        for i in range(len(height)):
            minLR.append(min(maxLeft[i], maxRight[i]))
        
        trapped = 0
        for i in range(len(height)):
            trapped += max(0, minLR[i] - height[i])
        return trapped
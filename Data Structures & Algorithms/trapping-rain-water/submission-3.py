class Solution:
    def trap(self, height: List[int]) -> int:
        trapped = 0
        l = 0
        r = len(height) - 1
        maxLeft = height[l]
        maxRight = height[r]
        while l < r:
            if maxLeft <= maxRight:
                l += 1
                trapped += max(0, maxLeft - height[l])
                maxLeft = max(maxLeft, height[l])
            else:
                r -= 1
                trapped += max(0, maxRight - height[r])
                maxRight = max(maxRight, height[r])
        return trapped
            
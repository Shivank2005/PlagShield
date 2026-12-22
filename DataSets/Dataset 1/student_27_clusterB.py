
class Solution:
    def maxArea(self, height: list[int]) -> int:
        start = 0
        right = len(height) - 1
        max_water = 0
        while start < right:
            w = right - start
            curr_h = min(height[start], height[right])
            max_water = max(max_water, w * curr_h)
            if height[start] < height[right]:
                start += 1
            else:
                right -= 1
        return max_water

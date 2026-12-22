
class Solution:
    def maxArea(self, height: list[int]) -> int:
        l = 0
        right = len(height) - 1
        max_water = 0
        while l < right:
            width = right - l
            curr_h = min(height[l], height[right])
            max_water = max(max_water, width * curr_h)
            if height[l] < height[right]:
                l += 1
            else:
                right -= 1
        return max_water

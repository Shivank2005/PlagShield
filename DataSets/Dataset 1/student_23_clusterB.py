
class Solution:
    def maxArea(self, height: list[int]) -> int:
        left = 0
        right = len(height) - 1
        water = 0
        while left < right:
            dist = right - left
            current_height = min(height[left], height[right])
            water = max(water, dist * current_height)
            if height[left] < height[right]:
                left += 1
            else:
                right -= 1
        return water
\n
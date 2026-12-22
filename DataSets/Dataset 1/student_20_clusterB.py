
class Solution:
    def maxArea(self, height: list[int]) -> int:
        left = 0
        end = len(height) - 1
        water = 0
        while left < end:
            w = end - left
            min_h = min(height[left], height[end])
            water = max(water, w * min_h)
            if height[left] < height[end]:
                left += 1
            else:
                end -= 1
        return water

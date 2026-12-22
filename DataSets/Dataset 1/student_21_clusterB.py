
class Solution:
    def maxArea(self, height: list[int]) -> int:
        left = 0
        end = len(height) - 1
        result = 0
        while left < end:
            dist = end - left
            h = min(height[left], height[end])
            result = max(result, dist * h)
            if height[left] < height[end]:
                left += 1
            else:
                end -= 1
        return result

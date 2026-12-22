
class Solution:
    def maxArea(self, height: list[int]) -> int:
        left = 0
        right = len(height) - 1
        ans = 0
        while left < right:
            w = right - left
            current_height = min(height[left], height[right])
            ans = max(ans, w * current_height)
            if height[left] < height[right]:
                left += 1
            else:
                right -= 1
        return ans

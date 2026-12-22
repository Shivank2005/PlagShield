
class Solution:
    def maxArea(self, height: list[int]) -> int:
        l = 0
        right_ptr = len(height) - 1
        water = 0
        while l < right_ptr:
            w = right_ptr - l
            curr_h = min(height[l], height[right_ptr])
            water = max(water, w * curr_h)
            if height[l] < height[right_ptr]:
                l += 1
            else:
                right_ptr -= 1
        return water

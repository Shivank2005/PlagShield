
class Solution:
    def maxArea(self, height: list[int]) -> int:
        left_ptr = 0
        r = len(height) - 1
        max_water = 0
        while left_ptr < r:
            dist = r - left_ptr
            h = min(height[left_ptr], height[r])
            max_water = max(max_water, dist * h)
            if height[left_ptr] < height[r]:
                left_ptr += 1
            else:
                r -= 1
        return max_water
